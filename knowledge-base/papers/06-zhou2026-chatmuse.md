---
id: P06
citation: "Zhou, S., Frangi, J., Rivera Rodriguez, D., Alghofaili, R., Johnson, J. G., Li, L., Ma, R., Lisetti, C., & Chen, C. (2026). ChatMuse: Supporting In-Person Small-Group Conversation Experience with a Proactive Assistive AI Agent in Mixed Reality. UIST '26, Article 122, 19 pages. DOI: 10.1145/3830398.3830487"
venue_tier: "CCF-A"
year: 2026
robot_platform: "virtual"
study_type: "lab experiment"
sample_size: "Formative N=10 (two groups of three, one of four); evaluation N=18 in six groups (five groups of three, one of four), three 15-minute sessions per group; 209 and 271 AI-generated rationales analyzed"
has_nao: false
nao_capability_used: ["none"]
topics: ["timing", "participation", "gaze", "privacy"]
evidence_level: "empirical"
---

## Research object
一个通过 MR 头显交付的主动式 AI agent，如何在面对面三人/四人小组中实时支持"唯一佩戴者"，分析全员言语与非言语线索并只向佩戴者呈现建议。

## Method
形成性研究（N=10：人口学问卷 + ICSI 量表 + 焦点小组 + Meta Quest 3S 上两个 provotype：WoZ 式 PT1 与 GPT-4o-mini 问答式 PT2）导出三条设计考量（DC1–DC3）；随后系统由两条流水线组成：feedforward inference pipeline 用 LLM 主动决定是否介入并生成建议，feedback enhancement pipeline 用佩戴者后续 gaze 估计有用度以改进后续支持。系统以 Meta Quest Pro 眼动 + Orbbec Femto Bolt RGB-D/Azure Kinect 多人姿态 + 外部麦克风转写与说话人分离感知群体。评估为 within-subject 三条件 Latin square + 混合方法（问卷、Friedman、Tau-U、焦点小组、AI 推理文本分析）。

## Experiment
Formative：3 组（2×3 人、1×4 人），年龄 M=25.5 (SD=3.5)，主题在组间平衡。评估：18 人分 6 组（5×3、1×4），年龄 M=26.1 (SD=4.0)，每组一人佩戴头显；P18 中途退出由研究者补位（不参加事后焦点小组）。三条件 C_baseline（仅 passthrough）/ C_NoFeedback（关闭反馈增强）/ C_ChatMuse（双流水线），Latin square 平衡；三个主题 T1 AI 与未来职业、T2 加勒比冬假旅行、T3 医疗 VR，每场约 15 分钟。测量：全员 NASA-TLX、佩戴者 SUS、Q1–Q5 Likert 陈述；客观指标 proactive rate、participation inequality（发言时长占比标准差）、support adoption score（示例语句与后续话语 embedding 最大余弦相似度，all-MiniLM-L6-v2）。建议限 50 词、项目符号；若点名某成员，浮层放在其头顶，否则随佩戴者注视放置以保持眼神接触。

## Key findings
- 萃取 7 项收益主题：降低会话摩擦、提供总结语境、提供关键背景信息、帮助开启新话题、强调会话语境、延展当前话题、作为灵感来源；参与者珍视可阅读/忽略/改写的 "full options"。
- 主动率高且有门控：C_NoFeedback 87.98% (SD 8.57)、C_ChatMuse 89.91% (SD 6.83)，但推理文本显示 agent 常主动选择不介入（如某人已取得话轮、佩戴者已投入）。
- 反馈增强改善落地与贡献：C_ChatMuse 下六组 participation inequality 全部下降（G5 31.43%→7.96%；G4 16.51%→2.80%），support adoption 每组上升，G3–G6 的 Tau-U 显著（G3 0.35→0.50, τ=.55, p=.008；G6 0.47→0.61, τ=.49, p<.001；G1–G2 不显著）；推理从话题级转为当下情境级。
- 浮层放置基本可用但滞后于快速注视转移：P7、P14 希望文本"带着透明视图跟着他移动"，是 DC3 在动态注意下的具体失效。
- SUS 与 NASA-TLX 各条件间无显著差异；Q1 倾向支持，故收益主张是方向性、定性 grounded 的，不是确证性效果检验。

## Design patterns we can reuse
- 用 baseline / no-feedback / full 的组件禁用阶梯作为 RFA A/B/C（无门控 / 静态授权 / 动态拒绝）的实验模板。
- "支持不得遮蔽被感知的人性线索"的功能互赖论证，可迁移为 RFA 的拒绝可见性原则：拒绝不得遮蔽群体赖以运作的社会现实。
- 采用 within-subject + 焦点小组 + 客观行为指标的组合，并诚实报告空结果；RFA 可预先设定协调成本的非劣效性检验而非期待所有量表都显著。
- 保留行为→未来支持的自适应回路作为日志驱动调优的方法学先例，但须补上用户对 agent 本身的治理（静音、限制感知、撤销权威）。

## Claims this paper can support
Claim: ChatMuse provides private, proactive AI support to a single wearer in in-person small groups, with formative and evaluation data yielding seven benefit themes. | Status: supported-by-this-paper
Claim: A gaze-based feedback-enhancement pipeline reduced participation inequality in all six groups and increased support adoption, with significant Tau-U effects in G3–G6. | Status: supported-by-this-paper
Claim: Standardized usability and workload instruments (SUS, NASA-TLX) showed no significant differences across conditions, while subjective engagement favored support. | Status: supported-by-this-paper

## Differentiation from RFA
ChatMuse 只帮助一名佩戴者，却感知并分析所有未被帮助的成员，制造了群体内的能力不对称；它没有用户对 agent 的治理模型（不能静音、限制感知或撤销权威），没有公开注意通道（从不点名或注视公开曝光某人），也不研究旁观者同意。因果统计薄弱（6 组、定性为主、SUS/TLX 空结果），且 headpose 只是 gaze 代理、16 分钟以上会话未测。RFA 的差异化承诺是"权威与保护分配给每一位成员"，在具身机器人上问谁可以引导群体的公开注意、成员如何拒绝；RFA 的 between-subjects 设计在因果主张上刻意强于本文。引用为 UIST 赛道背书与设计 foil，不引用为群体公平、旁观者同意或公开曝光的证据。

## Citation sentence
Zhou et al. present ChatMuse, a mixed-reality proactive agent that privately coaches one wearer during in-person small-group conversation, and a formative-plus-evaluation study (N=18, Latin-square three conditions) that extracts seven benefit themes and shows a gaze-based feedback loop reducing participation inequality.
