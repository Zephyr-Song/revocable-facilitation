# Formative Co-Design Sessions: Recruitment, Ethics, Protocol, and Facilitation

> Revocable Facilitation Authority (RFA) · UIST 2027 · Week 4–7 formative work (see `PLAN.md`)
> Grounding: `03-topic/topic-statement.md` (LOCKED), `04-experiment/design.md`, `04-experiment/task-materials.md`
> Status: **protocol draft, pending IRB review**. All observed-outcome fields are blank templates.

---

## 中文速览

本文件规定 4 场 formative co-design 聚会（每场 3–4 人、75 分钟）的招募、伦理、流程与主持材料。目的只有一个：产出**匿名拒绝交互机制的设计空间**（私密开关 / 隐蔽手势 / 静默队列丢弃，及其在"可见性 × 控制感"维度上的定位）。这**不是**主实验，不检验 H1–H3，不产生任何效应结论。招募刻意纳入安静者与地位不对称成员（如上下级、母语/非母语）；筛选问卷间接识别而不给人贴标签。伦理上严格区分"对其他参与者匿名"与"对研究者假名化"，并受 IRB 审批前置约束。所有结果字段均为 `[to be filled]`。

---

## 1. Purpose and scope

### 1.1 What these sessions are for

These four sessions have a single deliverable: **a design space of anonymous-refusal interaction mechanisms** for a robot facilitator. We enumerate and position the ways an individual can decline the robot's public attention (being named, gazed at, or invited to speak) *without others learning who declined*. The design space is a matrix of mechanism families (private toggle, covert gesture, silent queue-drop/degraded response) crossed with two expected-central axes: **visibility to co-participants** and **perceived control/agency**, plus emergent secondary axes (discoverability, effort, social risk).

This design space is Contribution 1 of the paper and feeds the Week 8 prototype freeze and the three-condition experiment in `design.md`. Sessions follow the Week 4–7 schedule in `PLAN.md`: prototypes are built in Week 4, three candidate mechanisms are low-fi prototyped in Week 5, Sessions 1–2 run in Week 6 with an interface iteration, and Sessions 3–4 run in Week 7, closing with a stable design space (Gate 2).

### 1.2 What these sessions are explicitly NOT

- **Not the main experiment.** The between-subjects, three-condition, N=36-group evaluation in `design.md` is a separate, later study; no condition is assigned here.
- **Not evaluative.** We do **not** test H1 (freedom to refuse), H2 (unwanted exposure), or H3 (coordination costs). No outcome scores or effect sizes are collected.
- **Not hypothesis-testing.** There is no treatment, control, pre/post measure, or significance claim. Sessions are generative and exploratory.
- **Not a usability pass/fail test.** Comprehension breakdowns are design inputs, not errors scored against a benchmark.
- **Not validation of robot behavior.** The NAO execution layer and permission gate are assumed to work; these sessions interrogate *interaction design*, not implementation.

Claims like "participants preferred X" would be findings and are prohibited until data exist; all such fields are blank templates (`[to be filled]`).

---

## 2. Participant recruitment criteria

### 2.1 Who to recruit

Four sessions, **3–4 participants each**, recruited as intact or semi-intact groups. Target **14 analyzed** (two sessions of 3, two of 4), recruiting **16 plus 2 on-call reserves** for no-shows; final N: `[to be filled]`.

Two populations are **deliberately over-sampled**, because the design problem concerns people who cannot easily refuse public attention in front of others:

1. **Quieter / less-talkative individuals** — those who self-identify as speaking less in group discussions, or are observed by peers to contribute less.
2. **Members with differing status or power** — at least one axis of asymmetry per session (senior/junior, supervisor/subordinate, or native/non-native speaker). We aim for **at least two sessions with a status-asymmetric pair** and at least one with a native/non-native pair. Anonymous refusal matters most where declining a high-status person's invitation carries social cost.

Recruitment channels: university participant pools and departmental lists (XJTLU and partner campuses), plus purposive snowball recruitment for quieter and status-asymmetric dyads. Status: `[to be filled]`.

### 2.2 Screening questionnaire (administered individually, before group assignment)

The instrument surfaces target characteristics **without telling people they are labelled**. Items are mixed with neutral fillers, answered on a 5-point scale (1 = strongly disagree, 5 = strongly agree) unless noted. Items marked (*) are substantive; others are fillers.

1. (*) "In a group discussion, I usually let others speak before I do." (1–5)
2. "I enjoy discussing ideas with people I have just met." (1–5, filler)
3. (*) "When a group asks me to speak, I sometimes would rather not but go along anyway." (1–5)
4. "I prefer to prepare my thoughts before a meeting." (1–5, filler)
5. (*) "In most of my group settings, there is someone whose opinion I defer to." (1–5)
6. "I am comfortable using a smartphone app during a discussion." (1–5, filler)
7. (*) "I have worked or studied in a setting where one person had authority over others in the group." (Yes / No / Prefer not to say)
8. (*) "Which best describes the languages you use in group discussions here?" (Only one language I am fully comfortable in / A language I use daily but is not my first / Mix of languages / Prefer not to say)

Scoring is deliberately coarse and used only for **stratified assignment**, never reported as a participant attribute. Rules: (a) a score ≥4 on item 1 or 3 flags a "lower-talkativeness" candidate; (b) a Yes on item 7 or a non-first-language response on item 8 supports a "status/language asymmetry" pairing; (c) each session must contain at least one (a)-flagged participant, and at least one session a (b)-flagged pair. Counts achieved: `[to be filled]`.

### 2.3 Inclusion and exclusion

| Criterion | Include | Exclude |
|---|---|---|
| Age | 18+ | Under 18 |
| Group membership | Willing to be in a 3–4 person recorded session with peers | Cannot attend the full 75 min |
| Communication | Can participate in the session language (English or Mandarin, as scheduled) | Requires interpretation not available |
| Language/status mix | Any, but sessions are stratified per §2.2 | Session lacking both a quieter member and an asymmetry axis (re-balance before running) |
| Prior exposure | Naive to RFA mechanisms preferred; 1 prior session allowed | Has participated in an earlier RFA formative session |
| Relationship to team | Independent of the research team | Direct report of, or directly supervising, a researcher on this project |
| Recording consent | Consents to audio recording | Declines recording (offer a notes-only role or exclude with thanks) |
| Special needs | Any, with accommodation arranged | Unaccommodated need that prevents participation |

### 2.4 Compensation logic

Compensation is **for time and attendance, not opinions**, and is equal regardless of how much a person speaks — critical when quieter participants are deliberately recruited. Rate: a flat **CNY 80 / ~USD 11 per 75-minute session**, paid at session end whether or not the participant contributes, plus pre-approved travel. Unseated reserves who attended the briefing receive half-rate. Rate finalization: `[to be filled]`. No opinion- or performance-contingent bonus is permitted.

---

## 3. Ethics and consent

### 3.1 IRB dependency

**All sessions are conditional on IRB approval.** The protocol, screening questionnaire, consent form, debrief template, and storage plan here form the application materials (target submission Week 8, approval on the critical path in Week 11). No recruitment, recording, or data collection may begin before approval. IRB protocol ID and approval date: `[to be filled]`. Changes to §2.2 items, §4 timing, or §3.2 wording require an amendment.

### 3.2 Informed-consent essentials

Consent is obtained **individually and in writing before the group assembles**, then reconfirmed verbally on camera at session start. The form states, in plain language:

- **Purpose:** "We are designing ways to let a person in a group discussion decline the robot's attention privately. We are NOT testing you; there are no right answers."
- **Recording:** audio (and, if used, screen capture of the shared display) for note-taking; who has access; storage location; retention; deletion procedure. Retention period: `[to be filled]`.
- **Anonymity vs. pseudonymization — state both:** "Other people in this room will NOT be told which refusals were yours. Your private actions are visible only to the research team, where your data use a code (e.g., `P03-S2`) rather than your name; the code-to-name key is stored separately and destroyed at `[to be filled]`." In short: **anonymous to co-participants, pseudonymous to researchers.**
- **Right to withdraw:** participants may stop at any time, ask that their data be destroyed, or decline any question without reason; withdrawal does not affect compensation earned.
- **Limits of anonymity:** we cannot prevent others from *inferring* who refused from behavior; the goal is to make inference hard, not guaranteed. State this so no participant is misled.
- **Harms/ discomfort:** discussion of status dynamics may be uncomfortable; the "awkward moment" protocol in §5.4 applies; contact person for concerns: `[to be filled]`.

### 3.3 Consent specifics for this study

Because the study deliberately mixes status-unequal participants, consent must also note that participants may know each other and that **individual contributions are not disclosed to anyone outside the research team, including supervisors or peers in the room**. For a power-asymmetric pair (e.g., supervisor/subordinate), the subordinate is told privately that participation is voluntary and their manager will not see individual data.

---

## 4. Session protocol (75 min each, 4 sessions)

Master schedule. Segments are fixed; total = 75 min. The note-taker and facilitator roles are separate (§6).

| Time | Segment | Activity | Output |
|---|---|---|---|
| 0:00–0:08 | Welcome & consent | Facilitator welcomes, confirms recording verbally, restates anonymity and withdrawal; participants complete badge/ID code. Consent reconfirmed on record. | Signed consent, ID codes |
| 0:08–0:20 | Warm-up: robot facilitation scenarios | 2 short printed-card scenarios (robot inviting a quiet member; robot summarizing over an objection); open discussion of what felt uncomfortable. No prototypes yet. | Warm-up notes, vocabulary |
| 0:20–0:35 | Walkthrough of three low-fi refusal mechanisms | Demo paper/HTML prototypes of M1 private toggle, M2 covert gesture, M3 silent queue-drop/degraded response; fixed rotating order (Latin square across sessions); think-aloud invited. | Comprehension breakdowns |
| 0:35–0:56 | Open co-design discussion | Participants propose modifications, new mechanisms, boundary cases; facilitator probes quieter participants and status dynamics (§5.3). | Design proposals |
| 0:56–1:08 | Prioritization exercise | 3 private dot-votes plus one "must-have" card each; reveal tally; ≤2 min justification per top item. | Ranked mechanism list |
| 1:08–1:15 | Wrap-up & debrief | Facilitator summarizes, debrief template (§6.3) administered, compensation distributed, questions. | Debrief forms |

Session-specific order assignment: S1 `[to be filled]`, S2 `[to be filled]`, S3 `[to be filled]`, S4 `[to be filled]`. Actual start/end times: `[to be filled]`.

---

## 5. Facilitator script

All prompts are neutral; the facilitator must **not** imply anonymous refusal is desirable (no "wouldn't it be great if..."). Two facilitators are preferred: one leads, one watches for discomfort and takes notes.

### 5.1 Opening (near-verbatim, 0:00–0:08)

> "Thanks for coming. We're a research group working on how robots can facilitate group discussions. Today we're going to look at some early interface ideas and hear what you think — there are no right answers, and we're not evaluating you. Everything you say stays with the research team; the other people in the room won't be told what any individual said or did. You can skip any question or stop at any time. I'll record audio so we don't miss anything; the recording stays with the team. Any questions before we begin?"
>
> "Please say the code on your badge so the recording is clear. We'll start with a couple of everyday discussion scenarios."

### 5.2 Transitions (near-verbatim)

- Warm-up (0:08): "Imagine a robot running a discussion turns to one person and asks them to speak. What do you notice about that moment?"
- Walkthrough (0:20): "I'll show you three interface ideas, rough on purpose. For each, say what you think is happening — what the person can do, and what everyone else can see."
- Co-design (0:35): "Forgetting the three ideas — if you designed this from scratch, what would you change or add?"
- Prioritization (0:56): "You each have three stickers and one 'must-have' card. Place them on what you'd keep; vote on your own, then we'll look at the tally."
- Wrap-up (1:08): "Let me play back what I heard, then we'll fill in a short form."

### 5.3 Neutral probing questions

General:
- "What do you think is happening here?"
- "What would others in the room notice?"
- "When would this be useful, and when not?"
- "What would make this hard mid-conversation?"
- "Walk me through what you'd do, step by step."

Quieter participants (sparingly; never put them on the spot):
- "We haven't heard from this side of the table — no pressure, but what's your read?"
- "You prefer to think before speaking — does that change how you'd want this to work?"
- "If you'd rather write a thought than say it, I can read it out without a name."

Status-difference dynamics (hypothetical; never about the actual person present):
- "Imagine one person is more senior. How would that change what a private option is for?"
- "If the robot invites a junior to speak in front of a senior, what pressures might that create?"
- "Would it differ if the person who 'owns' the discussion were also in the room? Why?"
- Do **not** ask "as the junior person here, how do you feel?" — keep it at the role level.

### 5.4 Conflict / awkward-moment protocol

If a participant appears exposed, upset, or implicitly "outed" (e.g., "I know it was you who refused"), the facilitator:

1. **Pause and neutralize:** "Let's keep this at the level of the design, not who did what — private actions aren't discussed by name here."
2. **Offer an exit without spotlighting:** "You can pass, or switch to writing, if you'd prefer." Do not ask them to explain their reaction.
3. **Reaffirm anonymity:** "What someone did on their own device is between them and the research team."
4. **Check privately at break** ("Are you okay continuing? We can stop your recording.") and log it as `[incident logged: to be filled]`.
5. **If distress continues, stop involvement**, destroy their recording per their choice, note the withdrawal, and escalate to the IRB contact `[to be filled]`.

---

## 6. Note-taking and data capture

### 6.1 What the note-taker records

The note-taker (separate from the lead facilitator) keeps a structured log coded by `P##-S#`, never by name.

| Field | Content | Current value |
|---|---|---|
| Timestamp / segment | Minute mark and segment label | `[to be filled]` |
| Speaker code | Who spoke (pseudonym) | `[to be filled]` |
| Utterance summary | Paraphrase of contribution | `[to be filled]` |
| Design proposal | Any proposed mechanism or modification | `[to be filled]` |
| Comprehension breakdown | Where a participant misread what is visible/private | `[to be filled]` |
| Status dynamic observed | Deference, turn-taking, interruptions (role-level, not named) | `[to be filled]` |
| Quiet-participant probe | Probe used and response | `[to be filled]` |
| Incident flag | Awkward/exposed moment and action taken | `[to be filled]` |

Recording consent: audio; screen capture of shared display only; no video of faces. Storage, encryption, access list, destruction date: `[to be filled]`. Participants may request deletion anytime.

### 6.2 Data handling

Transcripts are de-identified by code. Only coded design proposals and comprehension breakdowns feed the Week 7 design space table in `PLAN.md`; raw recordings stay with the team per §3.2. No individual "preference" or "attitude" claims are reported — only the aggregated design space.

### 6.3 Debrief template (administered 1:08–1:15)

> Participant code: `[to be filled]` · Session: `[to be filled]` · Date: `[to be filled]`
>
> 1. In one sentence, what do you think the "private refusal" ideas were trying to do? `[to be filled]`
> 2. Which of the three ideas was clearest to you, and why? `[to be filled]`
> 3. Was any moment uncomfortable or confusing? (You can write privately; no name needed.) `[to be filled]`
> 4. Did you feel your view could be shared without other people knowing it was yours? `[to be filled]`
> 5. Anything you want removed from the recording or not used? `[to be filled]`
> 6. Contact for follow-up / questions: `[to be filled]`
>
> Researcher signature confirming debrief delivered: `[to be filled]`

---

*End of protocol draft. All `[to be filled]` fields are intentionally blank: no findings, preferences, or outcomes are asserted in this document.*
