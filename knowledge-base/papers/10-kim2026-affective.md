---
id: P10
citation: "Kim, J., Jung, M., Kang, D., Rhee, T. J., Kim, D., & Kim, K. (2026). Affective and Cognitive Feedback from a Robot for Human-attributed Failure Handling. CHI '26, Article 819, pp. 1–16. DOI: 10.1145/3772318.3791738"
venue_tier: "CCF-A"
year: 2026
robot_platform: "NAO"
study_type: "lab experiment"
sample_size: "N=60; 4×2 mixed-factorial experiment; manipulation check: 76.67% of participants attributed the failure to themselves"
has_nao: true
nao_capability_used: ["TTS"]
topics: ["emotion", "decision_quality", "methodology"]
evidence_level: "empirical"
---

## Research object
当协作任务失败且责任被归因于人（human-attributed failure）时，机器人协作者应如何用情感性反馈（安慰、共情）或认知性反馈（指导、纠正）回应以修复协作体验，以及这些规范是否从人类协作者迁移到机器人。

## Method
4×2 混合析因实验：被试间因素为协作者类型（实体 NAO vs 人类同谋 confederate），被试内因素为四种脚本情境（成功基线、情感反馈 FAF、认知反馈 FCF、无反馈 FNF）。任务为协作积木堆叠（失败可重复、由情境设计归因于人、双方共同承担角色），失败事件被标准化。测量三个已验证构念：teamwork quality（任务过程）、perceived copresence 与 intimacy（社会关系）；混合模型比较 + actor×feedback 交互检验。报告标注：量表来源、同谋脚本与确切统计量未核实，直接引用前须核对全文；NAO 在本报告中仅被确认使用言语/反馈通道，其他能力未提及。

## Experiment
N=60，每人以同一协作者类型经历四种反馈情境；操纵检查为参与者是否接受"失败由自己造成"的归因：76.67% 归因于自己（约四分之一未如此归因，是次要分析空间）。分析逻辑：被试内对比检验反馈优于沉默，构念间差异检验 specialized 假设，协作者间模式一致则支持团队层面的规范迁移（而非机器人特有）。

## Key findings
- 在人类归因的失败之后，情感性与认知性反馈相对无反馈条件都改善了协作结果——沉默是最差的回应，恰当的回应能修复体验。
- 反馈风格存在专门化：情感反馈主要作用于社会关系层（copresence、intimacy），认知反馈主要作用于任务过程层（teamwork quality）；两者不是同一事物的强弱版本。
- 效应模式在机器人与人类协作者之间一致：一旦接受"队友"框架，人们把同样的团队规范施加于机器人协作者，是 actor-independent 的团队期待。
- 操纵检查支持前提：76.67% 的参与者把失败归因于自己，验证设计的核心假设，同时提示少数人未作此归因。
- 方法本身是贡献：实体机器人、标准化可重复的关键事件、多构念量表、对关键归因的操纵检查、混合模型分析构成严谨 HRI 实验范本。

## Design patterns we can reuse
- 用本文的报告架构作为 RFA 评估章节的方法学范本：因素与水平的设计表、构念量表清单、对关键感知的操纵检查、含被试内对比与交互检验的混合模型报告。
- 把机器人反馈风格固定为控制变量：既然机器人言语会改变 teamwork/copresence/intimacy 感知，A/B/C 条件间若变化就会把差异归因于语气而非权威协议。
- 中性、非评价性的机器人行为白名单：评价性反馈会移动感知，故 RFA 的促进者只做结构性动作，不做判断。
- 事件触发式测量（标准化失败 + 事件后即时评分）作为 RFA 干预窗口日志与非自愿曝光即时评分的模板；操纵检查用于验证 grant/refuse 被正确理解。

## Claims this paper can support
Claim: After a human-attributed failure, both affective and cognitive robot feedback improved collaboration outcomes relative to no feedback. | Status: supported-by-this-paper
Claim: Affective feedback primarily improved socio-relational constructs (copresence, intimacy), whereas cognitive feedback primarily improved perceived teamwork quality. | Status: supported-by-this-paper
Claim: The pattern of feedback effects did not differ between a physical NAO and a human collaborator, indicating actor-independent team-level expectations; 76.67% of participants self-attributed the failure. | Status: supported-by-this-paper

## Differentiation from RFA
本文是二人的失败修复研究：没有群体、没有权威、没有集体决策；"团队层面"仅指两方协作；规范迁移只针对反馈规范，并未证明同意或拒绝规范也迁移，作者没有走出这一步。脚本化单一任务、短期效果、同谋表现差异、约四分之一未作自我归因均限定结论。RFA 检验的是促进者规范（尊重拒绝）能否迁移到一台引导群体注意的机器人，并在群体中检验；引用为方法与规范迁移的桥接，不引用为关于群体或权威的证据。

## Citation sentence
Kim et al. run a 4×2 mixed-factorial study (N=60) with a physical NAO versus a human collaborator, finding that after human-attributed failures both affective and cognitive feedback improve collaboration, that affective feedback targets copresence and intimacy while cognitive feedback targets teamwork quality, and that these patterns transfer across actors.
