# ZiJun Design Language 2.0

一份可随任务直接发送给大模型的界面设计与实现指南。它让模型按项目选择风格、优先复用现有能力，并验证布局、配色、动效和交互。

## 使用方法

把 [SKILL.md](SKILL.md) 的五条核心规则和任务一起发送即可。模型能读取文件时，也可以直接交给它 `SKILL.md`，让它在复杂任务里按末尾的指引查看相关资料。任务里写清目标用户、要改的页面和需要保留的内容。有现成界面或代码时，补充相关截图或片段。

> 为面向初学者的语言学习产品设计手机课程首页。用户要找到课程并继续上次进度。请根据任务选择布局和配色，沿用现有组件，并补充关键状态与动效。

## 可选参考

涉及多尺寸工作台、深浅主题或复杂交互时，可给只支持文本的模型补充对应专题的相关段落。完整资料位于 `references/`。

| 要深入的内容 | 资料 |
| --- | --- |
| 风格、布局和配色 | [项目风格](references/project-style.md) · [布局](references/layout.md) · [色彩体系](references/color-system.md) |
| 组件、动效和适配 | [组件](references/components.md) · [Motion 与 GSAP](references/motion.md) · [响应式](references/responsive.md) |
| 复用、工程和性能 | [工程原则](references/engineering-principles.md) · [工程规范](references/fullstack-engineering.md) · [性能](references/performance.md) |
| 交付与评审 | [交付验收](references/design-review.md#交付验收) |
| 智能体指令审计 | [指令盘点、自动化检查与盲法消融](references/instruction-audit.md)。删除仓库文件或条款前须由用户明确确认 |

需要自动校验颜色对比度或从主色探索配色时，可使用[对比度检查](scripts/check_contrast.py)和[配色生成](scripts/generate_palettes.py)。

## 可选的项目交付门禁

日常使用技能时，在回复中简述实际验证结果即可。提交这个技能仓库的文件按普通 Git 流程。只有主动为业务项目启用[交付门禁](references/delivery-gate.md)时，该项目的合并或发布流程才需要验收报告和签核。
