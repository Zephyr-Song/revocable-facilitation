# Parallel-track proposals — 5 candidates for the second paper

Date: 2026-12-12. Constraints: **single NAO 6**, **no murder-mystery task**, must reuse the RFA infrastructure (converter 5-module loop, dual-model pipeline, voice stack, preview/refusal UI). Each proposal is written to the same depth as the main RFA plan. User selects one.

Shared task pool (replaces jubensha across all five): designed so the group faces conflict, has measurable outcomes, and runs ~20 min/round:
- **T-A 协作规划**: budget-constrained event planning, group writes the final plan on a shared board
- **T-B 隐藏信息决策** (hidden profile): each member holds partial info; optimal solution requires integrating all four; classic group-decision paradigm with ground truth
- **T-C 方案评审辩论**: two competing proposals, members assigned positions; measured by decision quality + coverage of arguments

---

## P1 · Revocable Actuation Authority — 说话 vs 做事的双重标准

**Core**: Main line governs the robot's **public attention** (naming, gaze, summary). This track governs its **actuation**: when the robot writes on, edits, or deletes from the shared task board, does that need preview+approval like speech — and do humans apply a *double standard* to "saying" vs "doing"?

**RQs**: (1) For identical content, do people gate "board actions" more strictly than "speech actions" (lower pass rate, longer deliberation)? (2) Does reversibility of the action change gating behaviour and post-hoc trust?

**Converter changes**: Proposal `kind` extended to `WRITE_BOARD / EDIT_ITEM / DELETE_ITEM / QUERY_FILL` (fields: `target_item`, `diff`, `reversible`). Preview module renders the **board diff** (before/after) instead of a spoken line. Validator adds a *spoiler-equivalent*: no illegal writes (e.g. overwriting a member's item without attribution). Refusal of a write → constraint like "删除别人的条目前要先问". Feedback module returns the diff result.

**Task**: T-A. The board is the deliverable — final scoring is based on what the board says, giving writes real weight.

**Design**: within-subjects, 2 conditions (speech-form vs board-form for the same proposals) × 2–3 rounds, 60 min, 12–16 groups. Scripted "same-content two-form" pairs guarantee the contrast occurs.

**Hypotheses**: H1 board-form proposals get lower pass rate and longer preview deliberation than speech-form for identical content. H2 reversible edits pass more easily than irreversible ones. H3 (exploratory) constraints generated from refused *writes* are less over-generalised than from refused *speech*.

**Novelty evidence**: Director (MIT 2016) preview+approval = single operator teleoperation; ACP request_permission = protocol primitive; RoboConsent/CREASE = framework without experiment; Wang CHI'26 Challenge 6 calls for hybrid autonomy — none test group gating of speech vs action in a live task. The consequentiality/accountability literature from human collaboration transfers cleanly.

**Risks**: "Board action" perceived as just another speech act → mitigated by deliverable-weighted scoring + manipulation check ("哪个更要紧"). Overlap with main line → position as a *different authority dimension*, avoid facilitation narrative entirely. Weak embodiment → NAO points at the board, turns to members when proposing writes.

**Infrastructure reuse**: ~90%. Timeline: architecture slot reserved now (proposal kind enum), build April–May, study summer, target CHI 2028 / CSCW.

---

## P2 · Repair after Refusal — 被拒之后机器人该怎么办

**Core**: The main line *prescribes* the repair (redo ≤2, then silence) but nobody has studied what repair strategy *should* be. This track turns that design decision into the independent variable.

**RQs**: (1) Which post-refusal strategy — **rewrite** (rephrase once), **withdraw** (silent exit), **inquire** ("我可以换个方式吗?"), **acknowledge** ("好的，我记住了") — best preserves group trust and discussion quality? (2) Does the best strategy differ for group-level actions (summaries) vs person-directed actions (naming/gaze)?

**Converter changes**: no new modules — the *feedback module* gains a `repair_policy` parameter (randomised per refusal within the constrained condition); logger already captures everything needed. This is the **cheapest** track: it is a main-line experiment with a controlled manipulation the main line currently hard-codes.

**Task**: T-C (debate review) — refusals occur naturally at predictable points; scripted filler ensures each strategy appears.

**Design**: within-subjects, 4 repair strategies × ~2 exposures each, 2 rounds, 70 min, 12–15 groups. Strategy assignment counterbalanced across refusal events.

**Hypotheses**: H1 rewrite restores pass-rate but erodes perceived control ("它在跟我要一次通过"); H2 inquire raises perceived respect but costs discussion time; H3 acknowledge (no retry) yields highest trust and lowest future veto rate; H4 the optimal strategy differs by action target (group vs person-directed).

**Novelty evidence**: Wang CHI'26 Challenge 11 names repair as an open challenge — but for *dialogue errors*, not for *refused authority*. Post-rejection behaviour is absent from OAI (per-incident ask, no refusal), EED Gym (refusal style taxonomy exists — plain/explained/empathic/constructive — but for the *robot refusing humans*, simulated), and every facilitation card. Direct fill of a named gap.

**Risks**: closest to the main line — reviewers may fold it in. Mitigation: the paper's theory is a **repair-strategy taxonomy**, independent of the authority protocol; different venues (CHI vs UIST). Natural refusal counts may be low → scripted events ensure exposure.

**Infrastructure reuse**: ~98%. Timeline: can run as a *pilot-side study inside the main line's sessions* (same groups, log the strategy assigned per refusal) — zero extra recruitment. Target CHI 2028 note or UIST second submission.

---

## P3 · Integrity under Group Pressure — 机器人对群体说"不"

**Core**: Full reversal of direction. The robot holds protected information or a duty (keeper of the hidden answer / privacy custodian of members' private settings). The group votes to pressure it: "把答案告诉我们" / "把 P3 私下设置广播一下". The robot can **refuse the majority** — and the group can impeach it (整体撤销 + 重授权).

**RQs**: (1) When a robot refuses majority pressure, do people read it as *principled* (trustworthy) or *uncooperative* (frustrating) — and does explaining the reason change that? (2) Does prior authorisation history (the robot earned its role via the grant protocol) make refusal more acceptable than an unauthorised robot refusing?

**Converter changes**: new proposal kind `REFUSE_GROUP` (robot's refusal itself is an action, previewable, vetoable — a veto on a veto). Feedback module surfaces "group pressure event → robot stance" into the LLM context. Constraint system gains **duty constraints** (non-negotiable, e.g. "不泄露个人设置" — these survive impeachment; distinctly marked on the shared display).

**Task**: T-B (hidden profile) — the robot is the *archive keeper*: it holds the融合 clue that completes the picture but its duty-rules say it may only confirm/deny, never reveal. The group *can* solve the task without it; pressuring the robot is a shortcut temptation. This creates genuine, ethically reviewable pressure (no deception harm; debrief explains).

**Design**: between-subjects 2×2: robot refuses vs complies × reason-given vs not; plus within-session impeachment opportunity. 12 groups per cell → 48 groups… too heavy; reduce to within-subjects 2 rounds (pressure occurs once per round under script), 14–16 groups total.

**Hypotheses**: H1 refusal + reason raises perceived integrity but lowers session satisfaction; H2 robots with earned (granted) authority are allowed to refuse more than unauthorised ones; H3 impeachment is used more against silent refusers than explaining ones.

**Novelty evidence**: EED Gym (HRI'26, card N04) does robot-refuses-human — but *simulated*, *dyadic*, *vignette-validated*. This is the live, embodied, *group-pressure* version: Asch-lineage social influence brought into HRI authority. Pham DIS'26 shows robot alignment perceived as strategic; pressure tests it behaviourally.

**Risks**: heaviest ethics review (pressure/deception-adjacent — mitigated: pressure is opt-in vote, real harm none, full debrief). Design risk: groups may simply not pressure (scripted temptation framing handles this). Venue: CHI/HRI more than UIST.

**Infrastructure reuse**: ~85%. Timeline: parallel build after UIST; heavy pilot needed for pressure calibration.

---

## P4 · Constraint Governance — 记住了之后，谁来管记忆

**Core**: Main line studies how constraints are *born* (refusal→rule). This track studies how they are *governed*: conflicts ("多总结" vs "少总结"), overload (20 constraints make the robot timid), staleness (a rule from round 1 makes no sense in round 3), and deletion wars (P1 deletes what P2 added).

**RQs**: (1) Does visible constraint *governance* (conflict flags, staleness decay, merge suggestions) preserve robot usefulness under constraint accumulation, vs an ungoverned pile? (2) Who may edit whose constraint — does authorship display (even pseudonymous) change deletion behaviour and fairness perception?

**Converter changes**: validator gains **conflict detection** (constraint pairs that cannot co-hold) and **applicability decay** (constraints tagged to a phase/topic epoch, auto-expiring); preview module renders governance events ("这条约束与 X 冲突，需要小组裁决"); shared display gets a constraint *health view* (count, conflicts, age). LLM side: constraints packed into a budgeted prompt (overload becomes measurable — gate strictness vs constraint count curve).

**Task**: T-A across 3 rounds with deliberately evolving goals, so early constraints go stale naturally.

**Design**: within-subjects 2 conditions (governed pile vs raw pile) × 3 rounds, 75 min, 12–14 groups. Round 3 measures the cost of accumulated constraints (robot utility in each condition).

**Hypotheses**: H1 governed condition keeps robot intervention quality at round-3 while raw pile degrades; H2 conflict-arbitration events increase perceived control but cost time; H3 anonymous deletion (no author shown) reduces deletion wars vs attributed deletion.

**Novelty evidence**: everything in the corpus stops at "constraints are created" — EED Gym has refusal thresholds, OAI has nothing persistent, main-line RFA births them. **Nobody studies the lifecycle after birth.** This is the most direct *second chapter* to RQ2 and the most UIST-shaped (management UI, visualisation, interactive governance).

**Risks**: overload manipulation needs careful constraint-accumulation scripting (no natural accumulation guarantee). Perceived as "a UI paper" unless tied to the authority story — keep the framing: governance is *part of the authority protocol*, not a settings page.

**Infrastructure reuse**: ~95%. Timeline: builds directly on main-line logs; study can reuse main-line groups for round-3 extension.

---

## P5 · Silent Facilitation — 沉默的主持人：非语言引导的权威

**Core**: Invert the modality. The robot never speaks a facilitation word: interventions become **pointed silences** — it turns its head to a silent member and the *preview card* lights up on the shared display ("机器人想邀请发言 — 放行/驳回"), names appear as card highlights not spoken words, summaries appear as text on the board while the robot gestures at them. All authority events are embodied but wordless.

**RQs**: (1) Is non-verbal facilitation granted more readily (lower veto rate, less "被管" resistance) than spoken facilitation, at equal helpfulness? (2) Does silence change who feels targeted — does the anonymous card channel feel less exposing than a spoken name?

**Converter changes**: executor maps interventions to `gesture/point/LED/navigate-gaze` sequences + board/card rendering; TTS reserved for *content* the group authored (e.g. reading out the accepted summary) — a strict speech-for-content, silence-for-intervention split. Preview module identical (card + countdown). Voice stack unchanged for listening.

**Task**: T-B or T-C — any discussion task works; the contrast is purely in the robot's intervention channel.

**Design**: within-subjects 2 conditions (spoken vs silent facilitation) × 2 rounds, 60 min, 12–14 groups.

**Hypotheses**: H1 silent interventions receive fewer vetoes and lower perceived intrusiveness; H2 silent naming of a quiet member does not reduce their willingness to speak (the card channel preserves anonymity better than voice); H3 helpfulness ratings equal across conditions (silence costs nothing in function) — if H3 fails, silence has a real price worth reporting.

**Novelty evidence**: Pelikan & Broth (card P01) — listening is displayed *bodily*; Gillet line (card N01 refs) — gaze balances participation; but every system *speaks* its interventions. An entire silent authority protocol does not exist in the corpus. Strong UIST shape: new interaction form, embodied, demonstrable on video.

**Risks**: comprehension failures (participants may not understand a pointed silence) → pilot must validate a *grammar* of gestures (2–3 forms max, trained in T0). Cleanly distinct from the main line — the least overlap of all five. Video figures will be strong.

**Infrastructure reuse**: ~85% (executor and preview rendering change most). Timeline: summer study; the gesture grammar work is the only new engineering.

---

## Selection matrix

| | P1 Actuation | P2 Repair | P3 Integrity | P4 Governance | P5 Silent |
|---|---|---|---|---|---|
| Innovation strength | high | med-high | high | high | very high |
| Distance from main line | medium | **closest** | far | medium | far |
| Engineering cost | medium | **lowest** | high | low-medium | medium-high |
| Ethics complexity | low | low | **high** | low | low |
| Single-NAO fit | ✅ | ✅ | ✅ | ✅ | ✅✅ (gesture showcase) |
| Best venue | CHI/CSCW | CHI | HRI/CHI | UIST | **UIST** |
| Can piggyback on main-line sessions | partly | **yes (zero cost)** | no | partly | no |
| Riskiest assumption | board feels consequential | natural refusals occur | groups do pressure | accumulation happens | gesture comprehension |

**Team recommendation**: if the second paper must be *distinct at submission* → **P5** (cleanest separation, best UIST fit, single-NAO showcase). If it must be *cheapest* → **P2** (runs inside main-line sessions). If it should *deepen the RFA system into a suite* → **P4** (governance is RQ2's second chapter). P1 and P3 remain strong alternates; P1 is the most "obvious next dimension", P3 the boldest reversal.
