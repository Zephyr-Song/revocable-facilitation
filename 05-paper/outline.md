# Step 5a · UIST 论文提纲（逐节）

> 题目：*Negotiating Attention: Designing Anonymous Refusal Interfaces for Robot Facilitators*
> 页数预算：正文 10 页（ACM 双栏）。每节标注素材来源，全部指向本仓库文件——实现"论文可从仓库生成"。

## Abstract（~200 词，见 draft 演练）

素材：`03-topic/topic-statement.md` + `05-paper/…simulated-results.md`

## 1 Introduction（~1.5 页）

- 场景钩子：NAO 主持人为了平衡参与而点名安静成员——对方尴尬、其他人观望（Figure 1 三面板）。
- 缺口链：机器人主持有效（Shamekhi '19）→ 但干预权力无人约束（gap 1）；时机可预测（Hadjiantonis '24）→ 但"合适"是群体层的，个体可能不想被关注（gap 2）；所有权研究证明权力来源影响感知（DIS '26）→ **授予与拒绝机制缺失**（gap 3）。
- 三贡献列表（设计空间 / 系统 / 实证）。

## 2 Related Work（~2 页）

- **2.1 Robot facilitation in groups**：Shamekhi、Gillet HRI '26、de Rooij HAI '23、Geerts 2021 → gap：权力无个体约束。
- **2.2 Individual control over robot attention**：Pelikan CHI '16（话轮转换）、DIS '26 所有权 → gap：拒绝机制缺失。
- **2.3 Anonymity & participation in group settings**：匿名降低评价忧虑（Geerts）→ gap：未进入具身机器人主持场景。

## 3 Formative Study: The Design Space（~2.5 页，核心工件）

- 方法：4 场 co-design（3–4 人/场，含安静者与不同地位成员）。
- 产出：**匿名拒绝设计空间**——K 类机制 × 三个维度（私密性 / 立即性 / 可恢复性）定位图（Figure 3）。
- 候选机制（待 formative 确认）：私密开关（private toggle）、静默队列丢弃（silently drop）、降级回应（条件性邀请措辞，源自 Pelikan 的 conditional-response 策略）。

## 4 System: Guarded Facilitation（~1.5 页）

- Figure 4 = 架构图（感知上行 → 确定性权限门控 → NAO 执行 → 三级日志）。
- 实现要点：硬门拒绝（非 LLM 判断）、private/public/research 事件日志、revocation 清空队列。
- 素材：`src/permission_checker.py` + `src/nao_adapter.py`（附测试数）。

## 5 Evaluation（~2.5 页）

- 3 条件 × N 组设计、任务、指标（8 outcome 表）。
- 结果：H1/H2/H3 逐条，报效应量；协调成本的权衡分析。
- 素材：`04-experiment/design.md` + 模拟结果演练。

## 6 Discussion（~1 页）

- 设计启示编号列表（①拒绝必须是硬门非模型判断 ②可见的权限来源 ③条件性邀请措辞 ④成本换自由的边界）。
- Limitations：单会话、3 人组、NAO 单平台、模拟者文化背景。

## 提交件清单

| 件 | 来源 |
|---|---|
| 主文 PDF | 本提纲 |
| 30s video preview | 实验录像剪辑（3 月底） |
| 补充材料 | 量表、编码手册、协议（de Rooij '23 先例） |
| 匿名化 | 去除作者信息，引用自引用用第三人称 |
