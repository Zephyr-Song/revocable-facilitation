# Prior work on "similar designs" — component-by-component comparison

Checked 2026-12-11. Question: has any published paper built the design the group just described (revocable facilitation authority + refusal memory + two-model gate + preview/approval + jubensha task)? Answer: **no single paper has all of it, but four components individually have close precedents.** This file separates what is already occupied from what remains ours.

## 1. Component-level prior art

| Component of our design | Closest prior work | What it did | Overlap with us | Our differentiator |
|---|---|---|---|---|
| **Robot as GM of murder-mystery game** | **POIROT** (arXiv:2603.08136, 2026), N=67 between-subjects; custom 50.1 cm robot GM; 6-player "Judgment Quartet"; VAD+ASR+LLM+TTS; fixed-order prompting; **NARS attitude as moderator** of tangible vs app-based clue delivery; ~95–100 min sessions | High on *task and role*: robot host, private scripts, clue delivery, structured rounds, 30-min free deliberation | They study **clue-delivery modality × pre-existing attitude**; no authority protocol, no refusal, no veto, no constraint memory, no group-permission logic |
| **Jubensha as structured testbed** | **Deciphering Digital Detectives** (ACL Findings 2024), 1,115 Chinese Jubensha scripts + ThinkThrice LLM-agent framework; evaluates information gathering + reasoning | Medium: establishes jubensha as a legitimate, measurable task with an evidence-based ground truth | Their agents *play* the game; host is pre-scripted; **no humans in the loop, no robot, no authority** |
| **Ask before intervening / ask is preferred** | **OAI**, Houtti et al. CHI'25 (card P02) | Users prefer an agent that asks before acting, even assuming perfect inference; per-incident ask | High on *normative motivation* | Their ask is a static design-time preference, not a runtime right |
| **Consent as continuous/reversible** | **RoboConsent framework** (Rosen et al., PDF found 2026-12-11), CREASE principles: Continuous, Reversible, Enthusiastic, Adaptable, Specific, Explainable | Conceptual framework explicitly modelling ongoing, withdrawable consent in HRI | Medium-high on *vocabulary* — "reversible consent" is already a named HRI concept | Framework, not a system or experiment; we operationalise reversal as a **group protocol with state, history, and non-auto-restore** |
| **Preview plan + ask approval before execution** | **Director** shared-autonomy UI (Marion et al., MIT 2016), explicitly "preview the robot plan in advance and request the operator's approval before execution" | High on *interaction pattern*: preview → approval → execute | Their context is teleoperation/manipulation under time delay, single operator, no group |
| **Permission gate inside an agent–robot protocol** | **Agent-Client Protocol (ACP)** (found 2026-12-11), three-layer decoupled architecture; `session/request_permission` before critical actions; `session/cancel` for real-time interruption | Medium-high on *architecture*: pre-action human authorisation and immediate cancel are protocol-level primitives | Generic HRI infrastructure for mobile robot Sancho; no group negotiation, no refusal-memory, no shared display of constraints |
| **Robot adapts intervention policy from human behaviour** | **Mixed-Initiative HRT under Suboptimality** (HRI/AI-HRI 2023, BA-POMDP/Bayes-POMCP): learns human model parameters online and adjusts *when/how* to intervene; 30-subject data collection + 6-subject evaluation | Medium on *"robot learns from people"* | Learns latent preferences from task performance to maximise reward; **no explicit refusal event, no user-visible constraint, no group**, and no claim about "rejections decrease" |
| **Lightweight trigger + heavy generator (sentinel/speaker)** | **TGL proactive-agent paper** (arXiv:2605.30152, 2026): 220 MiB graph model as *sentinel* decides when to wake; LLM generates suggestion; +16.7 F1 over LLM triggers, 11–14 ms trigger latency, 7–75× smaller memory. Also FrugalGPT/RouteLLM/HybridLLM cascades | **High on architecture** — this is effectively our 0.8B sentinel + 9B speaker idea already published | They route by difficulty/cost in desktop proactivity; **not a group HRI setting**, no human veto, no refusal memory |
| **Anonymous signalling in meetings** | **Niinivaara et al.** HRI'23 (card N08): facilitator hides identity of turn-signalers | Medium-high on *anonymity mechanism* | Concept paper, no group authority protocol, no individual refusal channel with vibration decoy |

## 2. What is still genuinely ours (the claim we can defend)

No paper in the searched corpus combines:
1. **Group-held, individually revocable authority** over a robot facilitator's *public attention* (naming / gaze / summary), with challenge and non-auto-restore;
2. **Refusal → persistent constraint → changed future proposals**, where the constraint is **visible and editable by the group** (failure mode "over-generalising one refusal" explicitly designed against);
3. **Anonymous refusal channel** where the refusal itself is protected (four-phone simultaneous vibration, neutral content on non-target phones, phone as in-world role script);
4. **A converter architecture** that validates JSON, previews with countdown, executes via NAO, feeds back reason+updated constraints to the LLM, and logs every proposal/rejection/latency — in a **live multi-party group task with ground truth**.

The strongest novelty claim should be phrased as the **integration** (1+2+3 in one system with measured outcomes), not as any single component. Two things are NOT novel and must not be claimed as such: **the robot-GM murder-mystery task** (POIROT 2026) and **the small-trigger/large-generator routing** (TGL 2026; FrugalGPT line).

## 3. Concrete response to POIROT (must be in the paper)

- **Cite it and differentiate in Related Work**: "A concurrent study used a robot GM in a six-player murder-mystery game and found that delivery modality only mattered for participants with negative prior attitudes toward robots (POIROT, 2026). Our work uses the same genre for a different purpose: not how clues are delivered, but who may authorise the facilitator's interventions and what happens when a member refuses."
- **Use their measurement discipline**: NARS as a covariate (they show it moderates embodied interaction effects); EFA + Cronbach's α for custom scales; ~95–100 min session shape validates our 90-min visit.
- **Use their public artifact**: the "Judgment Quartet" script structure is a viable alternative to writing three scripts from scratch — check licensing with the authors. Our plan of three structurally identical Chinese short scripts remains a contribution if we publish them.
- **Risk**: a reviewer may say "jubensha + robot GM is POIROT". Pre-emption: put the comparison table in the paper, state the distinct dependent variables (authority/freedom vs immersion), and keep the title about authority (jubensha only in subtitle).

## 4. Claim–evidence ledger additions

| Claim | Evidence | Status |
|---|---|---|
| "First robot host of a murder-mystery game" | POIROT 2026 contradicts | **DO NOT CLAIM** |
| "First to use a small trigger model + large generator in HRI" | TGL 2026 + cascade literature contradict | **DO NOT CLAIM** |
| "First to study authority/consent in robot-facilitated group discussion" | P02/P07/N01/N03/N08 lack runtime revocation | **supported by searched corpus; add 'to our knowledge'** |
| "First to turn refusals into group-visible, editable constraints that shape future proposals" | No card reports this; Mixed-Initiative HRI learns from behaviour but not from explicit refusal with visible constraints | **supported by searched corpus — our strongest novelty claim** |
| "Jubensha provides ground truth for decision quality and information coverage" | ACL Findings 2024 Jubensha dataset + POIROT's canonical solution reveal | **supported** |

## 5. Sources inspected for this comparison (2026-12-11)
- POIROT, arXiv:2603.08136 (HTML full text accessible) — details above.
- Deciphering Digital Detectives, ACL Findings 2024, pp. 8225–8291 — 1,115 scripts.
- RoboConsent / CREASE framework PDF (drjuliarosen.github.io) — consent vocabulary; framework paper, status to verify before citing.
- Marion et al., "A User Interface Designed for Robot Operation With Shared Autonomy" (MIT CSAIL PDF, 2016) — preview+approval precedent.
- Agent-Client Protocol paper summary (themoonlight.io review, 2026) — permission/cancel as protocol primitives; secondary summary, verify original before citing.
- Mixed-Initiative HRI under Suboptimality (AI-HRI 2023 paper PDF) — adaptive intervention learning.
- TGL proactive-agent paper, arXiv:2605.30152 (alphaXiv summary, 2026) — sentinel/generator architecture; verify original PDF before citing.
- FrugalGPT / RouteLLM / Hybrid LLM cascade literature (secondary overview) — routing precedent.
- Local cards: P02 (OAI), N08 (Niinivaara), N01 (Weisswange review), N03 (Wang review).
