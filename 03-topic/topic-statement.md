# Step 3 · 选题定稿（Topic Statement）

> 状态：**LOCKED**（2026-11-28）· 本文件是全项目的单一事实来源（single source of truth）。
> 后续任何文档（实验设计、预注册、论文草稿）与本文件冲突时，以本文件为准。

## 1. 一句话主题

**在机器人主持的群体讨论中，设计让成员能私密拒绝机器人关注（点名/注视/邀请发言）且不暴露身份的交互机制，并检验其对拒绝自由、非自愿曝光与协调成本的影响。**

## 2. 题目（工作标题）

> **Negotiating Attention: Designing Anonymous Refusal Interfaces for Robot Facilitators**

备选副题：*A Design Space and Evaluation of Individual Attention Control in Group Human-Robot Discussion*

## 3. 研究问题

| RQ | 内容 | 对应论文节 |
|---|---|---|
| RQ1 | 哪些交互机制能让用户实现"我拒绝了但没人知道是我"？——产出**匿名拒绝设计空间** | 设计空间节（核心工件） |
| RQ2 | 匿名拒绝机制是否真的提升拒绝自由、降低非自愿曝光？ | 实验：效应验证 |
| RQ3 | 这些机制是否以牺牲信息考虑、决策质量或增加协调成本为代价？ | 实验：trade-off 分析 |

## 4. 贡献声明（UIST 口径，按顺序）

1. **匿名拒绝设计空间**：通过 formative co-design 产出的 K 类机制（私密开关 / 静默队列丢弃 / 不显式拒绝的降级回应），及各机制在可见性-控制感维度上的定位。
2. **可部署系统**：确定性权限门控（`permission_checker.py`）+ NAO 真机执行层 + 私密控制界面 + 共享权限显示器；每次干预前置检查、事件三级日志。
3. **实证评估**：N 组三人讨论的对照实验，验证机制对拒绝自由、曝光、协调成本与信息质量的影响。

## 5. 范围边界（Scope）

**在范围内**
- 机器人主持的 3 人小组讨论（真机 NAO）
- 匿名拒绝的界面机制与验证
- 集体授权作为背景约束（unanimous grant）
- 干预时机：采用 Hadjiantonis 式声学特征启发式（不自行训练完整模型）

**不在范围内**
- 话题内容的智能性（LLM 只做合格话术，不做研究声明）
- 权限协议的完整社会理论（那是 CHI/DIS 版本的事）
- 长期使用（单次会话 + 重复子组可选）
- 多机器人协作

## 6. 与 brief 六步的映射

| brief 步骤 | 本项目落点 | 交付物 |
|---|---|---|
| 1. 复现起点 | `01-reading/01-attentive-support.md` + `src/nao_adapter.py` | 复现记录 + 门控适配层 |
| 2. Co-design 协议 | `04-experiment/design.md` 的 formative 部分 + 设计空间 | 设计空间表 |
| 3. 原型与 pilot | `src/` + pilot 计划 | GuardedNAO 系统 |
| 4. 预注册 | `04-experiment/preregistration-draft.md` | OSF 草案 |
| 5. 评估 outcome | `04-experiment/measures.md` | 8 outcome 操作化 |
| 6. 分析与整合 | `05-paper/simulated-results.md`（演练） | 论文 |

## 7. 关键设计承诺（不摇摆）

- 个人拒绝是**硬门**：由确定性检查器执行，不经过 LLM 判断（`src/permission_checker.py` 已实现并有 17 项测试）。
- 拒绝永不公开：private 事件只进研究日志（已在 `permission_checker.py` 的 visibility 设计中固化）。
- 通用型干预（无 target）不因个人拒绝而阻断——拒绝只拦截点名/注视类公开关注。
- 恢复权限需全体明确同意，禁止自动恢复。
