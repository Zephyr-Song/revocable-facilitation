# Revocable Facilitation Authority — UIST 2027 三个月备战计划

## 0. 时间与定位

- 今天：2026-11-27
- Abstract 截止：2027-03-31（AoE，北京时间约 4/1 19:59）
- Full paper 截止：2027-04-07（AoE，北京时间约 4/8 19:59）
- 主会议：2027-10-27~29，维也纳
- 可用准备期：12 月 + 1 月 + 2 月 = 12 周，3 月写作 + 投稿

**关键定位（决定能否过 UIST 评审）**：当前项目文本是 CHI/HRI 形态（协议 + 评估 + 8 个 outcome）。UIST 要求 *interface innovation*。因此论文第一贡献必须是**可触摸的界面机制**，不是协议本身。

建议题目方向：
> **Negotiating Attention: Designing Anonymous Refusal Interfaces for Robot Facilitators**

贡献结构（按 UIST 口径）：
1. **新交互机制**：匿名拒绝（individual refusal 生效但不公开拒绝者）
2. **新系统**：确定性权限门控 + 共享权限显示 + 延迟执行队列
3. **设计探索**：formative co-design 产出的权限交互设计空间
4. **验证研究**：8 个 outcome 降为验证层，不是贡献主体

---

## 1. 12 周计划

### 第 1 阶段：技术底座（12/01–12/21，3 周）

**Week 1（12/01–12/07）**
- [x] 建立项目目录与权限状态机 `src/permission_checker.py`
- [x] 单元测试 17 项全绿
- [ ] 写 `docs/protocol-spec.md`：把四类权限、grant/challenge/revoke/restore 状态转换写成规范
- [ ] 精读 AttentiveSupport 的 `tool_agent.py` / `gpt_config.py`（已做，见 ANALYSIS）
- [ ] 决定 LLM 后端：gpt-4o（复现一致）vs DeepSeek/Qwen（成本与国内可达）

**Week 2（12/08–12/14）**
- [ ] 本地跑通 AttentiveSupport（Docker 优先，避免 Qt5/OSG 编译）
- [ ] 复现 7 个示例场景，记录 robot 沉默/干预的决策日志
- [x] 写 `src/nao_adapter.py`：真机适配层（auto 检测 qi / pynaoqi SDK，MockNAO 离线兜底）
- [ ] 确认你的 SDK 类型与 NAO IP：`NAO_IP=xxx python src/nao_adapter.py`（默认 mock 模式）
- [ ] 用真机跑通最小行为：`tts.say()` + `HeadYaw` 转头（注视的机器人表达）

**Week 3（12/15–12/21）**
- [x] 把 permission_checker 接到 NAO 适配层：`GuardedNAO` 的每次 `say()`/`gaze()` 前必调 `decide()`
- [ ] 写实验脚本：3 人围坐 + 预设对话脚本 + 机器人干预点（真机优先；拿不到真机时 mock 顶上）
- [ ] 定义事件日志 schema（与 8 个 outcome 对齐）
- [ ] **Gate 1**：一次端到端模拟跑通：grant → 干预 → challenge → 暂停 → restore

### 第 2 阶段：界面机制与设计空间（12/22–01/18，4 周）

**Week 4（12/22–12/28）**
- [ ] 实现 private participant controls（手机 Web 界面：grant/challenge/revoke/refuse）
- [ ] 实现 shared permission display（只显示 public events，验证不泄露拒绝者）
- [ ] 实现 unattributed written contribution 通道
- [x] 招募与主持材料就绪（`04-experiment/formative/01-recruitment-and-facilitation.md`：筛选问卷/4 场脚本/知情同意/记录表）

**Week 5（12/29–01/04）**
- [x] "匿名拒绝"的 3 种交互方案规格就绪（`02-refusal-mechanism-candidates.md`：PT/SD/DR，逐行对齐 `permission_checker.py`）
- [x] 低保真原型套件就绪（`04-lowfi-prototype-kit.md`：情境卡/刺激卡/手机与共享显示 mock/对比表/重画纸/反向平衡顺序）
- [x] 设计空间表骨架 + 定性编码方案就绪（`03-design-space-and-coding.md`：3 轴/机制×轴矩阵/11 个编码/决策日志/Gate 2 标准）
- [ ] IRB 申请材料初稿（复用 SafeBARS 的模板）

**Week 6（01/05–01/11）**
- [ ] Formative session 1–2（每组 3–4 人，刻意纳入安静者 / 不同地位）— 材料见 `formative/`
- [ ] 用 `03-design-space-and-coding.md` 的 codebook 记录理解障碍、地位动态
- [ ] 迭代界面（决策写入 §6 Design decision log）

**Week 7（01/12–01/18）**
- [ ] Formative session 3–4
- [ ] 从真实数据填写**设计空间表**（权限 × 表达方式 × 可见性）——UIST 论文关键工件，模板已备
- [ ] **Gate 2**：设计空间稳定，匿名拒绝机制有明确推荐方案（标准见 `03-...md` §7）

### 第 3 阶段：Pilot + 预注册（01/19–02/15，4 周）

**Week 8（01/19–01/25）**
- [ ] 冻结原型 v1
- [ ] IRB 提交
- [ ] OSF 预注册草案：RQ、条件分组、主要/次要指标、分析计划
- [ ] Power analysis（主指标：unwanted exposure 或 information consideration）

**Week 9（01/26–02/01）**
- [ ] Pilot 1–2 组（真人或 WoZ）
- [ ] 检查：权限冲突时系统是否出错、参与者是否理解界面、日志是否完整
- [ ] 修 bug

**Week 10（02/02–02/08）**
- [ ] Pilot 3 组
- [ ] 训练独立编码员（2 人），测 Cohen's κ
- [ ] 定稿量表与访谈提纲

**Week 11（02/09–02/15）**
- [ ] IRB 获批（关键路径，尽早）
- [ ] OSF 预注册正式提交
- [ ] Prolific 招募发布（或本地招募）
- [ ] **Gate 3**：IRB + 预注册 + 编码方案全部就绪

### 第 4 阶段：主实验 + 投稿（02/16–04/07，7 周）

**Week 12（02/16–02/22）** — 实际上第 12 周
- [ ] 主实验开始（建议 3 条件 between-subjects：无协议 / 仅授权 / 完整可撤销）
- [ ] 每周复盘数据质量

**2/23–03/15**
- [ ] 主实验完成
- [ ] 独立编码 + 信度检验
- [ ] 定量分析（按预注册计划）

**3/16–03/30**
- [ ] 写 full paper（UIST 口径：界面机制优先）
- [ ] 录 30 秒 video preview（UIST 惯例）
- [ ] **03/31 Abstract 提交**

**03/31–04/07**
- [ ] Full paper 定稿、补充材料
- [ ] **04/07 Full paper 提交**

---

## 2. 8 个 outcome 与 UIST 贡献的对应

| Outcome | 测量 | 在 UIST 论文里的角色 |
|---|---|---|
| Information consideration | 关键事实三分类编码 | 验证：界面是否保住信息质量 |
| Decision quality | 正确答案 + 证据论证分 | 验证 |
| Participation | 发言分布 + 自愿书面贡献 | 验证：匿名通道是否提升参与 |
| Freedom to disagree | 隐私量表 + 拒绝尝试/被尊重率 | **核心验证：匿名拒绝机制有效性** |
| Unwanted exposure | 点名/注视日志 + 不适自评 | **核心验证：界面是否真的保护了人** |
| Coordination costs | 权限谈判时间/轮次 | 验证：界面效率 |
| Unresolved objections | 参与者确认的最终记录准确度 | 验证：记录界面设计 |

主分析建议收敛到 3 个：freedom to disagree、unwanted exposure、coordination costs。

---

## 3. 风险与对策

| 风险 | 影响 | 对策 |
|---|---|---|
| IRB 审批超期 | 主实验无法在 2 月启动 | 12 月就提交；准备本地招募备选 |
| 机器人仿真太重 | 拖慢进度 | Webots 只做最小行为；LLM 决策可先在纯文本模拟跑 |
| UIST 评审认为贡献是协议不是界面 | 直接拒稿 | 题目/摘要/贡献列表全部以"匿名拒绝界面"开头 |
| 招募不足 | 统计效力不够 | Prolific 备选；条件减到 2 组 |
| 复现 AttentiveSupport 卡在依赖 | 浪费 1–2 周 | Docker 优先；最多投入 3 天，超时就跳过直接用其 prompt 架构 |

---

## 4. 已有资产（2026-11-27 完成）

- `src/permission_checker.py` — 权限状态机 + 确定性门控 + 事件日志
- `src/nao_adapter.py` — 真机适配层（qi / pynaoqi 自动检测，MockNAO 兜底，GuardedNAO 强制门控）
- `tests/test_permission_checker.py` — 17 项测试全绿
- 覆盖：一致授权、挑战暂停、撤销清空队列、禁止自动恢复、个人拒绝覆盖、日志隐私、异议确认、确定性

## 5. 部署环境（用户已澄清）

用户直接 Python 操控真机 NAO，**不使用模拟系统**。邮件中"use NAO Robot simulators"是"前期拿不到真机时的备选"，不是硬性要求。
- 代码写在你电脑上，通过 TCP/IP（端口 9559）连接 NAO 本体上的 NAOqi broker
- 模拟器只作 MockNAO 离线兜底，方便无硬件时开发
- 运行前确认：NAO IP、SDK 类型（classic `naoqi` / 新 `qi`）、端口 9559
