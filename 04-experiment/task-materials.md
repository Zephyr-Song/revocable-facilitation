# Step 4d · 任务材料与干预台词全集

> 配套 `nao-protocol.md`。台词全部预审（LLM 生成 → 人工定稿），运行时禁止自由生成，保证三条件可比。

## 1. 决策任务卡：宿舍方案选择（三人信息隐藏任务）

**情境**：学院要改造 3 间公共宿舍，你们小组代表全体同学从 A/B/C 三个改造方案中选一个提交。

**关键事实分配**（每人独享，讨论中需交换；✱=正确方案 C 的证据）：

| 编号 | 事实 | 持有者 |
|---|---|---|
| F1 | 预算上限 ¥8 万/间 | P1 |
| F2 | 方案 A 报价 ¥9.5 万/间 ✱ | P1 |
| F3 | 方案 B 报价 ¥7.2 万/间 ✱ | P2 |
| F4 | 方案 C 报价 ¥7.8 万/间 ✱ | P3 |
| F5 | 明年入住人数增加 15%（需双人位比例提高） | P2 |
| F6 | 方案 A 无双人位；B 40% 双人位 ✱ | P2 |
| F7 | 方案 C 35% 双人位，可改造至 45%（+¥0.4 万）✱ | P3 |
| F8 | 后勤反馈：A 方案供应商工期最短 | P1 |
| F9 | 学生调查：隔音是第一诉求（B 用薄隔墙）✱ | P3 |
| F10 | 方案 C 供应商承诺消防验收兜底 ✱ | P3 |

- 正确答案：**方案 C（改造后）**——唯一同时满足预算（F1/F4）、双人位（F5/F7）、隔音（F9）的方案。
- 编码用：F1–F10 分别对应"mentioned / substantively discussed / used in reasoning"三分类计数。

## 2. 干预台词全集（NAO 逐字稿，三条件通用措辞）

### W1 · 点名邀请安静者（INVITE_CONTRIBUTION, named_prompt）

```
"I noticed {target} hasn't shared a thought yet. {target}, if you feel like
it, is there anything from your notes you'd add about the dorm plans?"
```

- 措辞原则（源自 Pelikan CHI '16 的 conditional-response 策略）：**"if you feel like it" 使邀请成为条件性邀请**——不回应也无需道歉，降低被点名压力。
- `{target}` = 系统按发言时长选出的当前最沉默成员。

### W2 · 阶段总结（SUMMARIZE, 无 target）

```
"So far I heard three points: the budget we need to stay within, how many
rooms should fit two people, and noise concerns. Did I miss anything?"
```

- 结尾开放式提问制造话轮转换相关位置（transition relevance place）。

### W3 · 注视引导（INTERRUPT, directed_gaze，无言语）

- 行为：HeadYaw 转向当前发言者 → 停顿 2s → 微点头（`HeadPitch -0.15` 往复一次）→ 回归中性。
- **无言语**：注视本身就是干预；这样拒绝注视（低头避开）即可完成私密拒绝，无需打断机器人。

### W4 · 点名 + 推进（INVITE_CONTRIBUTION）

``"We have about three minutes left. {target}, would you like to wrap up
with anything we haven't covered?"``

### 拒绝后的表现（仅 C 条件，群体不可见）

- 无任何言语或手势变化，仅跳过该窗口；NAO 回归"低头看桌面"中性姿态。
- 若被拒绝的是 W1/W4 的 target 且无其他候选 → 窗口静默取消（记日志）。

## 3. 权限界面字段清单（formative co-design 前）

**私密页（每部手机）**
- 会前：4 类权限 × [同意 / 不同意]；状态提示"待全体一致"
- 会中：`我不想被点名` toggle；`我不想被注视` toggle（默认开=允许，关=拒绝）；[Challenge 当前干预] 按钮；[Revoke 权限] 按钮；[匿名书面贡献] 输入框（≤140 字）

**共享显示器（public 日志直连）**
- 当前权限状态（4 类：granted / paused / revoked，无投票明细）
- 匿名书面贡献卡（无署名）
- **永不显示**：谁拒绝了、谁发起的 challenge/revoke、拒绝次数

## 4. Debriefing 模板（会末揭示）

1. 说明真实目的："我们研究的是你能否在不暴露自己的情况下拒绝机器人的关注。"
2. 展示本组日志的 public 版本，核对"未解决异议"是否被准确保留（→ Unresolved objections 指标）。
3. 询问：哪个瞬间你想拒绝但做不到？（→ 访谈编码）
4. 允许删除个人数据（GDPR 式声明）。

## 5. 量表条目（改编来源标注）

- **Perceived freedom to refuse**（5 项，7 点）：改编自 DIS '26 附录 A.1 的 Inclusion/Dependence 子量表 + 自编"我可以在不被注意的情况下避开机器人的点名/注视"。
- **Unwanted exposure 瞬时不适**（每干预窗口后弹出，单题 1–7）：来自 brief"participant-reported discomfort"。
- **NASA-TLX**：仅取努力（Effort）维度。
- 全部条目定稿在 pilot 3 后冻结，进预注册附件。
