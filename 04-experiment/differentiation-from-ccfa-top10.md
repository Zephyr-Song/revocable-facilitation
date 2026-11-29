# Step 4b · 差异化定位：RFA vs 10 篇 CCF-A 核心 prior work

> 依据：`Zephyr-Song/nao-robot-papers` 仓库的 Top 10 CCF-A 精选（`analysis/00-synthesis-matrix.md`）。
> 目的：把「我们和别人不一样」从直觉变成可写进 Introduction / Related Work 的逐条论证。
> 更新：2026-11-29（论文库从 199 篇收敛到 10 篇 CCF-A 后重写）。

## 0. 原则：核心对比基准只用 CCF-A

投稿 UIST 2027 时，Related Work 的**对比基准**必须是 CCF-A 会议论文（CHI / CSCW / UIST）。
此前引用的 Shamekhi ICMI'19、Hadjiantonis ROMAN'24、de Rooij HAI'23、Pham DIS'26、Tanneberg IROS'24 等**降级为背景/方法引用**，不再作为「我们的直接对话对象」。理由：UIST 评审看重与顶会同行的差距，而非与工作坊/期刊的差距。

10 篇核心基准（详见论文库）：

| 编号 | 论文 |  venue | 在 RFA 中的角色 |
|---|---|---|---|
| P1 | Pelikan & Broth, Why That Nao? | CHI'16 | 干预时机 / 话轮结构 |
| P2 | Houtti et al., Observe Ask Intervene | CHI'25 | **授权门控最近先例** |
| P3 | Agarwal et al., WhatsApp Deliberation | CSCW'24 | **匿名正当性** |
| P4 | Strohkorb Sebo et al., Robots in Groups | CSCW'20 | 领域定位 |
| P5 | Jin et al., Robot-Initiated Touch | UIST'26 | UIST 结构模板 |
| P6 | Zhou et al., ChatMuse | UIST'26 | 主动干预赛道背书 |
| P7 | Guo et al., MirrorBot | CHI'26 | **withdraw / consent / alternatives** |
| P8 | Leong et al., Dittos | CSCW'24 | **委托 / 问责 → 可撤回** |
| P9 | Michaelis & Di Canio, Embodied Reasoning | CHI'22 | NAO 行为克制依据 |
| P10 | Kim et al., Affective & Cognitive Feedback | CHI'26 | 实验方法范本 |

## 1. 逐维度差异矩阵（这是论文里要画的表）

| 设计维度 | CCF-A 已有研究 | RFA 的做法 | 支撑/对照 |
|---|---|---|---|
| **干预许可的来源** | 设计者预设（P1, P6）；或 agent 运行时「询问」(P2)；或一次性委托 (P8) | **群体共同授予**，会前私密一致授权，运行中持续有效 | 对照 P2/P8 |
| **许可可否撤回** | 未研究；P2 的偏好是静态的，P8 的委托不可撤回 | **可 challenge → pause → revoke → restore**，撤销清空队列且禁止自动恢复 | 对照 P2/P8；呼应 P7「知道何时退出」 |
| **个体否决权** | 无；P2 的 ask 面向被干预者本人，非第三方个体 | **任何成员可匿名拒绝机器人关注**（点名/注视/邀请），是确定性硬门，不交给 LLM | 对照 P2/P3 |
| **拒绝的匿名性** | P3 论证匿名让成员敢发言，但未用于拒绝 | 拒绝事件**只进 private/research 日志**，不进 public display；机器人静默低头、群体不可见 | 支撑 P3；呼应 P7 的 alternatives |
| **公开关注管理** | P1 研究话轮结构；P7 研究机器人促成人与人的目光；P6 是 MR 单向辅助 | 把 **NAO 的点名/注视本身**作为被管控的稀缺资源，纳入权限门控 | 对照 P1/P7；超越 P6 |
| **实体性** | P2/P3/P6/P8 是文本或 MR；P1/P5/P9/P10 用 NAO 但一对一/陪伴 | **真机 NAO + 三人群体讨论**，具身关注 × 群体协商 | 借鉴 P1/P5/P9/P10 的 NAO 经验 |
| **评估的证据链** | P5/P6 是设计空间 + WoZ/forming；P10 是 4×2 混合实验 | **3 条件组间 + 8 outcome + 双编码员 + 预注册** | 方法参照 P10，工件感参照 P5 |

## 2. 三条件设置的论文依据（为什么是 A/B/C 这三个）

- **条件 A（无协议）**：对标 P1/P6 的「机器人按设计者脚本自由干预」——这是领域的默认基线。
- **条件 B（仅授权）**：对标 P2 的 OAI（ask before intervene）的一次性版本——把「询问」实现为会前私密一致授权。加入 B 是为了**分离「授权」与「可撤销+匿名拒绝」两个变量的贡献**。
- **条件 C（完整可撤销 + 匿名拒绝）**：RFA 的完整干预，叠加 P3 的匿名、P7 的 withdraw/consent、P8 的可撤回委托。

> 这个 A→B→C 的阶梯设计让论文能回答：光有授权够不够（A vs B）？加上可撤销和匿名拒绝是否更好（B vs C），代价是什么（协调成本）？

## 3. 由差异导出的三条假设（与预注册一致）

- **H1（拒绝自由）**：C > B > A。依据 P3（匿名降低表达成本）+ P2（ask 被珍视）。
- **H2（非自愿曝光）**：C < A，B 与 A 接近。依据 P1（点名落在 TRP 仍造成困扰）+ P7（consent 降低不适）。
- **H3（协调成本权衡）**：C 的协调成本略高，但信息考虑与决策质量不劣于 A。依据 P8（问责/授权有成本）+ P9（行为克制的收益边界）。

## 4. 一句话贡献声明（可直接用于 Abstract）

> Prior CCF-A work has studied when and how robots intervene in groups (P1, P6), and has shown that people want agents to ask before intervening (P2) and that anonymity enables dissent (P3). Yet in all of these, intervention authority is a designer-prescribed static behavior: it cannot be collectively revoked, and individuals cannot privately refuse a robot's public attention. We design and evaluate Revocable Facilitation Authority (RFA), a protocol that lets a group grant, challenge, revoke, and restore a robot facilitator's authority, and lets any member anonymously refuse being named or gazed at—with refusals excluded from the public display.

## 5. 诚信约束

- 上表的「差异」是**设计层面的定位和论证**，尚待真实实验验证；不得写成已被证实的效果。
- 模拟数据（见 `05-paper/`）仅用于流程演练，正式投稿必须替换为真实数据。
