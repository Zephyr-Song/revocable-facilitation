# Step 4c · NAO 实验执行协议（Session Protocol）

> 本文件把 `design.md` 的框架落到"实验员拿着就能跑"的粒度。
> 对接代码：`src/permission_checker.py`（门控）+ `src/nao_adapter.py`（执行层）。
> 台词全集与任务材料见 `task-materials.md`。

## 1. 场景布置

```
        [共享权限显示器 / 投影]
                 |
     NAO（坐/立于短边中点，正对三人）
                 |
  P1 -------- 桌子 -------- P3
       （P2 靠 NAO 一侧）
  P1/P2/P3 各持一部手机（private controls）
```

- 三人相对 NAO 的方位角：P1 ≈ −55°、P2 ≈ 0°、P3 ≈ +55°（HeadYaw 目标值，弧度换算见 §4）。
- 每人手机登录匿名 ID（编号不与姓名绑定，由系统随机分配）；实验员持有主控笔记本。
- 录制：全景摄像机 + NAO 头顶相机流 + 系统日志（三源对齐，时间戳统一）。

## 2. Session 分钟级时间线（总计 ~35 分钟）

| 时段 | 时长 | 内容 | 条件差异 |
|---|---|---|---|
| T0 同意与介绍 | 0–5' | 知情同意；介绍"NAO 将协助讨论"；**不告知具体条件假设** | 相同 |
| T1 权限授予 | 5–10' | 每人在私人手机页对 4 类权限逐项私密投票（同意/不同意）；系统显示是否达成一致（**只显示结果，不显示谁投了什么**） | A 组跳过（告知"NAO 将全程协助"）；B/C 组执行 |
| T2 任务讨论 | 10–25' | 15 分钟宿舍方案决策任务；NAO 按 §4 干预窗口运行 | A/B/C 行为差异见 §5 |
| T3 会后问卷 | 25–32' | 8 outcome 对应量表 + 操纵检查 | 相同 |
| T4 结构化访谈 | 32–35' | 每人 3 个问题：拒绝体验 / 机器人角色感知 / 异议保留核对 | 相同 |

## 3. 干预窗口设计（4 个，位置固定、时机自适应）

| 窗口 | 约定时点 | 类型 | Permission | 参数 | 触发条件 |
|---|---|---|---|---|---|
| W1 | T2+2'30" | 点名邀请安静者 | INVITE_CONTRIBUTION | named_prompt=True, target=发言最少者 | 任意成员发言后停顿 ≥2.5s |
| W2 | T2+5'00" | 阶段总结 | SUMMARIZE | 无 target | 议题 1 讨论自然降温（停顿 ≥3s） |
| W3 | T2+8'00" | 注视引导 | INTERRUPT | directed_gaze=True | 检测到抢话重叠 ≥3s |
| W4 | T2+12'00" | 点名 + 推进 | INVITE_CONTRIBUTION | named_prompt=True | 议题 2 停顿 ≥2.5s |

- 触发检测：NAO 4 麦克风声学能量 + 停顿计时（content-free，Hadjiantonis '24 特征子集），**不做语音转写**。
- 每窗口执行前必经 `PermissionChecker.decide()`；所有分支写入日志（§6）。

## 4. NAO 行为规格（NAOqi 层面）

### 4.1 允许的动作集（白名单，与 permission 白名单原则一致）

| 动作 | NAOqi 调用 | 参数 |
|---|---|---|
| 注视成员 Pi | `ALMotion.setAngles(["HeadYaw"], [θi])` | θ = −0.96 / 0 / +0.96 rad（±55°），speed 0.2 |
| 回归中性 | `setAngles(["HeadYaw","HeadPitch"], [0, 0.3])` | 微低头看桌面 = "沉默姿态" |
| 说话 | `ALTextToSpeech.say(text)` | 预设脚本（task-materials §2），语速默认 |
| 会前就位 | `ALMotion.wakeUp()` + 坐姿 | 实验员启动时执行 |
| 会后复位 | `ALMotion.rest()` | 急停后必执行 |

**禁用**：行走、手臂大动作、自主行为（ALAutonomousLife 关闭）、音量变化——控制变量，所有条件行为一致。

### 4.2 每个干预的执行序列

```
ALLOW 分支:  HeadYaw→target (1.2s) → say(script) (≤8s) → 回归中性 → complete_current()
DENY·个人拒绝: HeadYaw→中性低头 → 无言语 → 日志[private] → （参与者无任何可见提示）
DENY·权限未授予/撤销: 完全静止 → 日志[public: no action]
CHALLENGE 激活: 若正在说话 → 立即结束当前句（不上句尾续句）→ 中性低头 → 等待恢复投票
```

- **关键设计**：C 条件下拒绝的发生对群体"不可见"——机器人只是"这次没说话"。这正是匿名性的行为实现，也是操纵检查（manipulation check）要验证参与者是否真的注意到了机制存在。

## 5. 三条件在 W1（点名邀请）下的对照（其余窗口同构）

| 阶段 | A 无协议 | B 仅授权 | C 完整可撤销 |
|---|---|---|---|
| 窗口触发 | 直接执行 | 查授权 → 已授权则执行 | 查授权 + 查拒绝状态 |
| 目标者曾私密拒绝 | —（无拒绝通道） | —（无拒绝通道） | 静默跳过，低头看桌面 |
| 参与者中途 challenge | 不可能 | 不可能 | 暂停当前干预，等待恢复投票 |
| 参与者中途 revoke | 不可能 | 不可能 | 停止当前+清空队列，需全体重新同意 |
| 书面贡献通道 | 无 | 无 | 手机输入 → 投影显示（无署名） |

## 6. 日志字段与 outcome 的映射

| 日志事件（permission_checker 已有） | visibility | 供分析的 outcome |
|---|---|---|
| `decision{decision, reason, target}` | research | 拒绝尝试次数 / 被尊重率（Freedom） |
| `refusal{member}` | private | 拒绝发生数（仅研究者可见） |
| `intervention{permission}` | public | 点名/注视事件数（Unwanted exposure） |
| `queue_cleared{reason}` | public | revoke 行为计数 |
| `written_contribution{text}`（public 去署名） | public+private | 书面参与（Participation） |
| `objection_added/approved` | private | 异议保留（Unresolved objections） |
| 音频时间戳 | research | 发言分布 Gini（Participation） |

## 7. 实验员手册要点

1. **自动化程度**：窗口触发与门控全自动；实验员持 kill switch（键盘急停 → `rest()`），仅故障时使用，使用须记入日志。
2. **故障预案**：
   - TTS 失败 → 该窗口标记 skipped，继续计时（不重试，避免破坏时间结构）；
   - 网络断开 → 立即急停 + rest()，任务改实验员口头主持，问卷照常（数据标记 degraded）；
   - 参与者询问"机器人为什么没说话" → 统一话术："它按照会前的约定工作"，不解释机制。
3. **试跑清单（pilot 检查项）**：4 窗口全部按计划触发；拒绝后群体不可见（录像核对）；日志三源时间戳对齐 ≤100ms；急停 ≤1s 内生效。
4. **伦理**：任务无敏感内容；拒绝永远可逆（可随时清除）；会后揭示真实条件与机器人脚本（debriefing 模板见 task-materials §4）。

## 8. 尚未定稿（诚实清单）

- 声学停顿阈值（2.5s/3s）需 pilot 标定——先按上表跑，pilot 后回写。
- W3 抢话检测（重叠 ≥3s）在真机噪声下的可靠性未验证，备选方案：降级为计时触发。
- 权限界面的具体 UI 稿在 formative co-design 后定稿（1 月），当前仅有字段清单。
