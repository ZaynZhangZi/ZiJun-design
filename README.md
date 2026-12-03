# ZiJun Design Language 2.0

一套可在 Codex 中复用的通用界面设计规范，覆盖信息布局、视觉令牌、组件状态、响应式与动效。默认使用白色系，以白色和浅灰组织表面，以深灰保证可读性。网页用 Tailwind CSS 实现样式和简单过渡，按场景选用 Motion 或 GSAP，图表使用 Apache ECharts。

## 适用场景

| 场景 | 可以获得的设计成果 |
| --- | --- |
| 从零设计界面 | 信息层级、视觉方向、代表页面、核心组件与关键状态 |
| 改版现有产品 | 基于原有任务和品牌资产的布局、材质、排版与交互方案 |
| 建立设计系统 | 白色系色彩角色、间距、圆角、字体层级、组件状态和验收标准 |
| 实现界面与动效 | Tailwind CSS 样式、Motion 组件过渡、GSAP 动画编排及减动效方案 |
| 实现图表 | ECharts 图表、数据状态、窄屏布局和可访问明细 |
| 评审现有设计 | 按优先级列出问题位置、影响、调整方式和预期结果 |
| 开发与评审企业级功能 | 模块分层、接口契约、请求与异常处理、安全、测试与交付 |
| 优化全栈性能 | 前端渲染与网络、后端查询与并发、监控指标及实测验收 |

## 在 Codex 中使用

在请求开头输入 `$zijun-design-language`，再说明产品、目标用户和想完成的任务。提供截图、原型或现有页面时，可以顺带交代哪些内容需要延续、目标设备和交付形式。

**设计新界面**

> $zijun-design-language 为园区服务平台设计首页。面向企业员工，优先让用户找到会议预约、报修和访客入园。给出桌面与手机布局，以及主要入口的交互状态。

**实现界面与动效**

> $zijun-design-language 实现一个白色系的记录列表与详情面板。用 Tailwind CSS 处理布局、响应式和控件反馈，用 Motion 实现详情面板入退场。覆盖空结果、窄屏和减少动态效果。

**评审现有设计**

> $zijun-design-language 评审这张管理后台截图，重点看信息层级、表格密度和主操作可见性。按高、中、低列出问题，说明位置、影响、修改建议和预期效果。

## 文件导航

[SKILL.md](SKILL.md) 是技能入口，定义设计原则、任务适配和参考规范的读取规则。专题文件位于 `references/`，按任务选读。

| 规范 | 内容 |
| --- | --- |
| [Apple 设计原则与应用](references/design-principles.md) | Apple 八项原则在通用界面中的设计做法与示例 |
| [视觉基础](references/visual-foundations.md) | 白色系令牌、Tailwind CSS 映射、间距、圆角、边界与阴影 |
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
