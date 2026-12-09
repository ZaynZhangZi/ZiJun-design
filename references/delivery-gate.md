# 严格交付门禁

仅在用户明确为目标项目启用独立交付门禁时使用本流程。日常使用技能的验证结果写在回复中。维护和提交本技能仓库按普通 Git 流程处理。

[交付检查脚本](../scripts/check_delivery.py)从 `SKILL.md` 和全部 `references/*.md` 生成带路径与行号的 Markdown 文本块清单。每个块都必须有唯一结论，审核者逐项确认块内的要求。影响范围之外的块也要给出不适用理由。具有同一证据和结论的多个块可合并登记。

门禁将证据和签核绑定到任务标识、目标项目的干净 Git 提交及技能全文指纹。遗漏、待验证、重复、缺少证据、色彩实测不达标、错误版本和签名不可信均返回非零。可直接计算的对比度由程序重测。复用是否合理、动效是否符合任务等判断由独立审核者依据实际证据确认。

## 生成报告和登记证据

需要 Python 3、Git 和支持 SSH 签名的 OpenSSH。验证器可位于目标仓库之外。使用目标项目已提交、干净的检出，用任务单号或交付标识绑定记录。报告与签名放在目标项目检出目录之外。

```sh
python3 -B scripts/check_delivery.py draft --repo /path/to/target --task issue-123 > delivery.json
```

生成的 `inventory` 包含需要核对的全部文本块。保留 `inventory`、任务、提交、规则指纹和版本字段。将结果填入 `decisions`，其中 `rules` 是对应的清单 ID 列表。`status` 只能使用 `pass` 或 `not_applicable`，`evidence` 写明复核的文件与位置、命令与结果，或适用性判断的具体理由。失败和待验证项保留真实状态，处理后再申请放行。

```json
{
  "rules": ["SKILL.md:11", "references/engineering-principles.md:7"],
  "status": "pass",
  "evidence": "在 src/settings 复用现有 Button，settings 测试全过。"
}
```

`contrast` 使用同样的 `status` 与 `evidence`。适用时，`pairs` 至少填一组 `[名称, 实际前景, 实际背景, 对比目标]`，目标及格式见[对比检查](color-system.md#运行对比检查)。没有相关配对时设成 `not_applicable` 并将 `pairs` 留空，由审核者确认覆盖范围。

## 独立签核和自动拦截

由仓库管理员在受保护的位置管理授权审核者公钥和身份，签名私钥仅由审核者持有。审核者在独立环境核对目标提交、规则和实际证据，包括所有不适用理由与对比配对。批准交付后，对同一份原始报告签名。[OpenSSH 签名与授权签名者](https://man.openbsd.org/ssh-keygen.1)

```sh
ssh-keygen -Y sign -f /path/to/reviewer-key -n zjdl-delivery-v1 delivery.json
```

在目标项目受保护的 CI、合并或发布流程中运行以下检查，并以退出码决定是否放行。验证器、任务标识、目标提交、审核身份和授权公钥由受保护的配置提供。报告和签名可由待验任务提交，验证程序及信任配置由管理员控制。

```sh
python3 -B /path/to/skill/scripts/check_delivery.py verify --repo /path/to/target --task issue-123 --report delivery.json --signature delivery.json.sig --allowed-signers /trusted/allowed_signers --reviewer project-reviewer
```

验证通过返回 `0`，失败返回非零。项目已有的构建和测试也应作为独立的必过步骤运行。技能仓库可用 `python3 -B -m unittest discover -s tests -v` 复测门禁的放行和拦截行为。改动提交或技能后重新生成报告并复核。脚本处理交付放行，审计中的[删除前确认](instruction-audit.md#删除前须经用户确认)在实际删除发生前单独完成。需要在可绕过 CI 的环境执行时，由受信任的运行器把检查放在生成产物与实际交付之间。
