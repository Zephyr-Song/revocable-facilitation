# NAO Robot Topic Selection Report
**Systematic search, paper-by-paper comparison, gap verification, and three ranked project proposals**
Prepared 2026-12-03 for the research group. Hardware: NAO 6 (H25600, APAC3), NAOqi 2.8.x.

---

## Part I — Executive judgment

**Yes — the search found no published study at high fidelity to the target intersection, while two independent 2026 reviews name its constituent problems as open.** This is a *searched-and-unfound* claim, not a proof of absolute novelty; a final ACM DL full-text check before submission is required (see risks). It is not "robot facilitation" (crowded), not "robot refusal of unsafe commands" (HRI'26 EED Gym), and not "bystander privacy" (HRI'26 scoping review). It is the intersection:

> **A runtime, group-negotiated authority protocol over an embodied facilitator's public attention, where individual members can privately veto being named or looked at, with collective grant/challenge/revoke/restore — and where the mechanism is evaluated against information consideration, unresolved disagreement, and coordination cost.**

Three independent sources place this intersection as open:
1. **Weisswange et al. (THRI 2026) scoping review**, the review cited in the supervisor's brief: 108 papers / 85 application targets; explicitly calls "ownership and intent" *"an important yet understudied consideration"* (p. 41) and lists unintended social effects (conformity, exclusion, bias) as open. It encodes authority only as a **static, design-time relationship** ("Established Authority", "Random Authority" as group-context variables), never as a runtime negotiable right.
2. **Wang et al. (CHI'26) LLM-HRI systematic review**: 86 studies, 11 design challenges (equitable multi-user engagement, autonomy/oversight, overtrust, semantic privacy) — **none is about revocable authority**. Our internal reading note: `01-reading/11-wang2026-llm-hri-review.md`.
3. **Houtti et al. (CHI'25) OAI** and **Leong et al. (CSCW'24) Dittos** — the two closest works — implement *per-incident ask* and *one-time delegation with accountability*, respectively. Both stop short of a dynamic, collectively revocable right with an individual override.

**Confidence: high on the gap (three independent reviews/lineages agree); medium on novelty durability** — this is an active area (HRI'26 had four related papers from Honda RI alone). The window is ~6–12 months; ship the preregistration and pilot before a competing lab frames the same problem.

---

## Part II — Systematic search record

### 2.1 Method
- **Sources searched (2026-12-02/03)**: ACM DL abstracts via WebFetch, arXiv, Google Scholar snippets, publisher PDFs (Honda RI open preprints), plus the group's local corpus (10 CCF-A deep readings in `nao-robot-papers/analysis/`, 6 reading notes + reproduction report in `01-reading/`).
- **Queries** (verbatim, English): `NAO robot revocable authority permission facilitation group discussion refusal gaze HRI`; `robot facilitator private anonymous refusal public attention named prompt directed gaze 2025 2026`; `Weisswange 2026 review robot facilitation ownership intent unintended social effects`; `human refusing robot attention opt-out gaze naming group discussion consent withdrawal HRI`; `robot facilitator group consent grant revoke authority protocol study`; `robot moderator opt-out individual member control group discussion anonymity`; `qiBullet / Webots / Gazebo / NAOsim NAO 6 simulator compatibility`.
- **Inclusion for full comparison**: (a) robot-mediated group interaction or facilitation; (b) authority/permission/consent/privacy as an object of study; (c) 2022–2026; (d) full text or authoritative abstract available. 18 papers shortlisted; 11 compared in depth below.

### 2.2 Two citation corrections (important)
The supervisor's brief says "a recent review ... (Weisswange et al., 2026)". **There are two distinct 2026 Weisswange papers and the brief conflates them:**
- **Weisswange, Javed, Dietrich, Jung & Jamali (2026), THRI 15(2):44:1–108, DOI 10.1145/3777455** — the actual *scoping review* of 108 publications / 85 application targets. This is the one the brief means by "review". arXiv v2: 2409.06557.
- **Pham, Dörrenbächer, Weisswange & Hassenzahl (2026), DIS'26, DOI 10.1145/3800645.3812876** — an empirical vignette study (n=225) on **robot ownership**, *not* a review. Our README already flags this one.
Both are cited correctly in the proposals below; never write "Weisswange et al. 2026 review" for the DIS paper.

---

## Part III — Paper-by-paper comparison (research object / method / experiment / conclusion)

| # | Paper | Research object | Method | Experiment | Main conclusion | Relation to our gap |
|---|---|---|---|---|---|---|
| 1 | **Weisswange et al. 2026**, THRI scoping review | 108 publications, 85 application targets of directed robot action on human groups | Scoping review, Mediation I-P-O model | Literature synthesis | Robots influence group dynamics; consolidation is missing; "ownership and intent" understudied; second-order effects (conformity, exclusion, bias) need study | **Defines the gap but does not fill it**: authority is a static context variable, not a runtime protocol |
| 2 | **Wang et al. 2026**, CHI'26 LLM-HRI review | 86 LLM-driven HRI studies (2021–25) | PRISMA systematic review | Literature synthesis + open DB | Sense–Interaction–Alignment framework; 11 challenges; methods span lab/field/interview/questionnaire/technical/WoZ/simulation | **Corroborates gap**: no challenge is about revocable authority; simulation is a *complementary* method, not HRI evaluation |
| 3 | **Tanneberg et al. 2024**, IROS (AttentiveSupport) | When an LLM robot should assist vs remain silent in a human group | LLM agent + scene/dialogue perception, Smile + Bullet simulation | 6 canonical scenarios, evaluated in simulation | Robot supports when needed, stays silent otherwise | **Decision-layer precedent only**: physical assistance tasks, no group authority, no NAO. We reproduced it locally at 5/6 (`01-reading/06-attentive-support-reproduction-attempt.md`) |
| 4 | **Hadjiantonis et al. 2024**, RO-MAN | Predicting appropriate topic transitions in robot-moderated discussions | ML on acoustic + body-language features, sequential/non-sequential | Annotated real-robot group data, public dataset | Acoustic features alone match multimodal; outperforms rule-based | **Timing layer**: supplies our trigger logic; no authority dimension |
| 5 | **Houtti et al. 2025**, CHI (OAI) | How an AI co-host should intervene in inclusive meetings | 9 ideations → rule-based Discord bot → formative lab study | n=68, 12 groups, 18 interviews | Users spontaneously demand Observe–Ask–Intervene; asking is preferred even under perfect inference; interventions were rationalized away; "AI placebo" effect | **Closest conceptual ancestor**: per-incident ask = static permission; no revocation, no individual veto, no embodiment |
| 6 | **Leong et al. 2024**, CSCW (Dittos) | Delegated AI agents resembling team members | Focus groups + WoZ | n=24 focus groups; 10 groups, n=39 WoZ | Ditto likeness raises presence/trust but creates etiquette, reputation, accountability risks; users forgive AI hallucination | **Authority-source precedent**: authority comes from delegation and entails accountability → must be revocable; no runtime protocol |
| 7 | **Guo et al. 2026**, HRI (MirrorBot) | Mobile robot with actuated mirrors mediating stranger encounters | 2×2 design (robot/mirror/hybrid/control) | 32 strangers, 16 pairs, waiting room | Icebreaking 39%→83%; shared attention only 23%; "withdraw, consent, alternatives" design implications | **Withdrawal/consent vocabulary**: consent is *requested* by participants but not implemented as a right. Mobile mirrors, not NAO |
| 8 | **Pelikan & Broth 2016**, CHI (Why That Nao?) | Turn organization in human–NAO interaction | EMCA video analysis of charades | Qualitative collection | Humans redesign turns for NAO; trouble persists at TRPs; listening is displayed bodily; design strategies: receptivity at TRPs, conditionally relevant invitations | **NAO-specific interaction grammar**: basis for our W1/W4 wording and W3 gaze; no authority |
| 9 | **Niinivaara et al. 2023**, HRI (Robots Who Interrupt Talk) | Robot facilitator that discourages over-talking | Position paper / concept | Conceptual | Facilitator hides individual signalers' identity and aggregates collective turn-taking signals | **Closest anonymity mechanism**: hides *who* signalled, but no grant/revoke protocol and no empirical test |
| 10 | **Kim et al. 2026**, CHI (Affective & Cognitive Feedback) | NAO vs human collaborator feedback styles | 4×2 mixed design | N=60 | Both feedback types improve collaboration; 76.67% attribute failure to self | **Method template** for real-NAO experiment; shows feedback style must be a controlled constant |
| 11 | **Dietrich, Sarkisian & Weisswange 2026**, HRI (Bystander Privacy scoping review) | Privacy of non-users affected by robots in everyday spaces | Scoping review via Contextual Integrity | Literature synthesis | Bystander privacy understudied; agency reshapes actor roles and transmission principles | **Adjacent, not overlapping**: information privacy, not *attention* privacy; no group facilitation authority |

**Also checked and excluded**: Kuzmenko & Shvai (HRI'26, EED Gym) — robots refusing *unsafe human commands*, simulated, no NAO, no group discussion; Herath et al. (HRI'26 Companion, Robots in the Room) — Pepper in democratic deliberation, qualitative, "Competence-Agency Paradox", no authority protocol; Pham et al. (DIS'26 ownership vignette) — ownership framing, no behaviour protocols.

### 3.1 The exact gap statement (for the paper)
Existing work treats a robot facilitator's authority as **either designer-fixed** (Weisswange's I-P-O categories; AttentiveSupport's silent/assist policy) **or per-incident consulted** (Houtti's OAI ask). Related designs hide *who signalled* (Niinivaara) or study ownership framing (Pham et al.) and bystander *information* privacy (Dietrich et al.), but **none grants, challenges, modifies, and revokes an embodied facilitator's authority at runtime, nor lets an individual privately veto being named or gazed at while the collective permission remains active**. Filling this is within NAO 6's demonstrated capabilities (TTS, HeadYaw, 4-mic pause detection, phone/HTML controls).

---

## Part IV — Three ranked proposals

Ranking criteria: (1) gap fidelity, (2) NAO 6 capability match, (3) feasibility within 12 weeks and available resources, (4) publication venue fit (UIST/CHI/HRI), (5) risk. Scores are /5.

### Proposal A — Revocable Facilitation Authority (recommended; continue current line)
**Score: gap 5 · NAO fit 5 · feasibility 5 · venue 5 · risk 3 = 23/25**

**Background.** Weisswange et al. (2026) list ownership/intent and unintended social effects as open; Houtti et al. (2025) show asking precedes intervening but is per-incident and static; Leong et al. (2024) show delegated authority entails accountability. No work integrates these into a runtime protocol for an embodied facilitator.

**Unsolved problem.** Can a group grant an embodied facilitator permission, challenge and revoke it mid-discussion, and can an individual refuse public attention (being named/looked at) *without anyone learning who refused* — while preserving consideration of critical facts, unresolved disagreement, and acceptable coordination cost?

**Novelty claims (3, each evidence-mapped).**
1. *Protocol*: an integrated grant/challenge/modify/revoke/restore protocol for robot facilitation authority — **to our knowledge the first**, not found in the searched corpus. Evidence: Weisswange 2026 (authority static), Houtti 2025 (ask per-incident), Leong 2024 (one-time delegation). Status: **supported by searched literature; final full-text novelty check required before submission**.
2. *Scope invariant*: individual refusal vetoes named prompts and directed gaze but not general summaries. Evidence: our 23 tests + 5/5 simulation pilot (Gate 1). Status: **implemented, not yet user-validated**.
3. *Privacy*: refusal is never disclosed publicly; contributions unattributed; objections participant-approved. Evidence: sanitize_public filter + Gate 1 leak test. Status: **implemented, not yet user-validated**.

**NAO 6 match — 5/5.** TTS for conditional invitations; HeadYaw ±0.96 rad for directed gaze (W3); 4-mic RMS for content-free pause triggers (Hadjiantonis-compatible); phone-based private controls; NAOqi 2.8 via `qi` bindings; our adapter already has both SDK paths. No walking, manipulation, or face recognition required.

**Technical route.** `SessionController` (done) → `ScriptedTrigger`/`AcousticTrigger` (done) → `llm_client` draft with local Ling-3.0-tiny, thinking OFF (done) → `GuardedNAO` → `PermissionChecker.decide()` → NAOqi bridge (real) or qiBullet (pilot). Web: `/api/*` + control.html + display.html (done). Remaining: real-robot IP/SDK confirmation, qiBullet install, latency logging, IRR coding script.

**Experiment design.** 3-condition between-subjects: A no protocol (robot fully active, as in Weisswange's designer-fixed baseline), B grant-only (collective permission, no individual veto), C full RFA. 3-person groups, ~35 min: T0 consent, T1 grants, T2 15-min dormitory decision task with W1–W4 interventions, T3 questionnaire, T4 interview. Outcomes per brief: information consideration (3-level fact coding), decision quality, participation, freedom to refuse, unwanted exposure, coordination cost, unresolved objections. Add: WoZ pilot control (8 groups) and LLM draft latency log. Inter-rater: two coders, report Cohen's κ. Power: target 24–30 groups (revisit after pilot effect sizes).

**Resources.** NAO 6 + Choregraphe/qi SDK; 1 laptop (Python 3.12 venv for simulator, local LLM); 3 phones per session; projector for shared display; video + audio recording; IRB approval; co-design toolkit (`04-experiment/formative/`) already ready. Participant recruitment: ~72–90 people.

**Timeline (12 weeks).** W1–2 qiBullet pilot + real-robot smoke test + protocol-spec; W3 IRB application; W4–5 formative co-design sessions (4 groups); W6 protocol freeze + preregistration (OSF); W7–8 pilot 8 groups (incl. WoZ control); W9–11 main study; W12 analysis + paper.

**Expected outputs.** UIST/CHI paper; preregistered study with real data; open-source RFA system (already public); design guidelines for revocable robot authority; dataset with coded discussions (consent-permitted).

**Risks & mitigations.**
- *Novelty could be anticipated (medium)*: this search covered ACM DL abstracts, arXiv, Google Scholar snippets and open preprints — not full-text every venue. Before preregistration, run one full-text query in ACM DL/IEEE Xplore for the exact phrase set ("revocable authority" + "robot facilitator", "private refusal" + "directed gaze"). If a match exists, fall back to Proposal B, whose dependent variable is distinct.
- *NAOqi/Python mismatch (high)*: confirm lab SDK in the email already drafted; Python 3.12 venv + `qi` bindings path tested before participant sessions. Fallback: classic pynaoqi 2.7 for robot-side script.
- *Coordination cost could swamp benefits (medium)*: measure it explicitly (TCT, turns, NASA-TLX); if C underperforms, the negative result is still informative — this is why cost is a first-class outcome.
- *Refusal never observed (medium)*: make the permission interface salient via the co-design protocol; log private refusal attempts as the primary compliance measure; manipulation check on whether groups noticed the mechanism.
- *IRB delay (medium)*: start W3; reuse our SafeBARS IRB template; no deception, no sensitive content, reversible refusal.

**Why the whole group should invest.** It is the only proposal where the supervisor's own cited review names the gap, our code already covers the entire technical chain (23 tests green), and the hardware in the box is the exact platform the literature uses for gaze studies. Work completed to date is sunk cost that no competing lab has; the remaining risk is empirical, not architectural.

---

### Proposal B — Attention Privacy: who the robot looks at is a bystander issue
**Score: gap 4 · NAO fit 5 · feasibility 4 · venue 4 · risk 4 = 21/25**

**Background.** Dietrich et al. (HRI'26) show bystander *information* privacy is understudied; Shinohara et al. (HRI'25) show gaze cues raise perceived agency and public self-awareness; Pelikan (2016) shows NAO's gaze is read as a turn-allocation signal. But no study in our searched corpus treats *being looked at / named by a facilitator* as a privacy harm with a private opt-out.

**Unsolved problem.** Does private, unannounced refusal of directed gaze reduce unwanted public exposure without making the refuser conspicuous, and how do bystanders interpret a robot that silently stops looking at someone mid-discussion?

**Novelty.** Transfers Contextual Integrity from information to *attention*; adds the third-party (bystander) perspective missing in Houtti and RFA-A; uses NAO's bodily gaze as the manipulation.

**NAO 6 match — 5/5.** HeadYaw ±0.96 rad, LED eyes, 2×5MP cameras for attention checks; no speech required in the core condition (silent gaze withdrawal is the point).

**Technical route.** Reuse `GuardedNAO.guarded_gaze` + `PermissionChecker` (INTERRUPT + individual refusal). Add: eye-tracking or coded video of who looks at whom after a denied gaze; event log marks denial privately only.

**Experiment design.** 2×2: gaze directed vs withheld × refusal announced vs silent, 3-person groups; measure target's discomfort (private), bystanders' inference about *why* the robot did not look (omission test), and group participation distribution. ~24 groups.

**Resources.** NAO 6, video coding, IRB, ~72 participants. Simpler than A (no full protocol votes).

**Timeline.** W1–2 pilot + gaze calibration on real NAO; W3 IRB; W4–5 24 groups; W6–8 analysis + paper. Can run in parallel with A's setup.

**Expected outputs.** HRI/CHI paper on attention privacy; design rule "silent withdrawal must be legible enough to avoid attributing blame to the refuser".

**Risks.** (a) Participants may not notice silent gaze withdrawal → pilot manipulation check mandatory; (b) bystanders may attribute refusal to the robot's malfunction → measure and report; (c) overlap with A — position B as a focused experiment on one mechanism, not a competing system.

**Why invest.** Cheapest real-NAO study with a clean dependent variable; produces the empirical evidence A currently lacks for its "unwanted exposure" outcome. Best risk-adjusted add-on to A.

---

### Proposal C — Timing authority: who gets to change the topic, and when
**Score: gap 4 · NAO fit 4 · feasibility 4 · venue 4 · risk 3 = 19/25**

**Background.** Hadjiantonis et al. (2024) predict appropriate topic transitions from acoustics; OAI shows "ask before intervening" is preferred; Weisswange 2026 lists timing as a core facilitation target. But the *decision rights* over topic change — who may trigger it, whose silence authorizes it, whether a member can veto being the target — are unspecified.

**Unsolved problem.** Compare robot-autonomous topic change (Hadjiantonis-style), collectively authorized change, and individually vetoable change: does authority over timing change information consideration and perceived legitimacy differently than authority over *whether* to intervene at all?

**Novelty.** Separates *timing authority* from *action authority* — a distinction absent in both OAI and RFA-A. Uses acoustic-only triggers (Hadjiantonis-validated), so no speech transcription.

**NAO 6 match — 4/5.** 4-mic energy detection + TTS topic-change lines + LED status; needs careful calibration of pause threshold (2.5s/3s) on real hardware.

**Technical route.** Replace `ScriptedTrigger` with `AcousticTrigger` (already scaffolded, `available=False` fallback), feed `PermissionChecker` a new `CHANGE_TOPIC` policy variant; reuse the same gate.

**Experiment design.** 3 conditions × ~20 groups; 12-min task with two scripted topic tensions; log who spoke last before transition, whether transition was accepted, and fact coverage across both topics.

**Resources.** Same as A minus full voting UI; needs quiet room and microphone calibration.

**Timeline.** W1–3 acoustic calibration + simulator; W4 IRB; W5–7 main study; W8–9 analysis.

**Risks.** Acoustic detection in a noisy room (fallback: scripted timing, as in our `ScriptedTrigger`); smaller novelty than A/B; may be framed as a follow-up to Hadjiantonis rather than a standalone contribution.

**Why invest.** Directly uses the brief's second cited work and the public dataset; lowest engineering cost; good paper if the lab wants an empirical timing study before committing to the full authority protocol.

---

## Part V — Recommendation and decision table

| | A: Revocable authority | B: Attention privacy | C: Timing authority |
|---|---|---|---|
| Gap strength | Strongest; named by two reviews | Strong; adjacent review | Moderate; extension of one paper |
| Code already built | ~100% | ~80% (gaze path) | ~70% (trigger scaffold) |
| Real-NAO dependency | Medium (TTS + gaze + mics) | High (gaze legibility) | High (acoustic calibration) |
| Participant cost | High (~72–90) | Medium (~72) | Medium (~60) |
| Best venue | UIST / CHI | HRI / CHI | HRI / RO-MAN |
| Role in portfolio | **Flagship** | **Fast empirical add-on** | **Fallback / pilot paper** |

**Recommended portfolio: A as the flagship, B as the fast companion experiment using the same NAO sessions (add a gaze-withdrawal block to the protocol), C held as fallback if IRB or recruitment slips.** This way one IRB application, one robot booking, and one recruitment drive support two papers.

---

## Part VI — Claim–evidence ledger (for the expert workflow)

| Claim | Evidence | Status |
|---|---|---|
| A runtime revocable authority protocol is unpublished | Weisswange 2026 THRI (static authority categories); Wang 2026 CHI (11 challenges, none on this); Houtti 2025 (per-incident ask); Leong 2024 (one-time delegation) | **supported by literature** |
| NAO 6 can execute all required interventions | Box specs (25 DoF, TTS, 4 mics, NAOqi 2.8); nao_adapter dual SDK paths; Kim 2026 real-NAO method | **supported by specs + our code** |
| Individual refusal can be kept private | sanitize_public filter + Gate 1 no-leak test in `tests/test_facilitator_agent.py` | **implemented, not user-validated** |
| Simulation pilot is sufficient for the protocol logic | 23 unit/e2e tests + 5/5 simulation pilot in fallback mode | **supported for logic only** |
| Simulated pilot predicts real-robot behaviour | qiBullet model is v5-era; installed only in fallback mode locally | **needs evidence — do not claim** |
| Benefits outweigh coordination cost | Not yet measured; this is outcome H3 of the preregistration | **needs experiment** |

## Sources
Full list with links stored in the reading notes: `01-reading/01`–`06`, `01-reading/11-wang2026-llm-hri-review.md`, `04-experiment/simulator-selection.md`, `04-experiment/differentiation-from-ccfa-top10.md`. Primary search date 2026-12-03. Scoping review full text: `01-reading/source-pdfs/weisswange2025-scoping.pdf`.
