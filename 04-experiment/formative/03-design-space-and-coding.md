# Formative Co-Design · Design Space Template & Qualitative Coding Scheme

> **Status:** TEMPLATE — all participant-derived cells are blank (`[to be filled]`).
> This file is the analytic backbone of Step 2 (formative co-design) and the
> scaffold for the paper's **first contribution: the anonymous-refusal design
> space** (RQ1). It must be completed from real formative-session data before
> any design-space claim appears in the manuscript.
>
> Anchors: `03-topic/topic-statement.md` (RQ1–RQ3) ·
> `src/permission_checker.py` (enums below) ·
> `02-refusal-mechanism-candidates.md` (the three candidate mechanisms).

---

## 1. What the design space is, and why it is the UIST contribution

A *design space* here is a structured map of the choices a designer has when
building an anonymous-refusal interface for a robot facilitator. It is not a
single design. The paper's claim is that this space — and the positioning of
three candidate mechanisms within it — is new knowledge produced by
co-design with real participants, not by designer intuition.

The space is defined by three axes (§2). Each candidate mechanism occupies a
position; formative sessions tell us (a) where users actually place each
mechanism, (b) which positions users find acceptable or confusing, and
(c) whether any important position is missing from our three candidates.

**Honest boundary:** the axes are *provisional*, derived from the locked topic
statement and the implemented gate. Participants may reject, rename, or add
an axis. §2.4 records those decisions explicitly.

---

## 2. The design space axes

### Axis A — Attribution / Visibility of the refusal
How much can other group members infer that a refusal happened, and by whom?

| Position | Label | Meaning | Candidate mechanism |
|---|---|---|---|
| A0 | Fully silent | No observable signal at all; group cannot tell a refusal occurred | Private toggle / silent-queue drop |
| A1 | Ambiguous signal | Something seems "off" but is not attributable to a person | Degraded response |
| A2 | Attributable to situation | Group knows attention shifted, but attributes it to the situation, not a person | [to be filled] |
| A3 | Attributable to person | Group can identify who refused — **outside this project's scope** (violates the core promise) | excluded by design |

### Axis B — Locus of control
Who holds the refusal decision, and at what granularity?

| Position | Label | Meaning | Candidate mechanism |
|---|---|---|---|
| B0 | Pre-session blanket | Set once before discussion (opt out of all direct attention) | Private toggle |
| B1 | Per-incident, proactive | Decide at the moment, before the robot acts | Silent-queue drop |
| B2 | Per-incident, reactive | Robot already moved; user cancels/redirects after the fact | [to be filled] |
| B3 | Collective | Group-level authority state only, no individual control — this is the *baseline*, not a refusal mechanism | conditions A/B in `design.md` |

### Axis C — Surface / Expressiveness of the interface
Where does the control live, and how much does it communicate?

| Position | Label | Meaning | Candidate mechanism |
|---|---|---|---|
| C0 | Hidden personal device | Phone-only, invisible to others | Private toggle |
| C1 | Ambient robot behavior | Expressed through robot timing/gaze, not a screen | Silent-queue drop |
| C2 | Reformulated language | Robot changes wording to avoid naming | Degraded response |
| C3 | Shared public display | Visible to all — **conflicts with anonymity**, excluded | excluded by design |

### 2.4 Participant-driven axis decisions (to be filled from sessions)

| Session | Axis challenged? | Proposed rename / new axis | Evidence (quote or observation ID) | Adopted? (Y/N) |
|---|---|---|---|---|
| S1 | [to be filled] | [to be filled] | [to be filled] | [to be filled] |
| S2 | [to be filled] | [to be filled] | [to be filled] | [to be filled] |
| S3 | [to be filled] | [to be filled] | [to be filled] | [to be filled] |
| S4 | [to be filled] | [to be filled] | [to be filled] | [to be filled] |

---

## 3. Mechanism × axis positioning matrix (fill during analysis)

For each mechanism, record where participants **actually** placed it (not
where the designer intended). One row per session per mechanism; use the
blank columns to capture divergence.

| Mechanism | Session | Axis A position | Axis B position | Axis C position | Participant quote / ID | Designer-intended position | Mismatch? |
|---|---|---|---|---|---|---|---|
| Private toggle | S1 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | A0/B0/C0 | [to be filled] |
| Private toggle | S2 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | A0/B0/C0 | [to be filled] |
| Silent-queue drop | S1 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | A0/B1/C1 | [to be filled] |
| Silent-queue drop | S2 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | A0/B1/C1 | [to be filled] |
| Degraded response | S1 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | A1/B1/C2 | [to be filled] |
| Degraded response | S2 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | A1/B1/C2 | [to be filled] |
| *(add rows for S3, S4, and any participant-proposed 4th mechanism)* | | | | | | | |

---

## 4. Mapping to the implemented gate

For traceability between the design space and the system, record which
`PermissionChecker` branch each mechanism exercises. Verified against
`src/permission_checker.py`:

| Mechanism | Decision path | DenyReason when effective | Public event | Private / research event |
|---|---|---|---|---|
| Private toggle (PT) | `record_refusal()` → `_refusals`; `decide()` → explicit-target branch | `TARGET_REFUSED` | none | `refusal` (private); research `decision{reason="target_refused"}` |
| Silent-queue drop (SD) | `decide()` → individual-refusal branch (directed gaze, no explicit target) | `INDIVIDUAL_REFUSAL` | none — **current code does NOT emit `queue_cleared` for a refusal** | `refusal` (private); research `decision{reason="individual_refusal"}`; HeadYaw drop evidenced on video |
| Degraded response (DR) | `decide()` denies named form; robot re-issues `target=None` form that `decide()` ALLOWs | `INDIVIDUAL_REFUSAL` | reformulated utterance: `intervention` + `intervention_complete` | `refusal` (private) |

> **Accuracy note (verified 2026-11-30 against `src/permission_checker.py`).**
> `queue_cleared{dropped, reason}` is emitted **only** by `_clear_queue()`,
> which is called from `revoke()` / `challenge()` via `_pause_interventions()` —
> it is a *collective authority* event, **not** an individual-refusal event.
> Emitting it for a silent drop would be auditable but would publicly signal
> that an intervention was aborted, breaking anonymity. Therefore the SD row
> above correctly records **no public event**; a private `queue_drop` event is
> a **proposed extension**, not current behavior. This distinction is spelled
> out in `02-refusal-mechanism-candidates.md` §2, step 4.
>
> Verification checkpoint before writing this into the paper: run
> `python -m unittest discover -s tests`, inspect `public_events()` after a
> refusal (must be empty for that intervention window), and confirm no
> `member` identifier reaches the public stream. The anonymity claim depends
> on this property.

---

## 5. Qualitative coding scheme

### 5.1 Unit of analysis
Each *design-relevant utterance* by a participant: a proposal, a critique,
a comprehension breakdown, a statusdynamic remark, or a preference statement.

### 5.2 Codebook (deductive seeds + inductive additions)

| Code | Definition | Include when | Exclude when | Deductive/Inductive |
|---|---|---|---|---|
| `ANON-TRUST` | Participant judges whether refusal is truly unobservable | Comments on "no one would know", doubt about leakage | Generic trust in robots | Deductive (RQ1) |
| `ANON-DOUBT` | Participant suspects others could still infer the refuser | Pattern detection, "people would figure it out" | — | Inductive (expected) |
| `CONTROL-AGENCY` | Sense of having a say over robot attention | "I could stop it", "I had no choice" | Preference for a mechanism without agency language | Deductive (RQ2) |
| `EXPOSURE-HARM` | Discomfort from being named/gazed at | "I felt put on the spot" | Discomfort with task content | Deductive (RQ2) |
| `STATUS-DIFF` | Status/power difference shapes willingness to refuse | Junior hesitant, senior dominating, non-native speaker quiet | Mere role description | Deductive (brief requirement) |
| `COMPREHENSION-BREAK` | Participant misunderstands a mechanism | Wrong mental model of toggle/queue/reformulation | Correct question seeking clarification | Deductive |
| `COST-NEGOTIATION` | Effort/time of managing permissions | "too many steps", "slows us down" | Task difficulty | Deductive (RQ3) |
| `INFO-QUALITY` | Trade-off concern with information consideration | "we might miss facts", "the robot skipped input" | — | Deductive (RQ3) |
| `MISATTRIBUTION-FEAR` | Fear the robot misrepresents someone's words | Concerns about degraded response fabrication | — | Inductive (from ethical guardrail) |
| `NEW-*` | Inductively added codes | Any new theme; name `NEW-<short-label>` and log definition + first occurrence | — | Inductive |

### 5.3 Coding procedure
1. Two independent coders code all 4 session transcripts.
2. After 25% of transcripts, compute Cohen's κ per code; target κ ≥ .75.
3. Resolve disagreements by discussion; update codebook with a dated revision log.
4. Inductive codes must record: definition, first occurrence (session + utterance ID), and which coder proposed them.
5. Report both code frequency (utterances per code per session) and *salience* (whether the code changed a design decision).

### 5.4 Codebook revision log

| Date | Revision | Code added/changed | Reason | Coders |
|---|---|---|---|---|
| [to be filled] | v0.1 | initial deductive seeds | pre-session | — |
| [to be filled] | v0.2 | [to be filled] | [to be filled] | [to be filled] |

---

## 6. Design decision log (the audit trail UIST reviewers look for)

| Decision ID | Session / evidence | What changed in the interface | Which mechanism | Which axis | Rationale quote | Status |
|---|---|---|---|---|---|---|
| D1 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | [to be filled] | [to be filled] |
| D2 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | [to be filled] | [to be filled] |
| D3 | [to be filled] | [to be filled] | [to be filled] | [to be filled] | [to be filled] | [to be filled] |

> The paper's design-space section should read as a chain of *evidence →
> decision*: each axis position and each mechanism refinement traces to a
> session observation. If a decision has no evidence row, it is a designer's
> assumption and must be labeled as such.

---

## 7. Gate 2 criteria (from PLAN.md Week 7)

Before proceeding to prototype freeze and IRB, all of the following must hold:

- [ ] All 4 sessions run with the required participant mix (quieter + status-differentiated).
- [ ] Each of the 3 mechanisms was comprehension-tested at least once.
- [ ] Design-space axes reviewed against participant input; §2.4 filled.
- [ ] Inter-coder κ ≥ .75 on primary codes (`ANON-TRUST`, `CONTROL-AGENCY`, `EXPOSURE-HARM`, `STATUS-DIFF`).
- [ ] At least one participant-proposed mechanism or axis change considered in §3 / §2.4.
- [ ] Recommended mechanism for the main experiment selected, with rationale in §6.
- [ ] Ethical guardrail confirmed: no mechanism makes the robot fabricate speech or state false facts.

**Do not proceed to Step 3 (prototype freeze / IRB) until Gate 2 is signed off.**
