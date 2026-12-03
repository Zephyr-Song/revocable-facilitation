---
id: P05
citation: "Jin, Y., Wang, G., Yang, J., Ma, X., et al. (2026). Eliciting Empathetic Expression Through Robot-Initiated Touch in Companion Scenarios. UIST '26 — 39th Annual ACM Symposium on User Interface Software and Technology. DOI: 10.1145/3830398.3830695"
venue_tier: "CCF-A"
year: 2026
robot_platform: "NAO"
study_type: "formative"
sample_size: "Pilot N=34 (six robot exemplars across three morphologies); elicitation N=18; 451 raw suggestions consolidated into 24 gestures across four emotional situations; virtual Wizard-of-Oz validation"
has_nao: true
nao_capability_used: ["mobility"]
topics: ["emotion", "methodology"]
evidence_level: "design"
---

## Research object
陪伴机器人在表达共情时，应如何主动发起触碰，以及人们在每种情绪情境下认为哪些具体手势合适、令人安慰且不具侵入性。

## Method
经典三阶段 UIST 流水线：pilot 形态筛选 → 用户手势 elicitation（用户作为设计者产出行为，而非为预设选项打分）→ 虚拟环境下的 Wizard-of-Oz 验证。每阶段产出可评审工件（形态候选清单、手势设计空间、验证结果），论证强度取决于三者之间的证据链。虚拟验证以牺牲触觉保真度（压力、温度、顺应性）换取亲密行为的安全、可控、可重复呈现，验证的是"可交流的构型"而非"触觉体验"。

## Experiment
Stage 1：N=34 对六种机器人样例（三种形态族）做形态筛选，先把"哪种身体"固定为显式设计维度。Stage 2：N=18 针对陪伴机器人的情绪情境设计触碰行为，得到 451 条原始建议，合并为 4 种情绪情境下的 24 种触摸手势。Stage 3：在虚拟环境中以 WoZ 控制演示手势，由评估者判断表现力与可接受度。报告标注：完整作者名单、确切情绪标签与情境描述、形态分类法、合并编码信度、验证测量须对照 proceedings PDF 核对；NB 固定能力词表无独立的"手臂手势"项，此处 mobility 指 NAO 的拥抱手臂构型（上肢关节动作），非行走。

## Key findings
- 主要发现是一个从 451 条原始建议凝练出的 24 手势设计空间，按情绪情境与机器人形态交叉组织，价值在于结构而非数量。
- 偏好构型中，NAO 类人形在安抚低落/抑郁情绪者时出现"拥抱手臂"手势：结论不是"拥抱令人安慰"，而是"人形手臂构型的拥抱在该情绪情境下是被接受的形式"。
- WoZ 验证支持手势从描述到实际表演后仍可被按预期识别，闭合了用户生成与感知可懂度之间的循环（受虚拟环境限制）。
- 以四种情绪为组织轴表明可接受度是情境依赖的：不存在单一的"共情触碰"，而是情境索引的手势族。
- 同意不对称是结构性的：机器人发起触碰、人只是接受者；研究中的互动不给接受者在接触当下通过同一触觉通道发出"现在不要"的渠道。

## Design patterns we can reuse
- 采用 pilot → elicit → validate 的论文结构：先在前置章节给出一个可命名的设计空间，再建系统、做研究（RFA 的拒绝 affordance 空间可如法炮制）。
- 把设计工件做成"可枚举、按情境与载体条件化、经过验证"的条目：拒绝 affordance 应按权威状态与注意通道索引，而非提供一个无差别的"拒绝"按钮。
- 把 NAO 当作已被文献赋予情感化身体互动可读性的平台：它在 RFA 中的 gaze 与点名落在一个参与者已按社会性解读的身体上。
- 在 related work 中把"同意缺口"写成对照：即使善意的发起式设计也省略了用户侧控制，RFA 的拒绝界面正是对此的回应。

## Claims this paper can support
Claim: A user-elicited design space for robot-initiated empathetic touch can be built as a morphology × emotion taxonomy (451 raw suggestions consolidated into 24 gestures spanning four emotional situations). | Status: supported-by-this-paper
Claim: A NAO-type humanoid with a hugging-arm configuration is an accepted form for comforting a person in a low-affect/depressed state. | Status: supported-by-this-paper
Claim: The pilot → elicit → validate pipeline is a workable template for specifying intimate, high-risk robot behaviors as a reviewable design space. | Status: supported-by-this-paper

## Differentiation from RFA
本文研究机器人可以做什么来向人表达共情，只问人们"接受什么"；不研究注意分配、群体动态、拒绝或权威，且互动是单向的（机器人→人），验证在虚拟环境完成、未测真实接触力或生理舒适，单一队列与四种情绪限制推广。RFA 是其镜像问题：人必须能拒绝机器人指向自己的公开注意，且拒绝须匿名、不可归因；把设计对象从"机器人的表达"换成"用户的权威"。引用时只用其流水线与工件标准，不把它当作关于触碰、手势或情绪的实质证据来源。

## Citation sentence
Jin et al. demonstrate a pilot–elicitation–validation pipeline that produces a 24-gesture, morphology- and emotion-conditioned design space for robot-initiated empathetic touch — including a preferred NAO hugging-arm configuration — and argue that intimate robot behaviors should be specified through user-derived design spaces rather than designer intuition.
