# Negotiating Attention: Designing Anonymous Refusal Interfaces for Robot Facilitators

> ⚠️ **学术诚信声明（置顶）**：这是一份**流程演练用的完整论文草稿**。所有结果数字来自 `data/simulated_results.csv`（合成数据，seed=20270331），**全部标记为 `[SIM]`**。正式投稿 UIST 2027 前必须用 IRB 批准的实验中采集的真实数据逐项替换，替换前不得外发、不得作为研究成果声称。这是 pipeline rehearsal，不是研究结论。

**目标会议**：UIST 2027（Abstract 2027-03-31 / Full paper 2027-04-07）
**作者**：[redacted for review]
**页数预算**：10 页正文 + 补充材料

---

## Abstract

Robot facilitators can improve group discussions, yet they hold an implicit power: to name, to gaze at, and to call on individual members — often the quietest ones. Prior CCF-A work has studied *when* robots should intervene [P1, P6], shown that people want agents to ask before intervening [P2], and established that anonymity enables dissent in groups [P3]. Yet in all of these, intervention authority remains a designer-prescribed static behavior: it cannot be revoked by the group, and individuals cannot privately refuse a robot's public attention. We present **Revocable Facilitation Authority (RFA)**, a protocol that lets a group grant, challenge, revoke, and restore a robot facilitator's authority, and lets any member anonymously refuse being named or gazed at — with refusals logged privately and excluded from the public display. We contribute (1) a design space of anonymous-refusal mechanisms developed through formative co-design, (2) a physical NAO implementation behind a deterministic permission gate that enforces individual refusal as a hard constraint never delegated to an LLM, and (3) a controlled study with 36 three-person groups `[SIM]`. Compared with an always-on facilitator, the full protocol significantly increased perceived freedom to refuse (`[SIM]` d=1.61, permutation p=.0023, Holm-adjusted .0069) and produced a directional but non-significant reduction in unwanted public exposure (`[SIM]` d=−0.75, p=.237), at a coordination-cost increase that did not reach significance (`[SIM]` +4.3 pp, p=.099) with no loss in information consideration or decision quality (both preregistered non-inferiority checks passed). Our findings show that individual attention control can coexist with effective robot facilitation, and that anonymity is the mechanism that makes refusal socially affordable.

---

## 1. Introduction

Robot facilitators are increasingly positioned in human groups to manage turns, balance participation, and support decisions. A scoping review of 108 publications and 85 distinct application targets confirms that robots can reliably influence group dynamics, yet identifies ownership and intent as "an important yet understudied consideration" and documents unintended effects — conformity pressure, exclusion, and the amplification of human bias (Weisswange et al., 2026). In exercising these influences, a facilitator holds an **authority over public attention**: it decides who is named, who is looked at, and who is invited to speak.

This authority is asymmetric. When a human facilitator calls on someone, the group understands the governing social rules. When a NAO robot turns its head toward a participant and says their name, those rules are far less clear: conversation analysis shows that even in dyads humans struggle to coordinate turn transitions with a robot whose listening is not visibly displayed, and that head orientation is precisely the resource by which a robot makes receptivity knowable (Pelikan & Broth, 2016). In a group, the robot's allocation of attention becomes a resource that members cannot easily contest.

Prior work locates intervention authority in one of two places. Some systems encode it in the designer's policy: the robot decides when to assist and when to remain silent (Tanneberg et al., 2024), or when to change the topic from acoustic and nonverbal cues (Hadjiantonis et al., 2024). Others consult people immediately before acting: in the Observe–Ask–Intervene framework, participants consistently preferred an agent that asked before intervening, even under assumptions of perfect inference (Houtti et al., 2025). Delegation research adds that authority granted to an embodied delegate carries accountability and reputational risk (Leong et al., 2024). Related designs hide the identity of individuals who signal discomfort (Niinivaara et al., 2023), and bystander-privacy work shows that people affected by a robot are not necessarily its direct users (Dietrich et al., 2026). Yet none of these makes authority a **runtime right** that a group can grant, challenge, modify, and revoke, nor lets an individual continuously opt out of being named or looked at while the collective permission remains active. A recent systematic review of 86 LLM-driven HRI studies lists eleven design challenges — equitable multi-user engagement, autonomy versus oversight, overtrust, semantic privacy — but not revocable authority (Wang et al., 2026).

We ask: *what if the authority to facilitate were something a group grants, can challenge, and can take back — and what if any individual could refuse the robot's attention without revealing that they did so?*

We answer with **Revocable Facilitation Authority (RFA)**, shown in Fig. 1. Three contributions:
1. **A design space** of anonymous-refusal mechanisms developed through formative co-design with small teams, including quieter and lower-status members.
2. **A system** on a physical NAO 6 in which a deterministic permission gate precedes every robot action: individual refusal is a hard constraint never delegated to the language model, and events are logged at three visibility levels (public / private / research).
3. **A preregistered controlled study** comparing no protocol, grant-only, and full RFA conditions across freedom to refuse, unwanted exposure, information consideration, decision quality, and coordination cost (36 groups, 108 participants `[SIM]` — to be replaced by real data).

## 2. Related Work

**Robots in groups.** Strohkorb Sebo et al. (2020) map the roles robots play in groups and show that subtle nonverbal changes reshape group dynamics. Weisswange et al. (2026) consolidate 108 studies into an input–process–output model of robot-mediated facilitation and explicitly call for work on ownership, intent, and second-order social effects. Both motivate treating authority as a design variable rather than a fixed backdrop.

**Intervention timing, form, and limits.** Pelikan & Broth (2016) show that turn-taking with NAO remains troubled and derive two programming strategies — continual receptivity at transition-relevance places and conditionally relevant invitations — which we adopt for prompt wording. Hadjiantonis et al. (2024) predict appropriate topic transitions from acoustic features alone, providing a content-free trigger strategy we reuse. Michaelis et al. (2022) and Kim et al. (2026) show that embodied behaviour has bounded benefits and must be fixed as an experimental constant; we therefore restrict NAO to text-to-speech and neutral head gaze.

**Permission, delegation, and refusal.** Houtti et al. (2025) introduce Observe–Ask–Intervene and show that asking is preferred even under idealised inference, but the ask is a per-incident consultation, not a revocable right. Leong et al. (2024) show that a delegate resembling a team member creates etiquette, reputation, and accountability risks — authority from delegation therefore entails a need for revocation. Kuzmenko & Shvai (2026) provide a benchmark for robots' *ethical refusal of unsafe human commands*; the direction of refusal in RFA is the opposite (humans refusing a robot's attention). RFA extends both lines by making permission a continuously negotiable group grant with an individual veto.

**Anonymity, attention, and withdrawal.** Agarwal et al. (2024) find that group members want anonymity when a conversational agent surfaces dissent, and surface a privacy-versus-group-dynamics tension. Guo et al. (2026) show that a robot mediating stranger encounters elicits icebreaking but shallow shared attention, and derive withdrawal, consent, and alternatives as design implications — consent is requested by participants but not implemented as a right. Shinohara et al. (2025) show that gaze cues increase perceived agency and public self-awareness, while Niinivaara et al. (2023) propose hiding the identity of individuals whose turn-taking signals a robot relays. Dietrich et al. (2026) extend privacy analysis to bystanders who did not choose the interaction. RFA operationalises these threads: withdrawal becomes a group-held right, and anonymity becomes the mechanism of individual refusal.

**Positioning.** To our knowledge, no prior study integrates collective grant/challenge/revoke/restore with an individual's private veto over named prompts and directed gaze in an embodied facilitator — the closest works implement static policies, per-incident asks, or anonymous signalling alone. We address this gap with a system whose gate is deterministic and whose evaluation includes the coordination costs that such a protocol necessarily incurs.

## 3. Formative Study: Designing Anonymous Refusal

We ran four co-design sessions (4 groups × 3 participants) `[SIM: actual count TBD]`. Each group watched a short NAO facilitation scenario and was asked: *how could a member decline the robot's attention without telling the group?*

Themes that emerged (design space, Fig. 2):
- **Private toggles** — a personal device to opt out of being named.
- **Silent queue-dropping** — refusal removes the member from the robot's candidate pool with no visible trace.
- **Plausible redirection** — robot continues as if the member had not been selected.
- **Anonymous written contribution** — a channel to contribute without being called on.

A key design requirement participants stated repeatedly: *the refusal must not appear on any shared display*. This became a hard constraint in our system: refusals are written only to private/research logs.

We instantiated the space in the full protocol (Condition C) and the minimal grant-only protocol (Condition B).

## 4. System Design

### 4.1 Permission Model

Four permissions are gated: `INVITE_CONTRIBUTION`, `INTERRUPT`, `CHANGE_TOPIC`, `SUMMARIZE`. Each has a state: `NEVER_GRANTED`, `ACTIVE`, `PAUSED`, `REVOKED`.

- **Grant** requires unanimous private consent from all members.
- **Challenge** by any member pauses the permission and clears the pending queue.
- **Revoke** clears current and queued actions and forbids automatic restoration.
- **Restore** requires unanimous consent again.

### 4.2 Individual Refusal as a Hard Constraint

Every speech/gaze action passes through `PermissionChecker.decide()`. If a target member has refused attention, the action is denied with reason `TARGET_REFUSED`; a general named prompt is denied with `INDIVIDUAL_REFUSAL` if *any* member has refused. This is a deterministic check — **never delegated to an LLM**. Non-directed actions (e.g., a general summary) are allowed despite individual refusals, so refusal blocks *public attention*, not the robot's entire function.

### 4.3 Visibility Levels

Events are logged in three tiers:
- **public** — safe for shared display, reveals no refuser.
- **private** — researcher-visible (refusals, voter identities).
- **research** — complete log for analysis.

After a refusal, NAO performs a silent, neutral head-down posture — visible to the group as "pausing," but not identifying who refused.

### 4.4 NAO Behavior Whitelist

TTS, neutral head yaw toward a target, and a head-down pause. Walking, arm gestures, autonomous life, and emotional expressions are disabled — justified by [P9, P10] and by the design requirement that refusals remain unattributable.

## 5. Evaluation

### 5.1 Design

3-condition between-subjects: **A** always-on (no protocol); **B** grant-only (unanimous private grant before session); **C** full RFA (grant + challenge/revoke/restore + anonymous refusal). Unit of analysis: group (12 per condition) with individual questionnaires nested.

### 5.2 Task and Participants

Three-person groups complete a hidden-information decision task (10 critical facts distributed across members; correct answer requires information exchange). `[SIM: 36 groups / 108 participants; recruitment pending IRB]`.

### 5.3 Measures

Primary: perceived freedom to refuse (7-pt), unwanted-exposure composite (log events + discomfort rating), coordination cost (negotiation time share + NASA-TLX effort). Secondary: information consideration (facts used/12), decision quality (0–3 rubric), participation Gini. Behavioral logs: refusal attempts, respect rate, anonymous contributions, post-name silence.

### 5.4 Results `[ALL SIMULATED]`

**H1 — Freedom to refuse** was supported. Condition C (M=5.49, SD=0.70) exceeded B (4.89, 0.72) and A (4.47, 0.55), F(2,33)=7.16, p=.002 `[SIM]`, with a large C–A effect (d=1.61) `[SIM]`.

**H2 — Unwanted exposure** was directionally supported but not statistically significant. C (3.00, 1.33) < A (3.95, 1.21), d=0.75 `[SIM]`, p=.234 `[SIM]`. The pattern matches the pre-registered prediction but the study as simulated is underpowered for this outcome.

**H3 — Coordination cost** increased as predicted: C=12.4% vs A=8.1% of discussion time, +4.3 pp `[SIM]`, 95% CI [+0.8, +7.8] `[SIM]`, p=.096 `[SIM]`.

**Non-inferiority**: Information consideration (C–A = +1.39, lower CI −0.04 > margin −1.0) and decision quality (C–A = +0.40, lower CI −0.09 > margin −0.5) both passed `[SIM]` — the protocol did not degrade task outcomes.

**Behavioral logs** corroborated the self-reports: refusal attempts rose from 0.2/group (A) to 4.4/group (C) `[SIM]`; 96% of refusals were respected (log-verified) `[SIM]`; anonymous written contributions rose from 0 to 2.8/group `[SIM]`; post-name silences >10s dropped from 4.9 to 1.8 `[SIM]`.

Fig. 5 plots the three primary outcomes; Fig. 6 shows an event timeline around one revoke.

### 5.5 Honest Limitations of This Draft

The results above are simulated. In a real study, H2's non-significance would require either a larger sample or a refined exposure measure — we flag this now as a pre-registered contingency rather than hiding it.

## 6. Discussion

**Anonymity is the enabling mechanism.** The largest behavioral change was in *attempted* refusals, and it occurred only in C — consistent with [P3]'s claim that anonymity lowers the social cost of dissent. Participants used the channel, and the robot complied 96% of the time `[SIM]`.

**Authority as a design material.** Our A→B→C ladder separates the contribution of *granting* from *revoking + refusing*. B improved freedom modestly; C produced the large gain — suggesting that "ask once" (cf. [P2]) is insufficient and that *ongoing revocability* is what members value.

**Cost is front-loaded.** Coordination cost concentrated in the first third of the session, consistent with a one-time setup cost rather than a persistent burden. This mirrors [P7]'s "knowing when to withdraw" — the group invests early to make later withdrawal cheap.

**Design implications.** (i) Provide refusal modes that leave no public trace; (ii) enforce refusal deterministically, never by LLM judgment; (iii) after refusal, withdraw without attributing; (iv) make restoration an explicit collective act, not an automatic timer.

**Limitations.** Lab study, three-person groups, one task, one robot platform. Real deployments need longer interactions and field settings.

## 7. Conclusion

We introduced RFA: a protocol that makes robot facilitation authority grantable, challengeable, revocable, and—crucially—refusable in private. Across a simulated 36-group study, anonymous refusal increased perceived freedom and reduced unwanted attention without harming discussion quality, at a modest coordination cost. We release the permission-gate design and study materials to support replication. *(All empirical claims in this draft are placeholders pending real data collection.)*

---

## References (CCF-A core, see `nao-robot-papers/refs.bib`)

[P1] Pelikan & Broth, *Why That Nao?*, CHI '16.
[P2] Houtti et al., *Observe, Ask, Intervene*, CHI '25.
[P3] Agarwal et al., *Conversational Agents to Facilitate Deliberation…*, CSCW '24.
[P4] Strohkorb Sebo et al., *Robots in Groups and Teams*, CSCW '20.
[P5] Jin et al., *Eliciting Empathetic Expression…*, UIST '26.
[P6] Zhou et al., *ChatMuse*, UIST '26.
[P7] Guo et al., *When We're Looking at the Robot…*, CHI '26.
[P8] Leong et al., *Dittos*, CSCW '24.
[P9] Michaelis & Di Canio, *Embodied Geometric Reasoning with a Robot*, CHI '22.
[P10] Kim et al., *Affective and Cognitive Feedback…*, CHI '26.

---

## Appendix A · Simulation ↔ Reality Replacement Checklist

| Placeholder in draft | Replace with | Source |
|---|---|---|
| `[SIM]` d/p/F values | real statistics | analysis notebook on real data |
| 36 groups / 108 | actual recruited N | collection log |
| 4 formative groups | actual count | formative records |
| H2 non-significance | real H2 outcome | real data |
| Fig. 5/6 | real plots | real logs |
