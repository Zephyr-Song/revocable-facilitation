---
id: P02
citation: "Houtti, M., Zhou, M., Terveen, L., & Chancellor, S. (2025). Observe, Ask, Intervene: Designing AI Agents for More Inclusive Meetings. CHI '25, Yokohama. DOI: 10.1145/3706598.3713838"
venue_tier: "CCF-A"
year: 2025
robot_platform: "virtual"
study_type: "formative"
sample_size: "N=68 across 12 groups of 4–7 (5 control n=28, 5 treatment n=29, 2 researcher-triggered treatment n=11); 9 ideation sessions; 18 interviews"
has_nao: false
nao_capability_used: ["none"]
topics: ["authority", "privacy", "participation", "decision_quality"]
evidence_level: "empirical"
---

## Research object
一个"虚拟联席主持"AI agent 应如何在视频会议中介入以让会议更包容（让所有与会者按自身意愿参与），以及谁应被允许作出这种介入。

## Method
三阶段混合方法：9 场与在职 VC 用户的 ideation 会话（约 30 分钟设计活动 + 15 分钟 Jamboard 草图展示）提炼特征；基于规则的 Discord bot（Discord.py + Selenium + 自定义 JS，每秒监测发言时长，R/ggplot2 图表私信发送）实现 Observe–Ask–Intervene；随后做形成性 between-subjects 实验室研究，归纳式主题分析 + Welch 双样本 t 检验。研究明确为 formative，不检验预注册假设。

## Experiment
Stage 1：9 场 ideation（D1–D9，报酬 $20，IRB 批准）。Stage 2：Observe 触发规则为 8 分钟后非主持者发言超过平均值两倍或低于一半，或会议时间过半（保证 30 分钟会议第 15 分钟前必有一次 Ask）；Ask 为三条 yes/no 问题（Q1/Q2 改编自 Davison 会议评估量表）+ 可选匿名留言；Intervene 向主持人发送私有条形图（发言少者置顶、名字字号与发言时长成反比，主持人自身时长被排除），向发言过多者发送相对时长，每 4 分钟更新、接收者麦克风静默 ≥5 秒才投递。Stage 3：10 分钟 "Lost at Sea" 15 项个人排序 + 30 分钟小组会议 + Qualtrics 问卷（Davison 五构念，省略 E1/E4 故 Efficiency 未入主表）+ 约 13 分钟访谈 18 人（10 名发言少者、3 名发言多者、5 名主持人）。

## Key findings
- 9 场 ideation 一致自发产生"观察—询问—干预"模式，并要求温和、私密地介入；OAI 是参与者生成的规范模型而非研究者强加。
- 即使假设完美推断，参与者仍偏好"先问"：U10 表示 "I like retaining agency, so I would still prefer it to ask questions than try to analyze my face."
- 17 名被询问的发言少者中仅 4 人认为 co-host 分心、10 人不认为；参与度随问题数衰减（14 回答至少一题、11 回答前两题、仅 7 回答全部三题）。
- 干预未能改变行为：3 名发言过多者中仅 1 人查看消息，2 人错过全部消息；反馈被合理化（H4 在 13 分钟会议中发言 68.7%，仍坚称 "I didn't feel that anybody was hogging the talking time"）。
- 感知改善来自"在场"而非干预本身：Communication 8.45 vs 6.18 (p = .005)、Status Effects 7.83 vs 6.05 (p = .04)，但 Table S2 显示排除干预组后模式相同（AI placebo effect）。

## Design patterns we can reuse
- 把 OAI 的 per-incident ask 提升为持久的集体授权（RFA Condition B：群体一次性授予、持续有效），再做 A/B/C 阶梯分解。
- 匿名拒绝 + 第三方 veto（Condition C）直接回应 rationalization：不需要说服对方接受，只需要机器服从一个硬性私有控制。
- yes/no 问题降低认知负荷、把回答负担分散到多个用户；但须把询问频率当作成本测量（14→11→7 的衰减）。
- 私有可视化设计：为特定角色（主持人）保留特权信息，其正当性来自角色义务而非数据本身；同时避免公开显示让发言少者尴尬。

## Claims this paper can support
Claim: Stakeholders spontaneously demand an Observe–Ask–Intervene sequence, and under-participators prefer being asked even when perfect inference is assumed. | Status: supported-by-this-paper
Claim: Critical feedback from a private AI co-host was frequently rationalized away rather than acted upon, and subjective meeting-rating improvements persisted even when intervention groups were excluded. | Status: supported-by-this-paper
Claim: Engagement with the Ask phase decays as the number of questions increases (14 → 11 → 7 across three questions). | Status: supported-by-this-paper

## Differentiation from RFA
OAI 把 ask 实现为构建时固定的、逐事件的询问；没有群体授予/限制/撤销/恢复权威的生命周期，没有第三方 veto，也没有具身注意可被拒绝（虚拟文本 agent，无 gaze）。参与者还会把批评合理化，而系统除了说服之外没有追索手段。作者称研究为 formative，40 名处理组中有 11 人为研究者手动触发，且有伪随机分配，不能做因果结论。RFA 把 ask 从"提示"升级为"可授予、可挑战、可撤销、可被个体匿名否决的动态权利"，并在物理共在的具身机器人上检验；诚实边界是：refusal 从来不是 OAI 的研究问题，应表述为互补而非缺陷。

## Citation sentence
Houtti et al. derive an Observe–Ask–Intervene framework from nine ideation sessions and a formative lab study (N=68), showing that stakeholders prefer to be consulted before an AI co-host intervenes while private feedback is often rationalized away and subjective meeting gains arise from mere presence rather than the intervention itself.
