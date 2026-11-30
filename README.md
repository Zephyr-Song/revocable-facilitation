# Revocable Facilitation Authority — RFA

> 目标会议：**UIST 2027**（Abstract 2027-03-31 · Full paper 2027-04-07 · 会议 10/27–29 维也纳）
> 题目（工作标题）：*Negotiating Attention: Designing Anonymous Refusal Interfaces for Robot Facilitators*
> 选题单一事实来源：[`03-topic/topic-statement.md`](03-topic/topic-statement.md)（LOCKED）

研究问题：在机器人主持的群体讨论中，如何让成员**私密地拒绝机器人关注**（点名/注视/邀请）且不暴露身份——并验证其对拒绝自由、非自愿曝光与协调成本的影响。

配套论文库：[Zephyr-Song/nao-robot-papers](https://github.com/Zephyr-Song/nao-robot-papers)

## 全流程路线图（六步 → 交付物 → 状态）

| # | 阶段 | 目录/文件 | 交付物 | 状态 |
|---|---|---|---|---|
| 0 | **精读范文** | [`01-reading/`](01-reading/) + 配套仓库 `nao-robot-papers/analysis/` | 配套库现收敛为 **10 篇 CCF-A 论文逐篇精读 + 综合矩阵**；本仓库保留 4 篇方法精读 + 6 篇次级合集 | ✅ 2026-11-29 更新 |
| 1 | **会议结构解剖** | [`02-venue/uist-anatomy.md`](02-venue/uist-anatomy.md) | UIST 规格 + 贡献类型 + 样板论文逐节解剖 + 页数预算 | ✅ 2026-11-28 |
| 2 | **选题定稿** | [`03-topic/topic-statement.md`](03-topic/topic-statement.md) | 题目 / 3 RQ / 三贡献 / scope / 设计承诺 | ✅ LOCKED |
| 3 | **实验设计** | [`04-experiment/design.md`](04-experiment/design.md) + [`nao-protocol.md`](04-experiment/nao-protocol.md) + [`task-materials.md`](04-experiment/task-materials.md) + [`differentiation-from-ccfa-top10.md`](04-experiment/differentiation-from-ccfa-top10.md) | 3 条件组间 / 分钟级 session 协议 / NAO 行为规格 / 任务卡 F1–F10 / 干预台词逐字稿 / **逐维度差异化定位（锚定 10 篇 CCF-A）** | ✅ 可执行版 |
| 3b | **Formative co-design**（brief 第 2 步） | [`04-experiment/formative/`](04-experiment/formative/) | 招募与筛选（刻意纳入安静者/地位不对称）+ 4 场 75 分钟主持脚本 + 3 种匿名拒绝机制规格（对齐真实代码）+ 低保真原型套件 + **设计空间表骨架 + 定性编码方案 + Gate 2 标准** | ✅ 工具包就绪，待真实参与者填写 |
| 4 | **预注册** | [`04-experiment/preregistration-draft.md`](04-experiment/preregistration-draft.md) | OSF 草案 + IRB 时间线 | 🔄 v0.1 |
| 5 | **论文产出** | [`05-paper/paper-draft-SIMULATED.md`](05-paper/paper-draft-SIMULATED.md) + [`simulate_and_analyze.py`](05-paper/simulate_and_analyze.py) + [`data/`](05-paper/data/) | **完整 UIST 论文草稿（8 节 + 参考文献）** + 模拟数据生成/分析脚本 + 结果表 + 全部 `[SIM]` 标记 | ✅ 演练版 |
| 6 | **系统代码** | [`src/`](src/) + [`tests/`](tests/) + [`smoke_test.py`](smoke_test.py) | 完整干预链路：LLM 客户端（本地 Ling-3.0-tiny）+ 主持 prompt + 整合器 SessionController + 窗口触发器（W1–W4）+ 私密控制端/墙面显示 Web + 真机冒烟脚本；**23 测试全绿**（17 门控 + 6 Gate 1 端到端） | ✅ 可运行 |
| — | **总计划** | [`PLAN.md`](PLAN.md) | 12 周备战计划 + 时间线 + 风险 | ✅ |

## 目录结构

```
revocable-facilitation/
├── 01-reading/          # Step 1 精读范文（4 深度 + 6 次级）
├── 02-venue/            # Step 2 UIST 论文结构解剖
├── 03-topic/            # Step 3 选题定稿（single source of truth）
├── 04-experiment/       # 实验设计 + OSF 预注册 + 差异化定位
│   └── formative/       # Step 2 co-design 工具包（01 招募主持 / 02 机制规格 / 03 设计空间与编码 / 04 低保真原型）
├── 05-paper/            # 完整论文草稿 + 模拟数据与分析
│   ├── paper-draft-SIMULATED.md   # 8 节完整草稿（全部结果 [SIM]）
│   ├── simulate_and_analyze.py    # numpy-only 数据生成 + permutation test
│   └── data/                      # simulated_results.csv + analysis_output.md
├── src/
│   ├── permission_checker.py    # 权限状态机 + 确定性门控 + 三级事件日志
│   ├── nao_adapter.py           # 真机 NAO 适配层（qi/pynaoqi 自动检测 + GuardedNAO + MockNAO）
│   ├── llm_client.py            # 零依赖 urllib LLM 客户端（本地 llama.cpp / OpenAI 兼容）
│   ├── facilitator_prompt.py    # 主持台词 system prompt（≤2 句 / 条件性邀请 / 强制 JSON）
│   ├── facilitator_agent.py     # SessionController 整合器：触发器→LLM 起草→门控→执行
│   ├── intervention_trigger.py  # ScriptedTrigger（W1–W4 窗口）+ AcousticTrigger（可选声学停顿）
│   ├── server.py                # stdlib HTTP 服务（8765 端口）：/api/* + 控制端/显示页
│   └── web/
│       ├── control.html         # 参与者手机控制端（授权/拒绝/质疑/撤销/书面贡献）
│       └── display.html         # 墙面共享显示（大字 public 事件，永不显示拒绝者）
├── tests/               # 23 项测试（17 门控单测 + 6 Gate 1 端到端）
├── smoke_test.py        # 真机冒烟：连接→wake→say→gaze→拒绝负测试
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
python -m unittest discover -s tests     # 23 tests OK（含 Gate 1 端到端）

# 全栈联调：控制端 http://localhost:8765 （手机）· 显示页 /display （墙面）
python src/server.py                     # 先在控制页/显示页完成全员授权
#   然后在 /display 页点「开始 T2 计时」→ W1 +150s / W2 +300s / W3 +480s / W4 +720s

NAO_IP=192.168.1.100 python smoke_test.py --sdk qi   # 真机冒烟（5 步）
```

## 近期里程碑

- [x] 2026-11-28：全流程骨架入库（精读 → 结构 → 选题 → 实验 → 论文演练）
- [x] 2026-11-30：Step 2 formative co-design 工具包就绪（4 份材料：招募主持 / 机制规格 / 设计空间与编码 / 低保真原型）——**结果字段留空，待真实参与者**
- [x] 2026-11-30：AttentiveSupport 复现成功（逻辑层）—— 用本地 Ling-3.0-tiny（7.9B MoE）驱动原仓库决策 prompt + 确定性门控，6 个论文情境场景 **5/6 一致**（稳定两次）；框架 oracle 验证 6/6。唯一失败场景恰是"该沉默时干预"的 attentive 判据。非严格论文级复现（缺 gpt-4o + 真 Smile）（详见 [`01-reading/06-attentive-support-reproduction-attempt.md`](01-reading/06-attentive-support-reproduction-attempt.md)）
- [x] 2026-11-30：**开发+测试阶段完成**——干预链路四件套（llm_client / facilitator_prompt / facilitator_agent / intervention_trigger）+ server + 双网页 + 冒烟脚本；Gate 1 六项端到端全绿（happy path / 拒绝拦点名 / 拒绝拦注视但放行总结 / 质疑暂停 / 恢复需全员 / public 无署名泄露）；HTTP 层联调通过（授权→拒绝→质疑→恢复→T2 计时，public 流零成员泄露）；修复 server 双包 GuardedNAO 集成 bug
- [ ] 2026-12：拿到可用 LLM key 后完成 AttentiveSupport 端到端复现 + 真机 grant→challenge→restore
- [ ] 2027-01：formative co-design 4 场 → 匿名拒绝设计空间定稿
- [ ] 2027-02：IRB + OSF 锁定 + pilot 3 组
- [ ] 2027-03：主实验 + 真实数据替换模拟占位
- [ ] 2027-03-31 / 04-07：UIST abstract / full paper

## 引用与诚信

- 论文库中标注"待核对"的 DOI 在正式引用前需人工确认。
- `05-paper` 中所有模拟数据带 `[SIM]` 标记，仅用于流程演练，正式投稿前全部以真实数据替换。
- 模拟结果如实呈现 H1 显著、H2 仅方向性（p=.234）、H3 显著、两项非劣效通过——不刻意制造"全部显著"，以保留演练的真实性。
- brief 中"Weisswange et al. 2026 review"实为 DIS '26 实证研究（Pham et al.），引用时不得写成 review。
