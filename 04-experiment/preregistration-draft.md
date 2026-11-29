# Step 4b · OSF 预注册草案（v0.1）

> 提交目标：OSF（匿名评审前锁定）· IRB：西浦伦理审查，2026-12 月提交
> 状态：DRAFT —— pilot 后按实际任务微调，主假设与主指标不再改动。

## 1. 研究问题与假设

RQ：在机器人主持的三人讨论中，匿名拒绝机制（条件 C）相比无协议（A）与仅授权（B），如何影响拒绝自由、非自愿曝光与协调成本？

- **H1**：C 的 perceived freedom to refuse 高于 A 与 B。
- **H2**：C 的 unwanted exposure 低于 A。
- **H3**：C 的协调成本高于 A，但 information consideration 与 decision quality 不低于 A（非劣效，预注册非劣效界值）。

## 2. 设计

Between-subjects，3 条件（A/B/C），分析单位：组（group-level 主分析）+ 个体（问卷）。详见 `design.md`。

## 3. 样本

- 目标：36 组（108 人），G*Power f=0.4 / α=.05 / power=.80。
- 排除标准：HRI 研究经历 >1 项；同组相识且互相报告密切关系；未完成会话。
- 数据采集终止规则：达到 36 组或 2 个月窗口先到者。

## 4. 主要与次要指标

- **主要指标**（3 个，Holm 校正）：
  1. Perceived freedom to refuse（量表，个体层，聚合到组均值）
  2. Unwanted exposure 复合分（日志事件数标准化 + 不适自评均值）
  3. Coordination cost（权限协商时间占比 + NASA-TLX 努力分）
- **次要指标**：信息考虑三分类计数、决策正确性、论证分、参与 Gini、书面贡献次数、异议保留准确度。

## 5. 排除与缺失

- 音频不可用 >20% 的组剔除主分析（预先记录原因）。
- 编码信度 κ<.75 时第三人仲裁，仲裁结果锁定。

## 6. 探索性分析（非确证性）

- 拒绝行为的时间分布；challenge/revocation 的触发情境；书面贡献 vs 口头参与的替代关系。
- 定性：访谈主题分析（每人会后 5 分钟结构化访谈）。

## 7. 交付物时间线

| 节点 | 日期 | 交付 |
|---|---|---|
| IRB 提交 | 2026-12 第 3 周 | 伦理申请包 |
| 预注册锁定 | 2027-02 第 3 周 | OSF 链接 |
| 数据采集完成 | 2027-03-15 | 原始数据 |
| 分析完成 | 2027-03-25 | 结果 notebook |
| Abstract 提交 | 2027-03-31 | UIST abstract |
| Full paper | 2027-04-07 | UIST 全文 |

## 8. 与 brief 的对应

- brief 步骤 4（Preregister a controlled study）= 本文件。
- brief 步骤 5 的 8 个 outcome → `design.md` 第 5 节操作化表。
- brief 要求"Combine interaction logs, independently coded discussions, task scores, private questionnaires, and interviews" → 分析计划的数据源五件套全部覆盖。
