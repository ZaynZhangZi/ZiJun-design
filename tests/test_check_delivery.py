import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


CHECKER = Path(__file__).resolve().parents[1] / "scripts" / "check_delivery.py"


class DeliveryGateTests(unittest.TestCase):
    def setUp(self):
        temp_root = Path(tempfile.gettempdir()).resolve()
        workspace = tempfile.TemporaryDirectory(dir=temp_root, prefix="zjdl-gate-test-")
        self.directory = Path(workspace.name).resolve()
        self.assertEqual(self.directory.parent, temp_root)
        self.addCleanup(workspace.cleanup)
        self.repo = self.directory / "target"
        self.repo.mkdir()
        self.run_command("git", "init", "-q", str(self.repo))
        (self.repo / "page.txt").write_text("test artifact\n", encoding="utf-8")
        self.run_command("git", "-C", str(self.repo), "add", "page.txt")
        self.run_command(
            "git", "-C", str(self.repo), "-c", "user.name=Test", "-c", "user.email=test@example.com",
            "-c", "commit.gpgsign=false", "commit", "-qm", "test artifact",
        )
        self.key = self.directory / "review-key"
        self.rogue_key = self.directory / "other-key"
        for key in (self.key, self.rogue_key):
            self.run_command("ssh-keygen", "-q", "-t", "ed25519", "-N", "", "-f", str(key))
        self.signers = self.directory / "allowed_signers"
        public_key = self.key.with_suffix(".pub").read_text(encoding="utf-8").strip()
        self.signers.write_text("reviewer " + public_key + "\n", encoding="utf-8")

        self.report_file = self.directory / "report.json"
        self.signature = self.report_file.with_suffix(".json.sig")
        draft = self.gate("draft")
        self.assertEqual(draft.returncode, 0, draft.stderr)
        self.report = json.loads(draft.stdout)
        self.report["decisions"] = [{
            "rules": list(self.report["inventory"]), "status": "pass", "evidence": "synthetic test",
        }]
        self.report["contrast"] = {
            "status": "pass", "evidence": "synthetic text colors",
            "pairs": [["primary", "#fff", "#1d4ed8", "text-aa"]],
        }

    def run_command(self, *args):
        return subprocess.run(args, capture_output=True, check=True)

    def gate(self, command, task="test-123"):
        args = [sys.executable, "-B", str(CHECKER), command, "--repo", str(self.repo), "--task", task]
        if command == "verify":
            args += [
                "--report", str(self.report_file), "--signature", str(self.signature),
                "--allowed-signers", str(self.signers), "--reviewer", "reviewer",
            ]
        return subprocess.run(args, capture_output=True, text=True)

    def write_report(self, report, signer=None):
        payload = json.dumps(report).encode("utf-8")
        self.report_file.write_bytes(payload)
        if signer:
            result = subprocess.run(
                ["ssh-keygen", "-Y", "sign", "-f", str(signer), "-n", "zjdl-delivery-v1"],
                input=payload, capture_output=True, check=True,
            )
            self.signature.write_bytes(result.stdout)

    def assert_blocked(self, message, task="test-123"):
        result = self.gate("verify", task)
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn(message, result.stderr)

    def test_complete_review_releases(self):
        self.write_report(self.report, self.key)
        result = self.gate("verify")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_signed_non_ui_scope_releases(self):
        self.report["decisions"][0].update(status="not_applicable", evidence="synthetic scope review")
        self.report["contrast"] = {"status": "not_applicable", "evidence": "no UI changes", "pairs": []}
        self.write_report(self.report, self.key)
        result = self.gate("verify")
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_failures_block_even_when_signed(self):
        cases = (
            (lambda x: x["decisions"][0]["rules"].pop(), "Missing 1 rule decisions"),
            (lambda x: x["decisions"][0].update(status="pending"), "Every rule needs"),
            (lambda x: x["decisions"][0].update(evidence=""), "needs rule IDs and evidence"),
            (lambda x: x["decisions"].append(x["decisions"][0]), "Duplicate decision"),
            (lambda x: x["inventory"].popitem(), "inventory does not match"),
            (lambda x: x["contrast"]["pairs"][0].__setitem__(2, "#007aff"), "Contrast failed"),
            (lambda x: x.update(policy_sha256="stale"), "must match the current task"),
        )
        for mutate, message in cases:
            with self.subTest(message=message):
                report = copy.deepcopy(self.report)
                mutate(report)
                self.write_report(report, self.key)
                self.assert_blocked(message)

    def test_missing_untrusted_and_tampered_approvals_block(self):
        self.write_report(self.report)
        self.assert_blocked("Missing or invalid approval")
        self.write_report(self.report, self.rogue_key)
        self.assert_blocked("Missing or invalid approval")
        self.write_report(self.report, self.key)
        self.report["decisions"][0]["evidence"] = "modified after approval"
        self.write_report(self.report)
        self.assert_blocked("Missing or invalid approval")

    def test_approval_cannot_be_replayed_on_another_task_or_dirty_checkout(self):
        self.write_report(self.report, self.key)
        self.assert_blocked("must match the current task", task="test-456")
        (self.repo / "page.txt").write_text("unreviewed edit\n", encoding="utf-8")
        self.assert_blocked("Review a clean target checkout")
        self.run_command(
            "git", "-C", str(self.repo), "-c", "user.name=Test", "-c", "user.email=test@example.com",
            "-c", "commit.gpgsign=false", "commit", "-qam", "new revision",
        )
        self.assert_blocked("must match the current task")


if __name__ == "__main__":
    unittest.main()
