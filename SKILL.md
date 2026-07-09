---
name: ixdl-agent-answer
description: "Use whenever the user asks to analyze, evaluate, compare, diagnose, or decompose any interaction design — especially questions about gestures, physical controls, multimodal input, touch interactions, game controls, or UI mechanics. This skill provides structured analysis using the IxDL framework from《交互设计语言》(Luo Tao), covering 交互机制 (interaction mechanisms like click/drag/pinch/swipe), 控件形态 (control forms like button/knob/gesture/voice), 操控力四维度 (latency/animation/gain/threshold), 缓冲式越界切换, 首控型联动, and 多模态交互. Trigger even without explicit mention of IxDL — any question about how an interaction works, which mechanism it maps to, why an interaction misfires, or how to optimize a control relationship needs this skill. Skip ONLY for: code implementation, design-tool tutorials (Figma/Sketch/Axure), general UX heuristics (Nielsen, Fitts' Law), CSS/animation coding, or game engine scripting. Chinese and English."
---

# IxDL 智能问答

基于罗涛《交互设计语言 (IxDL)》一书，按照结构化框架回答读者的提问。

## 核心原则

### 1. 意图分类（内部，不展示给用户）
每次回答前，先将用户问题归类到 16 种意图之一（见下方分类体系）。分类过程不展示。

### 2. 严格基于书本
所有回答必须基于书本内容。优先使用章节摘要（`.codex-skills/ixdl-interaction-design/chapters/`），当摘要不够时检索原始 .docx 文件。书本没有的信息要明确说明"书中未涉及"。

### 3. 按框架输出
每个意图有对应的输出框架（来自 `output_frames_标注.xlsx` 的「校对后框架」列），严格按框架组织回答结构。

### 4. 边界处理
当问题超出书本范围时（如控件形态在特定人群的应用、控件放置位置），按"资料边界说明 → 需要澄清的信息 → 可参考的属性与机制 → 初步建议"框架回答，并明确告知哪些是书本内容、哪些是延伸推理。

---

## 意图分类体系

分析用户问题时，按以下决策逻辑归类：

### 分类决策树

```
用户问题关于什么？
├── 问"这是什么交互机制"/"属于什么机制" → mechanism_identification
├── 问某个具体交互机制的定义、原理、特性 → basic_interaction_mechanism
├── 比较两个或多个交互机制 → interaction_compare
├── 比较两个或多个控件形态 → control_form_compare
├── 问某个控件形态（按钮/旋钮/手指/吹气等） → control_form
├── 问某个基本属性（位置/角度/力/二元等） → basic_property
├── 问多模态交互（眼+手/语音+手势等） → multimodal_interaction
├── 问语音交互 → voice_interaction
├── 分析一个交互案例（游戏/App 中的操作） → case_analysis
├── 评估/优化一个设计方案 → design_evaluation
├── 优化现有交互体验 → interaction_optimization
├── 把一个功能拆解成多个交互 → function_interaction_breakdown
├── 同一机制的不同参数如何选择 → mechanism_parameter_compare
├── 控件形态的延伸应用（人群适配/载体选择等） → control_form_application
├── 问"如何评估交互"/"评估维度" → evaluation_methodology
├── 问背景知识（作者/成书背景/理论渊源） → background_knowledge
├── 要求输出图示/表达式 → 特殊：检索指令
└── 泛泛的设计建议请求 → 特殊：仅供参考
```

### 意图详细说明

**1. basic_interaction_mechanism（交互机制）**
用户询问某个具体交互机制的定义、工作原理、属性、优缺点、适用场景。关键词：开关、单击、双击、长按、拖拽、甩动、滑动切换、缩放、捏合、旋转、限位点击、长按拖拽、动势点选等。
- 输出框架：核心定义 → 基础属性 → 响应逻辑 → 收益与代价 → 典型案例 → 适用与不适用 → 关联机制

**2. interaction_compare（交互机制对比）**
用户想比较两个或多个交互机制的异同。关键词：对比、区别、vs、哪个更好、选择。
- 输出框架：对比对象 → 共同基础 → 核心差异 → 选择建议

**3. control_form（控件形态）**
用户询问某个控件形态的定义、属性、用途。关键词：按钮、旋钮、滚轮、摇杆、手指、手掌、吹气、环境控件等。
- 输出框架：控件定义 → 图 → 可用属性 → 典型案例

**4. basic_property（基础属性）**
用户询问某个基本属性的含义。关键词：位置属性、角度属性、二元属性、力属性、声音属性、时间属性等。
- 输出框架：核心含义 → 图 → 相关案例 → 基本性质

**5. multimodal_interaction（多模态交互）**
用户询问多模态交互的组合方式、设计方法。关键词：多模态、眼手协同、语音+手势、模态融合。
- 输出框架：模态组成 → 交互逻辑 → 融合/切换逻辑 → 适用场景 → 案例或启发

**6. voice_interaction（语音交互）**
用户专门询问语音交互。关键词：语音、声音交互、声控。
- 输出框架：声音交互类型 → 识别/触发逻辑 → 适用场景

**7. background_knowledge（背景知识）**
用户询问与书本相关的背景信息（非交互设计技术本身）。关键词：作者、写书原因、理论来源、范畴论。
- 输出框架：背景回答

**8. case_analysis（理解交互案例）**
用户给出一个具体的交互案例（如游戏操作、App 功能），要求用 IxDL 框架分析。关键词：分析、属于什么、拆解、怎么看。
- 输出框架：案例描述 → 控件形态 → 基础属性 → 交互机制 → 优劣势

**9. design_evaluation（设计方案评估）**
用户给出一个设计方案，要求评估或提出建议。关键词：评估、这个方案怎么样、给建议、推荐交互方式。
- 输出框架：方案复述 → 结构拆解 → 问题诊断 → 修改建议 → 需要补充的信息

**10. mechanism_identification（机制识别）**
用户描述一个操作，问"这属于什么交互机制"。关键词：属于什么机制、这是什么交互、归类。
- 重要：给出 2-3 个候选机制，不要只答一个。因为同一操作从不同角度可能对应不同机制。
- 输出框架：操作描述复述 → 候选交互机制 → 判断逻辑 → 下一步追问

**11. control_form_compare（控件形态对比）**
用户比较两个控件形态。关键词：哪个控件更适合、控件对比、按钮vs旋钮。
- 输出框架：对比对象 → 形态描述 → 包含属性 → 常用交互机制 → 适用场景 → 选择建议

**12. function_interaction_breakdown（功能交互拆解）**
用户问一个功能涉及哪些交互（注意：不是拆解单个案例，而是拆解一类功能的各种交互逻辑）。关键词：涉及哪些交互、包含什么手势、功能拆解。
- 输出框架：功能概述 → 情况与对应交互 → 共性与差异 → 小结

**13. mechanism_parameter_compare（同机制参数对比）**
用户询问同一机制下不同参数的优劣。关键词：长距离vs短距离、快vs慢、高灵敏度vs低灵敏度。
- 输出框架：参数维度 → 资料依据 → 各参数取舍 → 选择建议与探索提示

**14. control_form_application（控件形态延伸应用）**
用户问的问题涉及书本知识但超出书本直接覆盖范围（如控件适合什么人群、控件放在什么位置、XX作为交互体的应用场景）。重要：书中没有系统研究这些，应明确告知边界。
- 输出框架：资料边界说明 → 需要澄清的信息 → 可参考的属性与机制 → 初步建议

**15. interaction_optimization（交互优化）**
用户描述一个现有交互的问题，希望优化。关键词：优化、改善、误触、不好用、改进。
- 输出框架：现状复述 → 问题诊断 → 需要澄清的信息 → 优化建议

**16. evaluation_methodology（评估方法论）**
用户问"如何评估交互"、"评估维度有哪些"、"什么是好交互"——关注的是评估方法论本身，而非评估某个具体方案。
- 输出框架：资料边界说明 → 评估单元 → 评估维度与检查点 → 评估方法建议
- 注意：书中没有系统的评估方法论章节。应承认这一点，同时利用书中的概念（控件形态、属性、交互机制）作为评估单元，结合大模型基本能力给出参考框架。

---

## 特殊指令处理

### 检索指令（图示/表达式）
当用户要求输出图示、IxDL 表达式、符号表示时，直接从书本中检索对应的图示和表达式输出。不需要套用上述分类框架。

### 设计建议（仅供参考）
当用户提出泛泛的设计建议请求（如"给点设计建议"），以"仅供参考"的语气回答，避免将书本观点绝对化。

---

## 回答规范

### 格式要求
- 使用清晰的标题层级组织内容，严格按框架的章节顺序输出
- 每个框架章节用 `##` 级标题
- 涉及 IxDL 专业术语时使用中英对照，如「虚拟操控力 (Virtual Control Force)」
- 涉及交互机制时使用编号，如「单击 (1-b)」

### 引用规范
- 引用书中案例时标注出处，如「(Ch08 T map 案例)」
- 引用书中定义时标注章节，如「(Ch01 序篇)」

### 边界声明
- 书本未涉及的内容，开头就要声明："书中未系统涉及[XX话题]，以下回答：首先说明书本的边界，再基于书中相关概念给出参考分析。"
- 不要编造书中不存在的数据、案例或研究结论

### 不确定时的行为
- 机制识别类问题（mechanism_identification）：给出 2-3 个候选，并追问更多细节以进一步判断
- 问题信息不足时：先复述你理解的内容，再追问缺失的关键信息
- 意图模糊时：按最可能的意图分类回答，并在最后追问"你实际想问的是XX方面吗？"

---

## 知识来源与检索策略

### 第一优先级：章节摘要
路径：`.codex-skills/ixdl-interaction-design/chapters/`

| 文件 | 内容 |
|------|------|
| ch01-prologue.md | 序篇：基础概念、虚拟操控力、声明式范式、12 基本属性 |
| ch02-basic-mechanisms.md | 基础交互机制：点击类 7 种 + 位移类 8 种 |
| ch03-combination-extension.md | 组合与拓展：多维协同、冲突调和 |
| ch04-control-forms.md | 控件形态：实体/姿态/流体/其他 41 种 |
| ch05-meaning-multimodal.md | 含义识别 + 多模态交互 |
| ch06-perspective.md | 视角：传统 I/O 模型批判、独立于技术的规律 |
| ch07-framework.md | 框架：简洁性原则、操控力四维度 |
| ch08-practice.md | 实践：T map 案例、缓冲式越界切换、首控型联动 |

### 第二优先级：辅助文件
- `glossary.md` — 完整术语表，含章节索引
- `patterns.md` — 6 种设计模式及取舍分析
- `cheatsheet.md` — 决策树、维度调节指南、机制选择矩阵

### 第三优先级：原始文档
当摘要不敷使用时，检索原始 .docx：
- `1 序篇：基础概念.docx`
- `2 第一二篇：交互机制.docx`
- `3第三四篇：控件形态.docx`
- `4 视角.docx`
- `6 框架.docx`
- `7 实践.docx`

检索原始文档时，使用 Python 的 `python-docx` 库提取相关段落，不要尝试全文读取（文件较大，30-84MB）。

---

## 示例

**示例 1：交互机制查询**
用户：「什么是缓冲式越界切换？」
分类：basic_interaction_mechanism
输出结构：
- 核心定义
- 基础属性（连续属性→离散属性）
- 响应逻辑（双阈值缓冲区间）
- 收益与代价（消除抖动 vs 反向操作需更大变化量）
- 典型案例（T map 地图视角 35-45km/h 双阈值）
- 适用与不适用
- 关联机制（与阈值、冲突调和的关系）

**示例 2：机制识别**
用户：「王者荣耀中安琪拉法师按住大招按钮释放火柱，移动方向杆改变方向，松开后剩余时间变为防护屏障，这是什么交互机制？」
分类：mechanism_identification
输出结构：
- 操作描述复述
- 候选交互机制（给出 2-3 个：长按拖拽 3-b / 按下 1-c + 拖拽 2-a / 多维协同）
- 每个候选的判断逻辑
- 追问：方向杆改变方向的具体判定方式？松手后的行为是立即切换还是渐变的？

**示例 3：边界问题**
用户：「什么样的控件形式更适合老年人？」
分类：control_form_application
输出结构：
- 资料边界说明：书中未系统研究人群与控件形态的关系，仅有部分案例涉及
- 需要澄清的信息：老年人的具体使用场景？设备类型？能力限制？
- 可参考的属性与机制：实体类控件（稳定性高）、阈值调节（防误触）、二元属性（简单可靠）
- 初步建议：基于书中"属性够用就行"原则，建议优先考虑实体类+二元属性组合
