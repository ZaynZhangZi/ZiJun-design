---
name: zijun-design-language
description: 使用 ZiJun Design Language（ZJDL）设计、改版、实现或评审网站、应用界面和设计系统。用户未指定视觉方向时，根据页面任务、受众、内容和设备选择布局、密度、配色与动效。
---

# ZiJun Design Language 2.0

## 核心原则

1. **任务优先。** 先确定阅读顺序和主要操作，再安排构图、视觉重点与交互。用留白、比例和对齐组织内容。
2. **表面有层次。** 实体表面用于阅读、输入和比较。浮动工具、菜单和模态各有清晰的空间位置，确有上下文关联时可选轻量玻璃材质。
3. **语义一致。** 同一项目复用适用的导航、基础控件、排版和状态语义。页面按任务调整结构与表面色，关键状态配合文字或形态表达。
4. **动效有目的。** 新建界面和改动交互时，将关键反馈与过渡落实到界面。保留并复用已有的 **Motion** 和 **GSAP** 动效。组件状态与布局过渡优先用 Motion，多元素时序和滚动联动优先用 GSAP。减少动态效果时保留同等信息、操作和焦点路径。[动效实现](references/motion.md#动效实现)
5. **让用户掌控流程。** 让用户知道当前状态、操作后果和下一步。按场景提供跳过、取消、撤销或重试，并尽量恢复误操作前的上下文。涉及权限、数据收集或共享时，在用户作决定前说明用途与范围。

## 执行顺序

1. **确认任务范围。** 从用户要求、现有项目和 `PRODUCT.md`、`DESIGN.md` 等已有资料确认目标、影响面与约束。局部修改沿用现有视觉语言。只请求方案或评审时，在交付边界内完成设计或评审。纯工程任务按[工程专题](#工程专题)处理。
2. **改动前读完适用规范。** 下表各条按实际改动叠加适用。决策、实现或评审相应内容之前，先读取该专题的相关章节，并用受影响的页面、状态或模块列出需要核对的条目。改动范围扩大时，补读新涉及的条目。
3. **先决定方向和复用方式。** 对需要实施、方向未定的新建有界面项目、整体 UI 重构或整体换色，按[方案选择流程](references/project-style.md#提供方案并等待选择)提供候选，用户选定后再实施。用户指定方向、授权自行选型或跳过比较时，按当次指示推进。任何实现或重构开始前，必须从相近功能追到实际调用并执行[复用决策](references/engineering-principles.md#复用决策)。前端沿用项目约定和已有技术能力。
4. **逐项验收。** 代码改动运行项目已有的相关检查。网页 UI 改动在适用的目标尺寸和状态下实看页面，通常覆盖桌面和窄屏。按[交付验收](references/design-review.md#交付验收)检查，发现范围内的问题就修复并复测。交付时用实际命令结果、观察到的尺寸和状态或测得的数值说明验证结果。确有环境限制的条目说明原因、可用证据和待验证行为。

## 按任务必读

| 当前任务 | 必读规范 |
| --- | --- |
| 新建界面、整体重构或整体换色 | [项目 UI 风格与配色](references/project-style.md) |
| 方案、UI 实现、视觉和交互评审 | [设计评审](references/design-review.md) |
| 实现、重构、代码评审、新增组件或依赖 | [设计原则与复用决策](references/engineering-principles.md) |
| 信息层级、布局、整页卡片或窄屏重排 | [布局与内容结构](references/layout.md) · [响应式](references/responsive.md) |
| 流程自主性、权限说明或 Apple 平台适配 | [Apple 设计原则与应用](references/design-principles.md) |
| 由项目主色扩展候选配色 | [从主色生成候选色板](references/project-style.md#从主色生成候选色板) |
| 色阶、色彩令牌、主题、组件状态或图表配色 | [色彩体系](references/color-system.md) |
| 间距、排版、圆角或表面层次 | [视觉基础](references/visual-foundations.md) · [字体与排版](references/typography.md) |
| 玻璃导航、浮层、沉浸式内容上的控制 | [Liquid Glass 材质](references/liquid-glass.md) |
| 功能图标、统一系列或状态变形 | [图标规范](references/iconography.md) |
| 控件、表单、数据展示、空态或复杂流程 | [按任务选组件](references/components.md#按任务选组件) |
| 操作确认、撤销与界面文案 | [确认与撤销](references/components.md#确认与撤销) · [界面文案](references/components.md#界面文案) |
| 图表实现、加载、空数据与可访问明细 | [图表实现](references/components.md#图表实现) |
| 新界面、交互改动、Motion、GSAP 或减少动态效果 | [动效规范](references/motion.md) |

## 工程专题

任务涉及前端工程、后端工程、接口契约或性能时，沿用项目约定，改动前阅读相应章节，交付前执行工程检查。本技能的 Java 后端参考基线为 Java 21 + Spring Boot。

- [前端工程](references/fullstack-engineering.md#前端标准工程化架构) · [Java 后端工程](references/fullstack-engineering.md#java-后端代码规范)
- [接口契约](references/fullstack-engineering.md#前后端接口工程化规范) · [中文 OpenAPI 与 Apifox](references/fullstack-engineering.md#中文接口文档)
- [性能排查与实测验收](references/performance.md#目录) · [工程交付检查](references/fullstack-engineering.md#交付检查)
