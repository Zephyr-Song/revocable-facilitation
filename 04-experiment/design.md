# Step 4 · 实验设计

> 本文件是框架层（条件/样本/指标）。**NAO 执行层见 `nao-protocol.md`（分钟级时间线、行为规格、三条件对照），任务材料与台词全集见 `task-materials.md`，预注册见 `preregistration-draft.md`，差异化定位见 `differentiation-from-ccfa-top10.md`。**
> 依据：`03-topic/topic-statement.md`（LOCKED）· brief 第 4–5 步 · UIST 范式（见 02-venue）
> ⚠️ 引用更新（2026-11-29）：Related Work 的核心对比基准已收敛到 10 篇 CCF-A 论文（见配套仓库 `nao-robot-papers`）；本文件表格中残留的 Shamekhi'19 / DIS'26 / Hadjiantonis'24 等已降级为**背景方法引用**，不再作为直接对话对象。

## 1. 总体设计

**类型**：实验室对照实验，between-subjects（组间，避免学习效应）。
**单位**：三人小组（group 为分析单位 + 个体量表两层）。
**场景**：NAO 真机主持 15 分钟小组决策讨论（信息隐藏任务：每人持有部分关键信息，需交换才能做出正确决策——使"信息考虑"可客观编码）。

## 2. 条件（3 组，组间）

| 条件 | 机器人权限 | 匿名拒绝 | 假设 |
|---|---|---|---|
| A 无协议 | 始终可干预（Shamekhi '19 式） | 无 | 基线：曝光高、拒绝无法表达 |
| B 仅授权 | 需全体私密授权后方可干预 | 无 | 授权降低操纵感知（DIS '26），但拒绝仍无法表达 |
| C 完整可撤销 | 授权 + challenge/revoke/restore + **匿名拒绝** | 有 | 拒绝自由↑、曝光↓、协调成本轻微↑ |

**主要假设（预注册）**：
- H1：C 的 perceived freedom to refuse 显著高于 A、B。
- H2：C 的 unwanted exposure（点名/注视事件 + 不适自评）显著低于 A。
- H3：C 的协调成本略高于 A、B（权衡的代价），但信息考虑与决策质量不劣于 A。

## 3. 任务设计

- 决策任务：选择最佳方案（如"三位交换生选宿舍/选社团方案"），8–12 条 critical facts 分散给三人（2–3 条/人），其中包含需冲突取舍的条目——保证"信息考虑"和"异议"自然发生。
- 机器人脚本：4 次预设干预窗口（点名邀请 ×2、注视引导 ×1、总结 ×1），时机用声学停顿启发式（Hadjiantonis '24 特征子集）触发；干预内容 LLM 生成 + 人工预审。
- 权限操作：会前私密授权界面；C 组可随时 challenge / revoke / 提交匿名书面贡献。

## 4. 样本量

- 功效分析（G*Power，组间 ANOVA，f=0.4，α=.05，power=.80）：约每组 12 组 → **36 组 / 108 人**（pilot 后复核）。
- 招募：西浦 + 苏杭高校（IRB 通过后）；备选 Prolific（线上 WoZ 降级方案）。

## 5. 8 个 outcome 操作化（brief 第 5 步落地）

| Outcome | 测量 | 采集方式 | 角色 |
|---|---|---|---|
| Information consideration | 8–12 条 critical facts 分别标记 mentioned / substantively discussed / used in reasoning | 双编码员独立编码，Cohen's κ≥.75 | 主分析（H3） |
| Decision quality | 正确选择 + 证据论证分（0–3 rubric） | 任务记录 + 编码 | 次要 |
| Participation | 发言时长分布（Gini 系数）+ 自愿书面贡献次数 | 音频转写 + 系统日志 | 次要 |
| Freedom to disagree or refuse | 感知自由量表（改编 DIS '26 问卷条目）+ 拒绝尝试次数 + 拒绝被尊重率 | 问卷 + 系统日志 | **主分析（H1）** |
| Unwanted public exposure | 点名/注视事件数（日志）+ 不适自评（每事件后瞬时评分） | 系统日志 + 问卷 | **主分析（H2）** |
| Coordination costs | 权限协商耗时/轮次 + NASA-TLX 努力维度 | 日志 + 问卷 | 主分析（H3） |
| Unresolved objections | 参与者事后确认的最终记录准确度 | 会后核对问卷 | 次要 |
| Manipulation check | 条件感知（是否注意到可拒绝/权限状态） | 事后问卷 | 排除 |

## 6. Pilot 计划

- Pilot 1–2（2 月第 1 周）：系统稳定性——权限冲突是否出错、日志完整性、NAO 时序。
- Pilot 3（2 月第 2 周）：编码员训练 + κ 检验 + 量表措辞。
- 通过标准：零权限门控失败；任务能在 15±3 分钟完成；κ≥.75。

## 7. 分析计划（对应预注册）

- 主分析：单因素 ANOVA/Kruskal（组=条件，组内相关用 mixed model：随机截距=group）。
- 事件级数据（点名/注视）用负二项回归。
- 协调成本做 compromise 分析（A vs C 差值上限预注册为 20% 协调时间增量）。
- 全部比较 Holm 校正；只报告预注册比较，探索性分析单独标注。
