"""Fail-closed release check for a reviewed ZJDL task and clean Git revision."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys

from check_contrast import TARGETS
from generate_palettes import contrast, parse_seed


SKILL = Path(__file__).resolve().parents[1]
SIGNATURE_NAMESPACE = "zjdl-delivery-v1"
BLOCK_START = re.compile(r"\s*(?:#{1,6}\s|[+*-]\s|\d+[.)]\s|\||>)")
FENCE = re.compile(r"\s*(`{3,}|~{3,})(.*)")


def markdown_blocks(text):
    lines, start, fence = [], 0, None
    for number, line in enumerate(text.splitlines(), 1):
        marker = FENCE.fullmatch(line)
        if fence:
            lines.append(line)
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                yield start, "\n".join(lines)
                lines, fence = [], None
            continue
        if not line.strip() or BLOCK_START.match(line) or marker:
            if lines:
                yield start, "\n".join(lines)
                lines = []
        if line.strip():
            if not lines:
                start = number
            lines.append(line)
            if marker:
                fence = marker[1]
    if lines:
        yield start, "\n".join(lines)


def inventory():
    documents = [SKILL / "SKILL.md", *sorted((SKILL / "references").glob("**/*.md"))]
    if len(documents) < 2:
        raise ValueError("Skill references are missing")
    return {
        f"{path.relative_to(SKILL).as_posix()}:{line}": text
        for path in documents
        for line, text in markdown_blocks(path.read_text(encoding="utf-8"))
    }


def git(repo, *args):
    result = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True)
    return result.stdout.decode("utf-8").strip()


def binding(repo, task, rules):
    revision = git(repo, "rev-parse", "--verify", "HEAD^{commit}")
    if git(repo, "status", "--porcelain=v1", "--untracked-files=all", "--ignore-submodules=none"):
        raise ValueError("Review a clean target checkout; keep the report outside it")
    policy = json.dumps(rules, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return {
        "schema": 1,
        "task": task,
        "revision": revision,
        "policy_sha256": hashlib.sha256(policy).hexdigest(),
    }


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate JSON key: {key}")
        result[key] = value
    return result


def has_evidence(value):
    return isinstance(value, str) and bool(value.strip())


def check_coverage(groups, rules):
    if not isinstance(groups, list):
        raise ValueError("decisions must be a list")
    seen = set()
    for group in groups:
        if not isinstance(group, dict) or group.get("status") not in ("pass", "not_applicable"):
            raise ValueError("Every rule needs pass or reviewer-approved not_applicable")
        ids = group.get("rules")
        if not isinstance(ids, list) or not ids or not has_evidence(group.get("evidence")):
            raise ValueError("Every decision needs rule IDs and evidence or an applicability reason")
        for rule_id in ids:
            if not isinstance(rule_id, str) or rule_id not in rules:
                raise ValueError(f"Unknown rule: {rule_id!r}")
            if rule_id in seen:
                raise ValueError(f"Duplicate decision: {rule_id}")
            seen.add(rule_id)
    missing = sorted(rules.keys() - seen)
    if missing:
        raise ValueError(f"Missing {len(missing)} rule decisions: {', '.join(missing[:8])}")


def check_contrast(entry):
    if not isinstance(entry, dict) or not has_evidence(entry.get("evidence")):
        raise ValueError("Contrast needs a decision and evidence")
    if entry.get("status") == "not_applicable" and entry.get("pairs") == []:
        return
    pairs = entry.get("pairs")
    if entry.get("status") != "pass" or not isinstance(pairs, list) or not pairs:
        raise ValueError("Contrast needs nonempty measured pairs or approved not_applicable")
    for pair in pairs:
        if not isinstance(pair, list) or len(pair) != 4 or not all(has_evidence(x) for x in pair):
            raise ValueError("Contrast pair needs label, foreground, background and target")
        label, foreground, background, target = pair
        if target not in TARGETS:
            raise ValueError(f"Unknown contrast target: {target}")
        ratio = contrast(parse_seed(foreground), parse_seed(background))
        if ratio < TARGETS[target]:
            raise ValueError(f"Contrast failed for {label}: {ratio:.10g}:1 < {TARGETS[target]:g}:1")


def verify_signature(report, args):
    result = subprocess.run(
        [
            "ssh-keygen", "-Y", "verify", "-f", str(args.allowed_signers),
            "-I", args.reviewer, "-n", SIGNATURE_NAMESPACE, "-s", str(args.signature),
        ],
        input=report,
        capture_output=True,
    )
    if result.returncode:
        raise ValueError("Missing or invalid approval from the trusted reviewer")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("draft", "verify"):
        command = commands.add_parser(name)
        command.add_argument("--repo", type=Path, required=True)
        command.add_argument("--task", required=True, help="Task ID configured by the delivery runner")
    verify = commands.choices["verify"]
    verify.add_argument("--report", type=Path, required=True)
    verify.add_argument("--signature", type=Path, required=True)
    verify.add_argument("--allowed-signers", type=Path, required=True)
    verify.add_argument("--reviewer", required=True)
    args = parser.parse_args()

    try:
        if not has_evidence(args.task):
            raise ValueError("Task ID must be nonempty")
        rules = inventory()
        expected = binding(args.repo, args.task, rules)
        if args.command == "draft":
            output = dict(
                expected, inventory=rules, decisions=[],
                contrast={"status": "pending", "evidence": "", "pairs": []},
            )
            print(json.dumps(output, ensure_ascii=True, indent=2))
            return 0

        raw = args.report.read_bytes()
        report = json.loads(raw, object_pairs_hook=unique_object)
        if not isinstance(report, dict) or any(report.get(key) != value for key, value in expected.items()):
            raise ValueError("Report must match the current task, clean revision and skill policy")
        if report.get("inventory") != rules:
            raise ValueError("Report inventory does not match the full skill")
        check_coverage(report.get("decisions"), rules)
        check_contrast(report.get("contrast"))
        verify_signature(raw, args)
    except (ValueError, OSError, argparse.ArgumentTypeError, subprocess.CalledProcessError) as error:
        print(f"BLOCKED: {error}", file=sys.stderr)
        return 1

    print(f"PASS: {len(rules)} rule blocks covered for {expected['revision']}, with trusted approval")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
