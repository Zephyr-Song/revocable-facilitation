---
id: P04
citation: "Sebo, S., Stoll, B., Scassellati, B., & Jung, M. F. (2020). Robots in Groups and Teams: A Literature Review. CSCW '20 — PACM HCI 4, CSCW2, Article 176, 36 pages. DOI: 10.1145/3415247"
venue_tier: "CCF-A"
year: 2020
robot_platform: "other"
study_type: "systematic review"
sample_size: "not applicable (systematic review; corpus of 103 peer-reviewed papers containing 101 distinct human-subjects studies, not a participant sample)"
has_nao: false
nao_capability_used: ["none"]
topics: ["authority", "gaze", "participation", "methodology"]
evidence_level: "review"
---

## Research object
机器人在人群与团队中扮演什么角色，以及机器人的行为如何影响个体、并进而影响人与人之间的关系与群体动态。

## Method
系统性文献综述：检索 HRI (522 full papers)、RO-MAN (~3,000)、IJSR (438)、THRI (119)、Google Scholar、CSCW 2017 Robots in Groups Workshop 论文并做引用追踪，截止 2019 年 4 月；题录摘要筛选余 197 篇，全文阅读后纳入 103 篇论文 / 101 项人类受试者研究。按机器人类型、有无头与眼、控制方式、角色、行为，群体构成/规模/类型，以及实验设置编码；综合产出角色分类、dual-influence 原则、Human-Robot Group IPO 框架。作者按 "Sarah Sebo" 署名（早期同名 "Sarah Strohkorb Sebo"），合作者为 Brett Stoll（非 "Michael Stoll"）、Brian Scassellati、Malte F. Jung（Cornell）。

## Experiment
无原始实验。语料画像：82% 研究为实验性；between-subjects 每条件组数 1–373，中位数 12；57.4% 为实地研究（HRI 2018 full papers 中仅 16.7%）；83% 机器人有头与眼，67.8% 全自主、32.2% wizarded；Robovie 出现在 16%、Nao 出现在 15% 的研究中（本综述自身不做 NAO 实验）。报告标注一处内部不一致：单次实验的比例在 Section 2 为 79%、Section 4.3 为 75%，引用时须谨慎。早期草稿曾误引 DOI 10.1145/3415232，正确值为 10.1145/3415247。

## Key findings
- 角色分类法：follower（回应倡议、服从指令、服务任务）、peer（像人一样发起与推进互动）、leader（发起、引导、促进）；结构上 leader 主导重复信息传递，peer 常见于陪伴与学习，follower 在出错代价高的场景更受偏好。
- Dual influence：机器人同时作用于被指向的个体与他人之间的人际动态（如提升老年人言语互动、调解儿童资源冲突、使冲突更显著、"ripple effect" 研究中机器人的言语脆弱性提高了人类成员的脆弱性）。
- 微小的非言语变化产生大的群体效果：群体能识别机器人 gaze 及其指向对象；gaze 配合微笑与停顿影响话轮转换与会话角色；身体朝向与 gaze 提升头脑风暴中的被包容感；有机、可打断的手势增加互动人数与时长。
- 权威作为主题出现但未被治理化：实验室任务组研究过冲突解决、调解、同步与"决策权分配"[57]，但角色被编码为固定的描述性属性，不存在授予、挑战、暂停、撤销的生命周期。
- 方法上以短时、单次、拟人化设置为主；综述呼吁长期多会话研究、更好的群体层面测量、以及非拟人平台（Micbot、Kip）。

## Design patterns we can reuse
- 用 dual-influence 原则作为方法论依据：同时测量个体结果（拒绝自由、非自愿曝光）与群体结果（协调成本、参与 Gini、决策质量），只测个体舒适会被 CSCW 审稿人指为遗漏核心教训。
- "小行为大效果"为限制机器人行为库提供正当性：把 NAO 限定在中性、最小的非言语动作，因 gaze/朝向从来不是纯装饰。
- 用 Human-Robot Group IPO 框架组织变量：输入（个体/机器人/群体/环境）经互动过程中介影响群体结果；过程驱动结果则过程必须可观测（三通道事件日志）。
- 把 RFA 定位为 leader/facilitator 角色的新变体：领域前提是"机器人越来越多地在群体中行动"，增量是"角色权威可协商"。

## Claims this paper can support
Claim: Robots in groups exert a dual influence on the addressed individual and on human-to-human relations, so group studies must measure both levels of outcome. | Status: supported-by-this-paper
Claim: Groups are not scaled-up dyads — engagement, intergroup bias, divided attention, and externalized mental states all differ in group settings. | Status: supported-by-this-paper
Claim: Reviews of group HRI catalog decision-making authority as a topic within task groups but treat the robot's own role as a fixed design decision, with no lifecycle of granting, challenging, or revoking it. | Status: supported-by-this-paper

## Differentiation from RFA
这是二手综述（2019 年 4 月截止，早于 LLM agent 浪潮），描述性而非规范性：角色被编码为固定属性，权威不是 IPO 框架中的变量，也没有谁应对机器人介入负责的问题。语料以单次、拟人机器人为主，单次实验比例在文内自身不一致（79%/75%）。RFA 增加的是规范性层：把权威从设计常数变成运行时状态（授予/挑战/暂停/撤销），并将 gaze/点名置于权限门控之下。诚实边界：关于具体效果的断言应引用其原始研究，而非综述本身。

## Citation sentence
Sebo et al.'s systematic review of 103 papers (101 studies) establishes a follower/peer/leader role taxonomy for robots in groups, the dual-influence principle whereby robots affect individuals and human-to-human relations alike, and a Human–Robot Group IPO framework, while treating robot authority as a fixed design decision rather than a negotiable resource.
