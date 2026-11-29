# Revocable Facilitation Authority — RFA

> 目标会议：**UIST 2027**（Abstract 2027-03-31 · Full paper 2027-04-07 · 会议 10/27–29 维也纳）
> 题目（工作标题）：*Negotiating Attention: Designing Anonymous Refusal Interfaces for Robot Facilitators*
> 选题单一事实来源：[`03-topic/topic-statement.md`](03-topic/topic-statement.md)（LOCKED）

研究问题：在机器人主持的群体讨论中，如何让成员**私密地拒绝机器人关注**（点名/注视/邀请）且不暴露身份——并验证其对拒绝自由、非自愿曝光与协调成本的影响。

配套论文库：[Zephyr-Song/nao-robot-papers](https://github.com/Zephyr-Song/nao-robot-papers)

## 全流程路线图（六步 → 交付物 → 状态）

| # | 阶段 | 目录/文件 | 交付物 | 状态 |
|---|---|---|---|---|
| 0 | **精读范文** | [`01-reading/`](01-reading/) | 4 篇深度精读（AttentiveSupport 源码级、Hadjiantonis、Gillet HRI'26、DIS'26）+ 6 篇次级合集 | ✅ 2026-11-28 |
| 1 | **会议结构解剖** | [`02-venue/uist-anatomy.md`](02-venue/uist-anatomy.md) | UIST 规格 + 贡献类型 + 样板论文逐节解剖 + 页数预算 | ✅ 2026-11-28 |
| 2 | **选题定稿** | [`03-topic/topic-statement.md`](03-topic/topic-statement.md) | 题目 / 3 RQ / 三贡献 / scope / 设计承诺 | ✅ LOCKED |
| 3 | **实验设计** | [`04-experiment/design.md`](04-experiment/design.md) + [`nao-protocol.md`](04-experiment/nao-protocol.md) + [`task-materials.md`](04-experiment/task-materials.md) | 3 条件组间 / 分钟级 session 协议 / NAO 行为规格（Naoqi 层） / 三条件对照 / 任务卡 F1–F10 / 干预台词逐字稿 / 日志-outcome 映射 | ✅ 可执行版 |
| 4 | **预注册** | [`04-experiment/preregistration-draft.md`](04-experiment/preregistration-draft.md) | OSF 草案 + IRB 时间线 | 🔄 v0.1 |
| 5 | **论文产出** | [`05-paper/`](05-paper/) | UIST 逐节提纲 + 摘要草稿 + **模拟结果演练**（数据 SIMULATED） | ✅ 演练版 |
| 6 | **系统代码** | [`src/`](src/) + [`tests/`](tests/) | 权限状态机（17 测试全绿）+ 真机 NAO 门控适配层 | ✅ 可运行 |
| — | **总计划** | [`PLAN.md`](PLAN.md) | 12 周备战计划 + 时间线 + 风险 | ✅ |

## 目录结构

```
revocable-facilitation/
├── 01-reading/          # Step 1 精读范文（4 深度 + 6 次级）
├── 02-venue/            # Step 2 UIST 论文结构解剖
├── 03-topic/            # Step 3 选题定稿（single source of truth）
├── 04-experiment/       # Step 4 实验设计 + OSF 预注册草案
├── 05-paper/            # Step 5 论文提纲 + 模拟结果演练
├── src/
│   ├── permission_checker.py   # 权限状态机 + 确定性门控 + 三级事件日志
│   └── nao_adapter.py          # 真机 NAO 适配层（qi/pynaoqi 自动检测 + GuardedNAO）
├── tests/               # 17 项单元测试
├── PLAN.md              # 12 周备战计划
└── README.md
```

## 核心设计承诺

1. **个人拒绝 = 硬门**：由确定性检查器执行，不经 LLM 判断；点名/注视类干预在任何成员拒绝时被静默拦截。
2. **拒绝永不公开**：拒绝事件只进 research 日志，public 日志无署名。
3. **通用干预不阻断**：无 target 的总结类干预不因个人拒绝而停摆。
4. **撤销需全体明确同意恢复**，禁止自动恢复。

运行系统（离线 mock 模式已验证）：

```bash
python -m unittest discover -s tests   # 17 tests OK
NAO_IP=192.168.1.100 python src/nao_adapter.py   # 真机（默认 mock）
```

## 近期里程碑

- [x] 2026-11-28：全流程骨架入库（精读 → 结构 → 选题 → 实验 → 论文演练）
- [ ] 2026-12：AttentiveSupport Docker 复现 + 真机端到端 grant→challenge→restore
- [ ] 2027-01：formative co-design 4 场 → 匿名拒绝设计空间定稿
- [ ] 2027-02：IRB + OSF 锁定 + pilot 3 组
- [ ] 2027-03：主实验 + 真实数据替换模拟占位
- [ ] 2027-03-31 / 04-07：UIST abstract / full paper

## 引用与诚信

- 论文库中标注"待核对"的 DOI 在正式引用前需人工确认。
- `05-paper` 中所有模拟数据带 SIMULATED 标记，仅用于流程演练，正式投稿前全部以真实数据替换。
- brief 中"Weisswange et al. 2026 review"实为 DIS '26 实证研究（Pham et al.），引用时不得写成 review。
