---
id: P01
citation: "Pelikan, H. R. M., & Broth, M. (2016). Why That Nao?: How Humans Adapt to a Conventional Humanoid Robot in Taking Turns-at-Talk. CHI '16, pp. 4921–4932. DOI: 10.1145/2858036.2858478"
venue_tier: "CCF-A"
year: 2016
robot_platform: "NAO"
study_type: "qualitative"
sample_size: "not applicable (qualitative EMCA; participant and session counts unverified in the reading report — to be checked against full text)"
has_nao: true
nao_capability_used: ["TTS", "HeadYaw/gaze", "microphones"]
topics: ["gaze", "timing", "methodology"]
evidence_level: "empirical"
---

## Research object
人与一台感知能力受限的商用 NAO 在猜词游戏中如何共同组织话轮转换——关注机器人何时、以何种方式取得话轮，而非其识别准确率。

## Method
民族方法学会话分析（EMCA）视频 collection，采用 unmotivated looking 与 next-turn proof procedure，以 collectional recurrence（跨参与者复发）为严谨性标准；转录把 gaze、头向、姿势与物体操作同言语一并处理。报告明确标注 participant count、确切游戏规则、以及自主/脚本/wizarded 控制方式 unverified，引用数字或逐字转录前须核对全文。

## Experiment
参与者与 NAO 面对面玩类猜词游戏（charades-like guessing game），借助密集的猜测—确认序列反复制造话轮转换相关位置（TRP）；分析单位是显示出的行为（displayed conduct），而非任务成功率。样本量、规则与控制模式在报告中标注为待全文核对；无频率统计、无效应量，结论针对组织性与可能性而非幅度。

## Key findings
- 参与者把机器人当作较差的听者：缩短话轮、用词更明确、调整韵律；之所以称得上"适应"而非随机变化，是因为重设计出现在可见的 breakdown 之后。
- 尽管有适应，overlap 与话轮末尾沉默始终复发——问题因而是结构性的，不能归因于用户技巧或识别器精度。
- 聆听是通过身体显示的：gaze 与头向是标示可接收状态、投射下一步转换的主要资源，仅凭语音文本评估会话能力会遗漏机制。
- trouble 集中在 TRP，由此导出两条策略：在每个合法可启动下一话轮的位置保持系统性可接收；机器人自身话语具备条件性 response relevance。
- 条件性邀请（"if you would like to…"）使被邀请者无需公开拒绝即可放弃话轮；但这两条策略是数据驱动的假设，未经固定系统的实验验证。（报告第 6、9 节）

## Design patterns we can reuse
- 把干预窗口锚定在 TRP（完成性话轮后的静默阈值），因为这是话轮转换本已被共同组织的位置，不是任意工程选择。
- 点名邀请采用条件式措辞，给被邀请者合法的、无需公开拒绝的退出选项。
- 拒绝后保持沉默且无差别，避免口头确认制造一个需要协调的新话轮。
- 以显示性行为定义事件可见性，据此设计 public / private / research log 的分离。

## Claims this paper can support
Claim: Humans redesign their turns for a perceptually limited NAO (shorter, more explicit, prosodically clearer), yet overlaps and end-of-turn silences persist despite this adaptation. | Status: supported-by-this-paper
Claim: In human–NAO talk, listening/receptivity is displayed bodily through gaze and head orientation, so speech-only transcripts miss the coordination mechanism. | Status: supported-by-this-paper
Claim: Two strategies are derived from troubles located at TRPs — continuous receptivity at transition-relevance places and conditionally response-relevant robot turns — but they are empirically motivated, not experimentally validated. | Status: supported-by-this-paper

## Differentiation from RFA
本文是 dyadic（两人）框架，分析话轮转换何时失败，但不研究谁拥有在 TRP 触发机器人话轮的权利（报告明言 "no account of authority"），也不提供失败频率或群体中注意力的重新分配；两条修复策略未做干预实验。RFA 把"在 TRP 介入"当作给定条件，转而问机器人依据何种群体共同协商的权威可以行动；从二人扩展到群体后，每次介入都在重新分配稀缺的公开注意力。本文提供的是机制与时机，不含治理层。

## Citation sentence
Pelikan and Broth analyze human–NAO turn-taking with ethnomethodological conversation analysis, showing that participants adapt their turns to a perceptually limited robot yet overlap and end-of-turn silence persist, and deriving TRP-centred strategies — continuous receptivity at transition-relevance places and conditionally response-relevant prompts — from the located locus of trouble.
