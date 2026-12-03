---
id: P03
citation: "Agarwal, D., Shahid, F., & Vashistha, A. (2024). Conversational Agents to Facilitate Deliberation on Harmful Content in WhatsApp Groups. CSCW '24 — PACM HCI 8, CSCW2, Article 491, 33 pages. DOI: 10.1145/3687030"
venue_tier: "CCF-A"
year: 2024
robot_platform: "virtual"
study_type: "qualitative"
sample_size: "N=21 semi-structured interviews (60–90 min each; 12 female / 9 male; ages 20–42, M=28.1; 11 urban, 10 peri-urban/rural)"
has_nao: false
nao_capability_used: ["none"]
topics: ["privacy", "participation", "decision_quality"]
evidence_level: "empirical"
---

## Research object
一个会话 agent 能否帮助加密的 WhatsApp 私聊群成员对群内有害内容（谣言、仇恨言论、极化、政治/宗教宣传）进行公开而包容的审议（deliberation）。

## Method
21 名印度 WhatsApp 用户的半结构化访谈（60–90 分钟，≈20 小时录音、190 页转录、156 个编码）+ WhatsMock 设计探针 + 设计工作表；归纳式主题分析，编码映射到 Friess 与 Eilders 的 design/process/outcome 三构念，形成 hybrid inductive-deductive（abductive）设计。作者有意选择探针而非 Wizard-of-Oz 或可用原型，以保护私人在线空间的隐私。

## Experiment
便利抽样 + 滚雪球抽样（含印度农村非营利机构合作），理论饱和时停止于 21 人；群体规模 4–200。探针展示虚构 "Best Friends Forever" 群中一条被标记"多次转发"的消息（"All vaccinated people will die within 2 years"，取自印度事实核查网站）。agent 三阶段：Activation 发准确性 nudge 并声明将 DM 提问；Polling Opinions 通过 DM 要求 1–10 评分与理由；Summarization 向群内回报平均分与匿名意见（探针显示 4 小时延迟）。参与者观看三类有害消息之一（COVID 虚假信息、钓鱼骗局、政治极化内容），并填写 "Let's Design this Bot Together!" 工作表（激活策略、联系谁、等待时间、无回应处理、匿名 vs 序列化、逐字 vs 改写等）。报酬 INR 300（≈$3.67）。

## Key findings
- 所有参与者一致同意摘要意见应匿名，并主动要求随机化顺序、改写与编辑，以防通过回复速度或语言风格去匿名化（P13: "No, the names should not be mentioned..."；P2: "The most extremist voices are the loudest, and that does not represent the group."）。
- 参与者欣赏 agent 提问而非宣告的中立性：P10 指出若由人直接说 "Uncle you are wrong" 会出问题，而 agent 转述"某成员认为可能不实"则温和可接受；极化群体不会信任站队的召集人。
- 激活方式是三方权衡：启发式触发有误报风险；AI 触发引出"若全知何必审议"的质疑；手动匿名激活保护隐私与能动性，但在彼此知道立场的小群体中可被猜出，因此一致认为手动激活更适合大群。
- 参与设计决定"谁的声音算数"：问所有人会让多数主导，随机子集省工但可能排除少数；P10 提出 ≤10 人全问、更大群随机问 10 人；参与者普遍拒绝外部人（无群体语境）与"资深"成员（P6：WhatsApp 上资历不可测）。
- 审议效果有严重边界：小群体可去匿名化并引发苦涩、匿名可纵容人身攻击；P7 判断在回声室中审议针对"钟形曲线中间的人"是无效的，部分参与者认为直接标记比审议更有用。

## Design patterns we can reuse
- 把匿名当作设计需求而非附加项，并在"可观察痕迹"层面工程化：随机化顺序、改写文本、去除泄露亲密关系的标点/缩写，而不只是去掉名字。
- 中性化机器人行为：agent 不表态、只转述与提问，维持其作为召集人的正当性。
- 低努力的拒绝/回应设计：参与者明确要求 AI 降低发声成本（P10 要求 "cut out the verification part, the part that my grandmother can't do by herself"），可用下拉选项、合并通知。
- 把"隐私 vs 群体动态"作为核心张力写进 RQ：小群体中触发者或意见作者可被推断，这是拒绝界面必须处理的失效模式。

## Claims this paper can support
Claim: Members of encrypted WhatsApp groups unanimously require anonymity for summary opinions, and actively request randomized ordering and rephrasing to prevent de-anonymization by response speed or linguistic style. | Status: supported-by-this-paper
Claim: Members value an agent that asks rather than declares, because neutrality is what makes it acceptable to a polarized group. | Status: supported-by-this-paper
Claim: Activation, participation, and duration design choices determine whose voices are represented in deliberation; participants judged manual activation more suitable for larger groups. | Status: supported-by-this-paper

## Differentiation from RFA
本文是访谈与设计探针研究：没有机器人、没有 gaze、没有真实行为数据，也不涉及物理共在或公开注意。其审议价值的论证来自协商民主理论而非实测结果，参与者自己也怀疑对虚假信息的效力；单一探针（含作者设定的 4 小时延迟）未比较替代性匿名机制。RFA 把匿名从异步文字 Medium 迁移到具身机器人在场、拒绝更难隐藏的情境：拒绝不能藏在 DM 里，只能藏在"无差别回应的缺席"中，并进一步测量让这种沉默生效的协调成本。引用时必须标明是"来自不同媒介的动机性证据"，不是关于机器人的发现。

## Citation sentence
Agarwal et al. show through 21 interviews and a design probe that members of WhatsApp groups treat anonymity — engineered at the level of observable traces such as response order and writing style — as a precondition for deliberating on harmful content, and that they prefer an agent that asks rather than declares.
