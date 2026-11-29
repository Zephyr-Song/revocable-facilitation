# Step 2 · UIST 论文结构解剖

> 目的：先知道"终点长什么样"，再倒推实验设计。基于 UIST '25/'26 已发表论文 + 官网 CFP。
> 样板论文：Jin et al. UIST '26（Robot-Initiated Touch）——与 RFA 最同构的近作。

## 1. UIST 的硬规格

| 项 | 要求 |
|---|---|
| 录用率 | ~24%（2024: 146/608） |
| 页数 | 主文 10 页 + 参考文献 2 页，ACM 双栏 |
| 时间线 | Abstract 3/31 → Full paper 4/7 → 补充材料 4/9（2027 届，AoE） |
| 视频 | 30 秒 video preview（惯例必备） |
| 评审 | 匿名评审；强调 *innovations in human-computer interfaces* |
| 定位 | SIGCHI + SIGGRAPH 联合：图形界面、实体交互、AR/VR、新输入输出、human-centered AI、CSCW |

## 2. 贡献类型：UIST 想要什么

UIST 评审第一问：**"the interface innovation 是什么？"** 可接受形态（按近两年论文归纳）：

1. **新交互技术/机制**（Mirror Skin 的触摸意图可视化）
2. **新系统/架构**（Priors of U 的 factor-graph 用户模型；Unobtrusive Physical AI 的 LLM 物体代理）
3. **新设计空间/设计工件**（Touch '26 的 24 种手势）
4. 新设备/传感器（InvisiSpeech 口内传感器）

**不可接受形态**：纯社会协议评估、纯 user study 无工件（→ 那是 CHI/DIS 的形态）。

## 3. 样板论文逐节解剖（Jin et al. UIST '26）

| 节 | 内容 | 页数占比 | RFA 对应 |
|---|---|---|---|
| Abstract | 问题 → 三步方法 → 关键数字 → 设计启示 | ~0.3 页 | 匿名拒绝机制 + N 组验证 |
| 1 Introduction | 场景钩子 → 缺口（触摸被忽视）→ 三贡献列表 | ~1.5 页 | 群体讨论中拒绝的困境 → 缺口：拒绝权无机制 → 三贡献 |
| 2 Related Work | 三条线各 ~0.7 页，每条以 gap 收尾 | ~2 页 | 机器人主持 / 个体控制与匿名 / 群体 HRI |
| 3 Pilot | 筛选形态与场景 | ~1 页 | formative session 的设计空间筛选 |
| 4 Elicitation Study | 产设计空间（核心工件） | ~2.5 页 | **匿名拒绝机制设计空间（RFA 核心工件）** |
| 5 WoZ Validation | 验证工件有效 | ~2 页 | 原型 + 对照实验验证 |
| 6 Discussion | 设计启示、局限 | ~1 页 | 同构 |
| Figures | Figure 1 即概念图（四面板场景） | — | RFA 权限门控概念图 |

**结构铁律**：贡献列表 = 三条，第一条必须是"工件"（机制/设计空间），研究是验证工件而不是探索现象。

## 4. 写作口诀（从样板归纳）

- Abstract 第一句给真实场景，不写"机器人越来越普及"式空话。
- 每个章节末尾一句话桥接下一章。
- 方法节先给系统总览图（Figure 2 通常是 architecture）。
- 结果报数字 + 效应量，不只 p 值。
- Discussion 以"design implications"编号列表收尾——UIST 评审期待可迁移的设计知识。

## 5. RFA 按此结构的适配结论

1. 论文第一贡献改写为：**"匿名拒绝机制的设计空间（N 个机制）"**——用 formative/co-design 产出，对应 Touch '26 的 elicitation study。
2. 对照实验（8 outcome）降为第 5 节验证，证明机制不牺牲信息质量与协调成本。
3. Figure 1 = 三面板：无权限机器人打断尴尬场景 / 匿名拒绝瞬间 / 恢复协作场景。
4. 页数预算：Introduction+RW 3 页、设计空间 2.5 页、系统 1.5 页、实验 2.5 页、讨论 1 页 —— 恰好 10 页。
