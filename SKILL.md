---
name: zijun-design-language
description: 使用 ZiJun Design Language（ZJDL）设计、改版、实现或评审网站、应用界面和设计系统。用户未指定视觉方向时，根据页面任务、受众、内容和设备选择布局、密度、配色与动效。
---

# ZiJun Design Language 2.0

## 核心原则

1. **任务优先。** 先确定阅读顺序和主要操作，再安排构图、视觉重点与交互。用留白、比例和对齐组织内容。
2. **表面有层次。** 实体表面用于阅读、输入和比较。浮动工具、菜单和模态各有清晰的空间位置，确有上下文关联时可选轻量玻璃材质。
3. **语义一致。** 同一项目复用适用的导航、基础控件、排版和状态语义。页面按任务调整结构与表面色，关键状态配合文字或形态表达。
4. **动效有目的。** 操作即时反馈，过渡解释状态变化、来源或方向。提供减少动态效果时的静态终态，保留相同的信息、操作和焦点路径。
5. **让用户掌控流程。** 让用户知道当前状态、操作后果和下一步。按场景提供跳过、取消、撤销或重试，并尽量恢复误操作前的上下文。涉及权限、数据收集或共享时，在用户作决定前说明用途与范围。

## 接到任务后

- 从需求和现有项目确认受众、主要任务、内容与设备。优先采用用户指定的视觉方向。局部修改沿用现有界面、组件、令牌和已有的 `PRODUCT.md`、`DESIGN.md`。
- 新建有界面的项目、重构 UI 或整体调整色调时，默认先用同一份代表内容给用户 3 套可选方案，按用户要求调整数量。收到选择后再实施。当次明确要求跳过选方案或已选定方案时，按当次指示推进。[提供方案并等待选择](references/project-style.md#提供方案并等待选择)
- 方向未定时，按页面任务拟定布局和密度，结合品牌、素材与环境确定页面底色、内容面和强调色。缺少明确色彩线索时，按配色规范比较不同色系或中性基底。方案确认后，把选定的方向落实到首屏、主要交互和关键状态。[布局与内容结构](references/layout.md) · [拟定设计方向](references/project-style.md#拟定设计方向)
- 整页由卡片组成时，页面固定在可用视口内，滚动只发生在内容超出的卡片内部。[卡片页面的滚动](references/layout.md#卡片页面的滚动)
- 实现时优先沿用用户指定或项目已有的技术栈。新建网页且样式方案未定时，默认用 **Tailwind CSS**。需要新增图表库且方案未定时，默认用 **Apache ECharts**。用现有能力实现简单过渡，按需选用 **Motion** 做组件过渡、**GSAP** 做多元素时序或滚动联动。[图表实现](references/components.md#图表实现) · [动效规范](references/motion.md)
- 网页实现和视觉改版交付前，在浏览器用代表性内容复核目标桌面和窄屏。评审注明已查看的尺寸与状态，给出可定位的问题和修改建议。[浏览器复核](references/design-review.md#浏览器复核)

## 按任务读取规范

| 当前任务 | 参考规范 |
| --- | --- |
| 设计取舍、流程自主性、权限说明或 Apple 平台适配 | [Apple 设计原则与应用](references/design-principles.md) |
| 由项目主色扩展候选配色 | [从主色生成候选色板](references/project-style.md#从主色生成候选色板) |
| 设计令牌、设计系统、色彩或排版细化 | [视觉基础](references/visual-foundations.md)和[字体与排版](references/typography.md) |
| 玻璃导航、浮层、沉浸式内容上的控制 | [Liquid Glass 材质](references/liquid-glass.md) |
| 功能图标、统一系列或状态变形 | [图标规范](references/iconography.md) |
| 控件、表单、数据展示、空态或复杂流程 | [按任务选组件](references/components.md#按任务选组件) |
| 操作确认、撤销与界面文案 | [确认与撤销](references/components.md#确认与撤销) · [界面文案](references/components.md#界面文案) |
| 跨设备设计、密度变化、长文案或触控适配 | [响应式](references/responsive.md) |
| 设计评审或较完整设计的收尾检查 | [设计评审](references/design-review.md)，有具体问题时再读对应专题 |

## 工程专题

任务明确涉及 Vue 工程结构、Java 后端、接口契约或全栈性能时，沿用项目约定，按改动选读相应章节。新项目选用本技能的全栈基线时，采用 Vue 3 + JavaScript 和 Java 21 + Spring Boot。

- [Vue 前端工程](references/fullstack-engineering.md#前端标准工程化架构) · [Java 后端工程](references/fullstack-engineering.md#java-后端代码规范)
- [接口契约](references/fullstack-engineering.md#前后端接口工程化规范) · [中文 OpenAPI 与 Apifox](references/fullstack-engineering.md#中文接口文档)
- [性能排查与实测验收](references/performance.md#目录) · [工程交付检查](references/fullstack-engineering.md#交付检查)
