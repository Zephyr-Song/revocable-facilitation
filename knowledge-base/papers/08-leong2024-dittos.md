---
id: P08
citation: "Leong, J., Tang, J., Cutrell, E., Junuzovic, S., Baribault, G. P., & Inkpen, K. (2024). Dittos: Personalized, Embodied Agents That Participate in Meetings When You Are Unavailable. CSCW '24 — PACM HCI 8, CSCW2, Article 494, pp. 1–28. DOI: 10.1145/3687033"
venue_tier: "CCF-A"
year: 2024
robot_platform: "virtual"
study_type: "qualitative"
sample_size: "6 focus groups (n=24) + Wizard-of-Oz study (10 groups, n=39)"
has_nao: false
nao_capability_used: ["none"]
topics: ["authority", "participation", "decision_quality"]
evidence_level: "empirical"
---

## Research object
当一个不可或缺的人无法与会时，一个形似本人、声似本人、掌握其知识的具身 agent（Ditto）代表其参会，会如何影响会议的社会结构，以及权威如何被委托与问责。

## Method
两阶段混合方法：6 场焦点小组（n=24，大型科技公司员工）勾勒"哪些会议适合/不适合"的规范地图与社会可接受性关切；随后 Wizard-of-Oz 实地研究（10 组、n=39）在真实工作会议中对比 Ditto（个性化身份）与 Delegate（同能力、无个人相似性的对照），顺序平衡以隔离"个性化身份"这一变量。测量含会议观察、会后感知在场/信任与决策影响问卷、关系动态访谈；定性主导，因果主张靠 Ditto/Delegate 对比。报告标注：轶事原文、访谈主题、量表与统计须核对全文。

## Experiment
Stage 1 焦点小组产出适用/不适用会议类别、社会可接受性关切与视觉特征反馈。Stage 2 团队以两种平衡配置开会：Ditto 在视觉与声音上个性化且了解缺席者；Delegate 具备同等能力但无可辨识的本人特征。因实时个性化无法可靠自动化，由人类操作者按脚本驱动（作者明确披露，不主张自主性）。关键观察包括 "sanctioned reason" 机制——群体在找到可接受的、正当来自本人的理由后才赋予话语完整权威；以及把错误归因于 AI 幻觉、不愿与 agent 争论、Marie Antoinette 式"让她们吃蛋糕"的声誉风险案例。

## Key findings
- 适用性是规范地图：例行低风险信息会议被认为合理；高风险谈判、敏感人事议题与仪式性会议被认为不适合——这些场景中"本人在场"本身就是意义，定义权在群体而非技术。
- Ditto 相比 Delegate 引发更强的在场感、信任与报告的决策影响；因会议与能力相同、仅身份链接不同，效果归因于个性化身份而非具身本身。
- 个性化委托同时产生礼仪、声誉与问责风险：对agent 的义务类似对人；agent 的措辞就是本人的措辞；出错时责任在操作者、本人还是设计者之间弥散。
- 群体寻找 "sanctioned reason" 后才授予权威，说明授权是持续的诠释性成就而非一次性转移；幻觉化归因保护本人却抽空 agent 权威；不愿争论显示群体缺少舒适的反对渠道。
- 委托是一次性且由本人所有的：不存在群体质疑的地位、会中撤销或集体授权，本人的权威被假定而从未被协商。

## Design patterns we can reuse
- 用"权利—责任对称性"论证可撤回性：使 agent 以权威说话的机制同时使其话语可归因于群体，因此群体必须有持续撤回授权的通道（RFA 的 ACTIVE/PAUSED/REVOKED 状态）。
- "不愿争论"是设计需求：点名注视会造成同样的顺从，需要低社会成本的匿名拒绝通道，把反对从社交尴尬变为结构性支持。
- 把 "sanctioned reason" 落到门控：每次介入都查询当前状态与 deny reason（`PermissionChecker.decide()`），而非一次性假定权威。
- 借 Ditto/Delegate 方法：在保持能力不变的前提下操纵权威归因，可直接用于 RFA 的条件 B vs C。

## Claims this paper can support
Claim: Personalized identity — not mere embodiment — increases an agent's felt presence, trust, and decision influence in meetings (Ditto versus Delegate). | Status: supported-by-this-paper
Claim: Personalized delegation creates etiquette, reputation, and accountability risks; the same identity link that creates trust also creates liability. | Status: supported-by-this-paper
Claim: Groups seek a 'sanctioned reason' before granting an agent's utterance authority, discount statements as AI hallucination, and are reluctant to argue with the agent. | Status: supported-by-this-paper

## Differentiation from RFA
本文研究的是一个缺席的本人向 agent 委托代表自己发言，委托由本人所有、一次性且不可被群体挑战；它描述授权是持续的、质疑能力在萎缩，但没有提供授予、挑战或撤回权威的机制，也没有会中撤销或集体授权。仅一家公司文化、新奇效应与 WoZ 限制推广；问责被描述而未实际分配。RFA 的问题是把委托方从"单一本人"换成"在场的群体"：成员共同授予、挑战、撤销机器人引导注意的权威，并补上本文参与者发现缺失的匿名拒绝渠道。引用时先承认委托框架，再把增量定位为集体授权 + 可撤回性 + 匿名拒绝。

## Citation sentence
Leong et al. show through focus groups (n=24) and a Wizard-of-Oz meeting study (10 groups, n=39) that an embodied agent personalized to an absent principal evokes greater presence, trust, and decision influence than a non-personalized Delegate, while creating etiquette, reputation, and accountability risks and revealing authorization as an ongoing, 'sanctioned-reason'-dependent interpretive achievement.
