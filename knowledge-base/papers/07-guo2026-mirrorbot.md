---
id: P07
citation: "Guo, S. G., Yang, Q., Yu, J. J., Niu, W., Yan, Y., Hoffman, G., Leshed, G., & Green, K. E. (2026). 'When We're Looking at the Robot, We See Each Other': A Comparison of Robotic, Mirror-Based, and Hybrid Interventions for Stranger Interaction. CHI '26, Article 1291, pp. 1–34. DOI: 10.1145/3772318.3791832"
venue_tier: "CCF-A"
year: 2026
robot_platform: "other"
study_type: "lab experiment"
sample_size: "N=90 participants organized into 45 stranger dyads; 4 conditions (robot / mirror / hybrid / control)"
has_nao: false
nao_capability_used: ["none"]
topics: ["gaze", "participation", "timing", "privacy"]
evidence_level: "empirical"
---

## Research object
一台携带自适应镜面的社会空间机器人能否通过间接、环境式的目光重定向，让公共空间中的陌生人捕捉到彼此的眼神并开始交谈，而不直接指令他们这么做。

## Method
2×2 析因 / 四条件组间实验（robot / mirror-based / hybrid / control waiting-room baseline），受试者在"只是等候"的掩护故事下不知干预目的，以保留 civil inattention 的自然性。测量采用已验证量表（Social Presence Scale、Relational Communication Scale、Human–Human Liking、Connection During Conversations、整体互动体验）与行为指标（发起次数、距离、时间，附公开 codebook）、RoSAS 机器人社会属性、半结构化访谈；行为统计 + 访谈主题的标准 CHI 混合方法模式。报告标注：确切逐假设统计、完整量表清单与访谈原文须核对全文。

## Experiment
MirrorBot 为带致动自适应镜面的移动机器人，状态在"看见自己 / 通过反射看到他人 / 自我-他人混合"间循环，干预完全是构型性的（调整反射面位置与角度以创造相互注视机会）。90 人配成 45 对陌生人，每对只接触一次；程序为初始等候期、施加操纵、问卷与事后解释。四个假设 H1 会话发起、H2 人际亲近、H3 共同感、H4 整体体验；条件阶梯用于分解机制（镜面单独是否起效、机器人是否额外增值）。

## Key findings
- 会话发起率从控制条件 39% 升至最强干预条件 83%，近乎翻倍，是 H1 最清晰的支持。
- 效果真实但浅：shared attention 仅 23%、emotional disclosure 仅 8.8%——干预降低了迈出第一步的社会成本，但不保证互惠或关系深度。
- 模糊性机制起作用：看到对方而"没有被看见自己在看"降低了第一瞥的社会风险；镜面单独条件对照控制、hybrid 对照镜面单独，分别检验"镜子起作用"与"机器人额外增值"。
- 三条设计含义均由访谈数据经验性导出：Knowing When to Withdraw（适时停止）、Facilitating Rather Than Performing（隐入安排而非成为事件）、Ambiguity as a Design Resource（可否认性让相遇安全）；参与者明确要求 playful 干预需具备 framing、consent 与 alternatives。
- RoSAS 结果显示机器人被感知的社会属性决定同一构型动作被读作"关心"还是"诡异"。

## Design patterns we can reuse
- 把 withdraw / facilitate-not-perform / ambiguity 三条作为 CHI '26 设计指南直接引用，用于 RFA 的 Design Implications 章节。
- 机器人拒绝后的行为应安静、不制造新事件（"知道何时退出"），且暂停本身应模糊到群体无法判断是谁拒绝（"模糊性作为设计资源"）。
- 个体拒绝后非定向行动（一般总结）仍应继续，对应"促进而非表演"：机器人不为被拒绝者停止服务整个群体。
- 用 2×2 / 多条件阶梯分解机制，作为 RFA 无门控 / 静态授权 / 动态拒绝 A/B/C 设计的方法学模板；并把"发起"与"深度"分开测量。

## Claims this paper can support
Claim: An ambient, configurational mirror-based intervention raised stranger conversation initiation from 39% in control to 83% in the strongest intervention condition in a one-shot waiting-room setting. | Status: supported-by-this-paper
Claim: The effect was shallow — shared attention was 23% and emotional disclosure was 8.8% — so initiation gains should not be read as relationship building. | Status: supported-by-this-paper
Claim: Participants required framing, consent, and alternatives for playful interventions, and the authors derive knowing when to withdraw, facilitating rather than performing, and ambiguity as a design resource as design implications. | Status: supported-by-this-paper

## Differentiation from RFA
本文是一次性、二人陌生人破冰：不能支撑持续促进、多方注意分配或长期关系结论；其中的 "consent" 是场景框架与隐含同意，不存在互动中退出的机制——退出是设计者的判断，不是人的权利；公共空间旁观者同意也未解决。RFA 把退出权从设计者重新定位到被干预者：成员匿名拒绝、机器人服从，且撤销后不得自动恢复；模糊性从"保护第一瞥"转为"保护拒绝者不可归因"。83% 只能用于会话发起，23%/8.8% 不可当作 RFA 的结果，只作为效果深度的警示。

## Citation sentence
Guo et al. compare robotic, mirror-based, and hybrid ambient interventions for stranger interaction (N=90 in 45 dyads), finding conversation initiation rising from 39% to 83% but shared attention at only 23% and emotional disclosure at 8.8%, and derive design implications of knowing when to withdraw, facilitating rather than performing, and treating ambiguity as a resource.
