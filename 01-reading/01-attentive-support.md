# 精读 01 · To Help or Not to Help（AttentiveSupport）

> 精读日期：2026-11-28 · 深度：源码级（已读完全部核心源码）· RFA 起点范文

## 元信息

| 项 | 内容 |
|---|---|
| 会议 | IROS 2024（CCF B） |
| 作者 | Tanneberg, Ocker, Hasler, Deigmoeller, Belardinelli, Wang, Wersing, Sendhoff, Gienger |
| 机构 | Honda Research Institute Europe |
| 链接 | [arXiv:2403.12533](https://arxiv.org/abs/2403.12533) · [代码](https://github.com/HRI-EU/AttentiveSupport)（BSD-3，39★） |
| RFA 角色 | 指定复现起点 · 决策架构参考 |

## 研究问题

机器人在多人围桌场景中，如何决定**何时出手帮助、何时保持沉默**，做到" attentive（关注）但不 obtrusive（打扰）"。

## 方法（源码级拆解）

- **决策核心 = system prompt 硬规则**（`gpt_config.py`）：gpt-4o，temperature≈0。规则显式到伪代码程度：
  1. 接收者是机器人 → 必须帮；
  2. 接收者无阻碍（不忙/可见/可达）→ **必须沉默，不许说话**；
  3. 有阻碍 → 先开口解释原因，再行动；
  4. 发现对话事实错误 → 必须纠正；
  5. 行动前 ALWAYS 先调 `is_person_busy_or_idle`。
- **感知查询工具**（`tools.py`）：`get_objects` / `get_agents` / `is_person_busy_or_idle` / `check_hindering_reasons`（遮挡+可达+忙碌三合一）。
- **执行工具**：`speak` / `pour_into` / `hand_object_over_to_person` / `point_at_object_or_agent`。
- **函数描述自动生成**（`function_analyzer.py`）：从 Python docstring 生成 OpenAI tool schema。
- **仿真**：Smile（C++/Qt5/OSG/Bullet），非 NAO 平台。
- **中断机制**：Shift+S / `stop` 关键词 → `SIM.hasBeenStopped` → 放下物体回默认姿态。是**应急中断**，不是协议化撤销。

## 关键发现

- "attentive" 完全由 LLM 常识推理 + 硬约束 prompt 实现，**无训练、无分类器**。
- 7 个预设场景可复现（README 提供 `agent.plan_with_functions(...)` 脚本）。
- 多场景变体（pizza / cocktail / curiosity）证明 prompt-规则架构可迁移。

## 对 RFA 的启示 🎯

1. **"何时干预"的决策循环可直接复用**：感知查询 → 规则判断 → 执行 → 结果回填。
2. **最大缺口即我们的 novelty**：它的沉默/帮助决策是机器人单方面的，**没有任何人能授予、挑战、撤销这份权力**。RFA 的权限层恰好补在这里。
3. 它的 `stop` 是应急中断，无状态、无记录、无恢复协议——RFA 的 challenge/revocation 状态机是对它的协议化升级。
4. 复现它只为理解架构；Smile 依赖太重（Qt5/OSG/Bullet），执行层换真机 NAO + `GuardedNAO` 门控。

## 可复用资产

- prompt-硬规则架构（我们的干预决策层同构改造：阻碍检查 → 权限检查 → 干预）。
- docstring→tool schema 自动生成（加"邀请发言/打断/换话题/总结"四类工具时沿用）。
- 事件日志思路（他们的 print → 我们的 public/private/research 三级日志）。

## 局限与批判

- 无权限概念、无个体拒绝、无群体动态评估——纯技术 demo，无 user study。
- 干预理由必须先说破（"我先解释再行动"）——在社交敏感场景（如 RFA 的匿名需求）反而制造曝光，正好是 RFA 要解决的问题。
- Windows 支持是二等公民（"WindowsLocal" hack 分支），复现走 Docker。
