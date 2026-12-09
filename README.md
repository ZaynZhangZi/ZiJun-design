# ZiJun Design Language 2.0

一套可在 Codex 中复用的通用界面设计规范。根据项目目标、受众、内容与设备拟定视觉风格，再按页面任务确定布局、信息密度和局部色调。前端沿用项目的技术栈，优先复用已有组件、令牌、接口和工具。

## 适用场景

| 场景 | 可以获得的设计成果 |
| --- | --- |
| 设计新项目或页面 | 根据受众和内容拟定视觉方向、配色、布局、核心组件与关键状态 |
| 重构 UI 或整体换色调 | 对比布局或配色方案，选定后按主要任务和现有设计规范落实 |
| 建立设计系统 | 色阶、主题、语义令牌、间距、字体层级和组件状态 |
| 实现界面与动效 | 响应式样式、Motion 组件过渡、GSAP 动画编排与滚动联动，以及减动效方案 |
| 实现图表 | 图表选型、数据状态、窄屏布局和可访问明细 |
| 评审现有设计 | 按优先级列出问题位置、影响、调整方式和预期结果 |

## 在 Codex 中使用

在请求开头输入 `$zijun-design-language`，说明项目做什么、给谁用，以及需要哪些页面。确认本次使用的是包含最新 `SKILL.md`、`references/` 和 `scripts/` 的技能目录。有指定风格、参考图或设计令牌时可以一并提供。对方向未定的新建有界面项目、整体重构或整体换色，技能会按项目拟定候选供你选择。也可以直接指定方向，或让技能自行决定并实施。[方案选择流程](references/project-style.md#提供方案并等待选择)

技能会在改动前阅读任务涉及的规范，交付前复核适用条目并记录实际结果。颜色配对可用随技能提供的脚本校验，项目也可将关键配对加入现有自动化检查。浏览器或数据受限时，交付结果会注明仍需核实的具体行为。[交付验收](references/design-review.md#交付验收) · [运行对比检查](references/color-system.md#运行对比检查)

**设计新界面**

> $zijun-design-language 为面向初学者的语言学习产品设计课程首页和练习页。先用同一份课程内容比较三套风格、色调和布局。

**实现界面与动效**

> $zijun-design-language 实现一个桌面和手机都能使用的书签工具。支持按主题筛选、查看详情和移动收藏。根据内容与设备选择布局、配色与必要的状态反馈。

**评审现有设计**

> $zijun-design-language 评审这张活动报名页截图。重点看手机上的信息层级、日期地点可读性和报名入口，用优先级、位置、影响和修改建议组织结果。

## 文件导航

[SKILL.md](SKILL.md) 是技能入口。专题文件位于 `references/`，按任务选读。涉及前端、后端、接口或性能的任务，可在[工程专题](SKILL.md#工程专题)查找对应章节。

| 规范 | 内容 |
| --- | --- |
| [Apple 设计原则与应用](references/design-principles.md) | Apple 八项原则在通用界面中的设计做法与示例 |
| [设计原则：SOLID、DRY、KISS、YAGNI、LOD](references/engineering-principles.md) | 如何查找既有实现、核对契约、判断何时新增和验证复用 |
| [项目 UI 风格与配色](references/project-style.md) | 视觉方向、配色色板与跨项目示例 |
| [色彩体系](references/color-system.md) | 色阶、三层色彩令牌、主题、状态、图表配色与验收 |
| [视觉基础](references/visual-foundations.md) | 色彩令牌、样式接入、间距、圆角、边界与阴影 |
| [Liquid Glass](references/liquid-glass.md) | 可选的玻璃材质、适用区域、叠层、复杂背景与实体替代 |
| [字体与排版](references/typography.md) | 十种排版角色、中文与英文混排、数字对齐 |
| [图标](references/iconography.md) | 图标系列选型、尺寸、对齐和状态变形 |
| [组件](references/components.md#按任务选组件) | 按任务选择导航、菜单、输入、内容布局、浮层与状态反馈 |
| [动效](references/motion.md) | GSAP 与 Motion 分工、已有动效复用、生命周期及验收 |
| [布局与内容结构](references/layout.md) | 按任务选布局、首屏优先级、分区与阅读顺序 |
| [响应式](references/responsive.md) | 跨尺寸重排、触控、长内容和文字放大 |
| [设计评审](references/design-review.md) | 评审维度、优先级和反馈写法 |
| [全栈工程化与代码规范](references/fullstack-engineering.md) | 前端通用规范、Java Spring Boot、API 契约、环境管理与交付 |
| [中文接口文档](references/fullstack-engineering.md#中文接口文档) | OpenAPI 中文标题、字段说明、springdoc 注解和 Apifox 分组 |
| [全栈性能优化规范](references/performance.md) | 前后端性能设计、API、可观测性与验收 |

如需分享，保留 `zijun-design-language/` 目录及其内部的相对路径，便于在另一份 Codex 环境中按同样方式使用。
