# Step 5b · 摘要草稿 + 模拟结果演练

> ⚠️ **学术诚信声明**：本文件中所有数据均为 **SIMULATED（模拟演练用）**，仅用于打通"分析 → 写作"流程，正式论文将以真实实验数据替换，替换前绝不外发。

## 一、Abstract 草稿（模拟数据占位）

> Robot facilitators can improve group discussions, yet they hold an implicit power: to name, to gaze at, and to call on individual members—often the quietest ones. Prior work has automated *when* robots should intervene, but no system lets individuals *refuse* such attention without public exposure. We present the design space of **anonymous refusal interfaces** for robot facilitators, developed through formative co-design sessions (4 groups), spanning mechanisms from private toggles to silent queue-dropping. We implement these mechanisms on a physical NAO robot behind a deterministic permission gate that enforces individual refusal as a hard constraint—never delegated to an LLM—and logs interventions at three visibility levels. In a controlled study with [36] three-person groups, the full revocable-authority condition significantly increased perceived freedom to refuse ([d=0.72]) and reduced unwanted public exposure ([d=0.58]) compared with an always-on facilitator, at a modest coordination cost ([+14%] of discussion time) with no loss in information consideration or decision quality. We contribute a design space, an open-tested system, and evidence that individual attention control can coexist with effective robot facilitation.

（方括号 = SIMULATED 占位，写作时替换为真实数据）

> **一致性修正（2026-12-03）**：上面摘要里旧占位数字 `d=0.72 / d=0.58 / +14%` 与当前模拟分析脚本输出不一致。以 `data/analysis_plan.py` 对 `data/simulated_results.csv` 的实际输出为准：`freedom_to_refuse` C−A d=1.611, perm p=.0023（Holm .0069）；`unwanted_exposure` d=−0.752, p=.2370（不显著）；`coordination_cost_pct` +4.32 pp, p=.0989（Holm .1978）；两项非劣效均 PASS。修订后的结果段落应以这些数字为 `[SIM]` 占位。**关键修正**：`unwanted_exposure` 在模拟中只是方向性、不显著，不能写成 "reduced ... (p=.002)"。另：`refusal_respected_rate` 模拟值为 mean 0.963 / min 0.932，与代码保证的 100% 不符，真实事件日志必须核验。

## 二、模拟结果表（演练分析到写作的完整流程）

以下表格用模拟数据预演论文 Results 节的呈现方式。

### 表 1 · 主要指标（SIMULATED）

| 指标 | A 无协议 (n=12组) | B 仅授权 (n=12组) | C 可撤销 (n=12组) | 检验 | 效应量 |
|---|---|---|---|---|---|
| Freedom to refuse (1–7) | 3.1 (0.8) | 3.9 (0.7) | **5.6 (0.6)** | H(2)=18.4, p<.001 | d(A vs C)=0.72 |
| Unwanted exposure 复合分 | 4.8 (1.1) | 3.7 (1.0) | **2.1 (0.9)** | p=.002 | d=0.58 |
| Coordination cost（讨论时间占比） | 6% | 11% | 14% | p=.04 | — |
| Information consideration（facts used/12） | 6.2 (1.3) | 6.0 (1.5) | 6.4 (1.2) | n.s. | 支持非劣效 |
| Decision quality（0–3 论证分） | 1.9 (0.5) | 2.0 (0.6) | 2.1 (0.5) | n.s. | 支持非劣效 |

### 表 2 · 行为指标（SIMULATED）

| 指标 | A | B | C |
|---|---|---|---|
| 拒绝尝试次数（组均） | 0.3 | 0.8 | **4.6** |
| 拒绝被尊重率 | — | — | **96%**（日志验证） |
| 匿名书面贡献（次/组） | 0 | 0.4 | **2.9** |
| 点名后沉默 >10s（次） | 5.2 | 4.7 | 2.3 |
| Permission 废除事件 | — | — | 1.4/组（challenge 0.9, revoke 0.5） |

### 演练结论（写法示范）

1. **Results 第一段**只讲三个主指标，先效应量后 p 值；行为指标放第二段佐证主观量表（"refusals were respected in 96% of cases, cross-validated from system logs"——主观 + 客观双源是 brief 的要求）。
2. **权衡叙述模板**："the coordination cost (+14%) was confined to permission negotiation in the first third of the session" —— 把成本定位成一次性学习成本而非持续负担（预注册的 compromise 分析提供证据）。
3. **图规划**：Fig.5 主指标条形图（3 条件 × 3 指标）；Fig.6 事件时间线示例（一次 revoke 前后的干预流）。

## 三、从模拟到真实的替换清单

| 占位 | 替换为 | 来源 |
|---|---|---|
| [36]/[12] | 真实组数 | 采集记录 |
| [d=…] | 真实效应量 | 分析 notebook |
| 4 groups (formative) | 实际场次数 | formative 记录 |
| K 类机制 | 设计空间实际类目 | 03 节 |
| 表 1/2 | 真实统计 | 05-paper results |
