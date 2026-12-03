---
id: P09
citation: "Michaelis, J. E., & Di Canio, D. (2022). Embodied Geometric Reasoning with a Robot: The Impact of Robot Gestures on Student Reasoning about Geometrical Conjectures. CHI '22. DOI: 10.1145/3491102.3517556"
venue_tier: "CCF-A"
year: 2022
robot_platform: "NAO"
study_type: "lab experiment"
sample_size: "N=30 (one-on-one tutoring with a physical NAO robot)"
has_nao: true
nao_capability_used: ["mobility"]
topics: ["gaze", "decision_quality", "methodology"]
evidence_level: "empirical"
---

## Research object
辅导机器人的手势（描绘数学变换的动态手势 vs 仅强调言语节奏的节拍手势）是否改善学生对几何猜想的推理，以及这种改善是否只发生在感知层面而不发生在认知层面。

## Method
受控解离设计：机器人脚本言语在三条件间保持恒定，仅改变手势通道；动态手势描绘数学内容，节拍手势在时间/能量上匹配但不描绘内容，作为主动对照排除"任何活跃表达都有帮助"的替代解释。测量双重结果组合：认知（猜想推理正确率、理由质量评分）与感知/行为（学生自身手势产出、对机器人的注视、把机器人视为学习伙伴的评价、感知学习与互动质量）。报告标注：全文下载失败，量表名称、评分锚点、题项数与统计值均未核实，理由质量结果在引用前须核对全文。

## Experiment
N=30 学生与实体 NAO 一对一完成几何猜想评估与论证任务；学生处于其中一种手势条件，机器人以该条件的指定手势类型给出脚本化讲解，研究者观察并编码学生行为、收集推理产物、施测课后问卷。固定能力词表无独立"手臂手势"项，此处 mobility 指 NAO 的上肢动作（动态/节拍手势），非行走。样本量 modest，零认知效应也可能反映检验力不足，作者须保留此解释。

## Key findings
- 动态手势条件下学生自身产生更多手势——是行为效应而非仅自我报告；提示机器人的描绘性动作可能引发了学生自己的手势产出，但设计无法确定该因果路径。
- 动态手势条件下学生对机器人的注视更多，说明描绘性动作成功把注意引向作为讲解中心的机器人。
- 动态手势条件下学生把机器人评价为更好的学习伙伴——是内容承载的动作而非一般活跃性带来的社会评价提升。
- 尽管手势产出、注视与伙伴评价均有提升，推理正确率没有改善：这是决定性的零结果——在本次一对一几何任务、该机器人与该时间尺度下，描绘性手势换来参与但换不来可测量的推理收益（理由质量须待全文核对）。

## Design patterns we can reuse
- 把"额外表达性未必购买任务表现"作为证据基础的克制设计依据：RFA 的 NAO 行为白名单（TTS + 中性头向、无手臂手势、无 autonomous life）是有据的设计决定，而非能力借口。
- 双重结果测量：感知提升可以与认知零结果共存；RFA 须把主观量表与日志行为（拒绝事件、被注视对象、协调成本）配对，不单独信任自我报告。
- 控制变量纪律：在条件 A/B/C 中固定机器人行为完全一致，只改变协议，差异才能归因于权威协议本身。
- 行为指标（gaze、gesture）先例：记录可观察行为而非只靠问卷。

## Claims this paper can support
Claim: Relative to matched beat gestures with speech held constant, a NAO's depictive dynamic gestures increased students' own gesture production, gaze toward the robot, and ratings of it as a better study partner. | Status: supported-by-this-paper
Claim: In this one-on-one geometry task (N=30), depictive gestures did not improve reasoning accuracy — perceptual and behavioral gains did not transfer to the cognitive outcome. | Status: supported-by-this-paper
Claim: Perceptual and behavioral measures can diverge from cognitive outcomes, so a dual-outcome battery is necessary rather than reporting subjective gains alone. | Status: supported-by-this-paper

## Differentiation from RFA
本文是一对一辅导、单次会话、单一形态机器人、N=30 的零认知效应研究，不是群体互动、促进或权威研究；全文未获取，量表、评分标准和统计量均不可引用。RFA 借用它的是设计克制与方法纪律：把机器人表达性固定为控制变量、把主观与客观结果配对，而不是把它当作关于群体动态或促进的证据。诚实边界：这是校准性的警示而非"机器人手势永不改善认知"的普遍定律。

## Citation sentence
Michaelis and Di Canio conduct a controlled one-on-one NAO tutoring study (N=30) holding speech constant while varying gesture type, showing that depictive dynamic gestures raise students' own gesture production, gaze toward the robot, and partner ratings without improving reasoning accuracy.
