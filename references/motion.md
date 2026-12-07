# 动效与微交互

每条动效应回答一个用户问题，例如「输入收到了吗」「哪一层打开了」「这个对象移去了哪里」「等待是否结束」。先设计静态起终态与信息，再定义触发、变化对象、方向、节奏、重复操作和减动态效果。

## 类型与节奏

下表时长为常用起点。连续操作优先允许立即继续，关键状态即时可感知，进入与退出使用同一空间关系。操作按下的即时反馈可先于完整过渡。

| 类型 | 设计用途 | 节奏与表达 |
| --- | --- | --- |
| Micro Interaction | 确认短操作已收到 | 100–200 ms，用底色、形态或轻微缩放确认 |
| Hover Feedback | 提示可操作范围或显示辅助信息 | 100–180 ms，轻变色、边界或少许抬升。触屏有对应可发现方式 |
| Press Feedback | 区分指针经过和实际按下 | 按压态即时出现，约 100–160 ms 回稳。允许连续操作 |
| State Transition | 选中、展开、成功、错误 | 180–300 ms，变化就近发生，标题、状态与结果同步更新 |
| Modal Transition | 建立和解除临时焦点 | 200–350 ms，背景降低视觉权重，内容淡入配少量位移或缩放 |
| Navigation Transition | 同一上下文中的前进、后退或切换 | 约 180–300 ms，沿导航关系调整方向，保留主要对齐线 |
| Page Transition | 建立页面或主要场景变更 | 300–550 ms，避免强制等待。常用工作场景可缩短或直接切换 |
| Shared Element Transition | 连接列表或缩略图与详情中的同一对象 | 约 260–420 ms，延续位置、比例和辨识特征 |
| Icon Morphing | 说明同一控件的形态变化 | 通常 140–240 ms，光学中心稳定，停在清晰终态。[图标规范](iconography.md) |
| Scroll-linked Motion | 随滚动解释步骤、对象或内容的关系 | 由滚动决定进度，支持跳转与反向滚动，静态内容仍完整 |
| Spatial Transition | 表达前后层或焦点深度变化 | 约 200–350 ms，谨慎搭配轻缩放、边界和背景退让，保留视觉锚点 |
| Loading Feedback | 表明系统等待、确定进度或完成 | 反馈及时，循环低干扰。实际进度可知时显示真实进度，等待结束后立刻更新 |

## 变化方式

- 淡入和淡出可强调层级变化。重要文字、焦点与操作保持可感知，避免因透明度变化而延后可读时间。
- 位移来自合理的来源位置或操作方向。短距离的进入可结合减速，退出稍快。缩放只用于说明层级或对象关系，短控件通常以约 2–4% 的视觉变化为起点。
- 弹性适合轻反馈，回弹幅度接近自然缓冲。方向反转、关闭或重复点击时，从当前状态接续并向最新结果过渡。
- 视差、焦点迁移和对象局部放大可用于解释结构或过程。同一时段只安排一个主动作，正文、关键控件和焦点应保持稳定。
- 错峰显现按阅读顺序用于短序列。图标变形、装饰动画和骨架等待各有停止条件。持续运动用于明确的进行中状态，等待结束后及时停止。

## Tailwind CSS、Motion 与 GSAP 的分工

- 用项目现有的样式方案实现默认、悬停、按压、键盘焦点、选中和禁用等状态。采用 **Tailwind CSS** 时，微交互优先用 `transition-colors` 等明确的过渡属性，并用 `motion-safe:` 启用过渡或用 `motion-reduce:transition-none` 关闭过渡。保持静态状态即时可用。[Tailwind CSS 过渡属性](https://tailwindcss.com/docs/transition-property)
- **Motion** 优先用于由组件状态驱动的变化，例如抽屉入退场、筛选面板展开、列表重排或共享元素过渡。Vue 3 选用 Motion for Vue（`motion-v`），按需使用 `AnimatePresence` 管理退场，以及 `layout` 或 `layoutId` 表达布局变化。[Motion for Vue 退场](https://motion.dev/docs/vue-animate-presence) · [布局动画](https://motion.dev/docs/vue-layout-animations)
- **GSAP** 优先用于需要明确时序的多元素编排、可中断或反向的分段动画，以及有明确用途的滚动联动。单一变化可用 tween，多阶段场景可用 `gsap.timeline()`。[GSAP 时间线](https://gsap.com/docs/v3/GSAP/Timeline/)
- 有明确用途时用 GSAP 的 `ScrollTrigger` 做滚动触发或联动。配置明确起止点，保留自然滚动和章节定位，并检查反向滚动、短视窗与窄屏。固定舞台或视差在减少动态效果时采用正常文档流中的静态布局。[GSAP ScrollTrigger](https://gsap.com/docs/v3/Plugins/ScrollTrigger/)
- 优先复用现有依赖。一个交互通常由一套工具负责，同一元素的同一属性始终由一处控制。优先用 `transform` 和 `opacity` 表达位移和淡入淡出，涉及布局时复核重排与滚动。只有当动画能明确交代变化时才加进场或滚动效果。
- 快速切换时将过渡接续到最新状态，业务状态、焦点和关键信息按交互时机更新。组件卸载或条件变化时，清理其负责的动画、滚动触发器和监听。[GSAP 媒体条件与清理](https://gsap.com/docs/v3/GSAP/gsap.matchMedia%28%29/)

下面是已有 GSAP 的界面示例。按钮用 Tailwind CSS 提供颜色反馈，面板用 GSAP 做短位移。面板基础样式可见。将面板插入后调用 `mountPanelMotion(panel)`，在面板移除时调用返回的清理函数。

```html
<button
  type="button"
  class="rounded-xl bg-[var(--zj-surface)] px-4 py-2 text-[color:var(--zj-text)] hover:bg-[var(--zj-surface-muted)] focus-visible:ring-2 focus-visible:ring-[color:var(--zj-focus)] motion-safe:transition-colors motion-safe:duration-150"
>
  查看详情
</button>
```

```js
import { gsap } from "gsap"

export function mountPanelMotion(panel) {
  const media = gsap.matchMedia()

  media.add("(prefers-reduced-motion: no-preference)", () => {
    gsap.from(panel, { y: 8, duration: 0.24, ease: "power2.out" })
  })

  return () => media.revert()
}
```

## 减少动态效果

读取 `prefers-reduced-motion`。减少动态效果时，使用即时切换或轻微淡入，并保留同等信息、状态提示、操作和焦点路径。停用大位移、视差、弹跳和缩放，滚动场景回到完整的静态内容。基础布局与关键控件在动效初始化之前即可阅读和使用。

Vue 中使用 Motion 时，可通过 `<MotionConfig reducedMotion="user">` 统一尊重系统偏好，用 `useReducedMotion` 处理仍需缩短或停用的淡入、循环和自定义动效。[MotionConfig](https://motion.dev/docs/vue-motion-config) · [减少动态效果](https://motion.dev/docs/vue-use-reduced-motion)

## 验收

在原型中检查首次进入、快速切换、取消、异步失败和系统动效偏好切换。有滚动联动时加测反向滚动、章节跳转和窄屏。确认操作反馈及时、收尾后焦点和内容可定位、离开再进入时只运行当前界面的动效。静态内容结构见[布局规范](layout.md)。

涉及长列表、图表或多层模糊时，在目标设备上复核动效期间的交互响应和内存占用。测量与验收要求见[全栈性能优化规范](performance.md)。
