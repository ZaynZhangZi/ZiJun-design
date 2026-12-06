# ZiJun Design Language 2.0

一套可在 Codex 中复用的通用界面设计规范。根据项目目标、受众、内容与设备自动选择视觉风格，再按每个页面的任务确定布局、信息密度和局部色调。网页用 Tailwind CSS 实现样式和简单过渡，按场景选用 Motion 或 GSAP，图表使用 Apache ECharts。

## 适用场景

| 场景 | 可以获得的设计成果 |
| --- | --- |
| 设计新项目或页面 | 根据项目实际内容自动选视觉方向、配色、布局、核心组件与关键状态 |
| 改版已有界面 | 依据主要任务调整信息层级、构图、密度与交互，接入现有设计规范 |
| 建立设计系统 | 项目主题、页面局部配色、语义令牌、间距、字体层级和组件状态 |
| 实现界面与动效 | Tailwind CSS 样式、Motion 组件过渡、GSAP 动画编排及减动效方案 |
| 实现图表 | ECharts 图表、数据状态、窄屏布局和可访问明细 |
| 评审现有设计 | 按优先级列出问题位置、影响、调整方式和预期结果 |
| 开发与评审企业级功能 | 模块分层、接口契约、请求与异常处理、安全、测试与交付 |
| 优化全栈性能 | 前端渲染与网络、后端查询与并发、监控指标及实测验收 |

## 在 Codex 中使用

在请求开头输入 `$zijun-design-language`，说明项目做什么、给谁用，以及需要哪些页面。技能会根据这些信息和现有项目推断适合的方向。有指定风格、参考图或设计令牌时可以一并提供。

**设计新界面**

> $zijun-design-language 为面向初学者的语言学习产品设计课程首页和练习页。根据两个页面的使用任务自行决定风格、色调、布局和关键交互。

**实现界面与动效**

> $zijun-design-language 实现一个桌面和手机都能使用的书签工具。支持按主题筛选、查看详情和移动收藏。根据内容与设备选择布局、配色与必要的状态反馈。

**评审现有设计**

> $zijun-design-language 评审这张活动报名页截图。重点看手机上的信息层级、日期地点可读性和报名入口，用优先级、位置、影响和修改建议组织结果。

## 文件导航

[SKILL.md](SKILL.md) 是技能入口，定义设计原则、任务适配和参考规范的读取规则。专题文件位于 `references/`，按任务选读。

| 规范 | 内容 |
| --- | --- |
| [Apple 设计原则与应用](references/design-principles.md) | Apple 八项原则在通用界面中的设计做法与示例 |
| [项目 UI 风格与配色](references/project-style.md) | 自动选风格的流程、任务布局、配色色板与跨项目示例 |
| [视觉基础](references/visual-foundations.md) | 白色系基线、Tailwind CSS 映射、间距、圆角、边界与阴影 |
| [Liquid Glass](references/liquid-glass.md) | 可选的玻璃材质、适用区域、叠层、复杂背景与实体替代 |
| [字体与排版](references/typography.md) | 十种排版角色、中文与英文混排、数字对齐 |
| [图标](references/iconography.md) | 图标系列选型、尺寸、对齐和状态变形 |
| [组件](references/components.md) | 导航、按钮、输入、容器、ECharts 图表与反馈 |
| [动效](references/motion.md) | 时间与节奏、Tailwind CSS、Motion 和 GSAP 分工、减少动态效果 |
| [布局与内容结构](references/layout.md) | 首屏优先级、内容组织方式、分区与跨尺寸重排 |
| [响应式](references/responsive.md) | 跨尺寸重排、触控、长内容和文字放大 |
| [设计评审](references/design-review.md) | 评审维度、优先级和反馈写法 |
| [全栈工程化与代码规范](references/fullstack-engineering.md) | Vue 3、Java Spring Boot、API 契约、环境管理与交付 |
| [中文接口文档](references/fullstack-engineering.md#中文接口文档) | OpenAPI 中文标题、字段说明、springdoc 注解和 Apifox 分组 |
| [全栈性能优化规范](references/performance.md) | 前后端性能设计、API、可观测性与验收 |

如需分享，保留 `zijun-design-language/` 目录及其内部的相对路径，便于在另一份 Codex 环境中按同样方式使用。
