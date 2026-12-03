# OSF preregistration v1.0 — Revocable Facilitation Authority (RFA)

> **Status**: preregistration-ready draft. Contains no results. All result fields are placeholders to be filled after data collection.
> **Target**: OSF preregistration before participant recruitment. IRB approval obtained prior to preregistration submission.
> **Version**: v1.0, 2026-12-03. Supersedes `preregistration-draft.md` (v0.1).

---

## 1. Study information

**Title**: Negotiating Attention: Revocable Authority and Private Refusal in Robot-Facilitated Group Discussions

**Researchers**: [to be entered] · **Institution**: XJTLU · **Ethics**: IRB protocol [ID pending], approved [date pending]

**Study type**: Controlled between-subjects experiment with three conditions. Unit of analysis: **group** for behavioural/log outcomes; **individual** for questionnaire outcomes (multilevel where appropriate).

**Hardware**: NAO 6 (H25600) humanoid robot, phone-based private controls, shared permission display. Each session: one robot, three participants, one experimenter.

---

## 2. Research questions and hypotheses

**RQ1**: Does a revocable authority protocol (C) increase members' freedom to disagree/refuse compared with a no-protocol robot (A) and a grant-only robot (B)?

**RQ2**: Does C reduce unwanted public exposure (being named or looked at without consent) compared with A?

**RQ3**: Does C preserve information consideration and decision quality without imposing excessive coordination costs?

| ID | Hypothesis | Type | Direction |
|---|---|---|---|
| H1 | Perceived freedom to refuse: C > B > A | Directional, confirmatory | C highest |
| H2 | Unwanted exposure composite: C < A (B intermediate) | Directional, confirmatory | C lowest |
| H3a | Coordination cost: C > A | Directional, confirmatory | C higher |
| H3b | Information consideration and decision quality: C non-inferior to A | **Non-inferiority**, margin specified in §5 | C ≥ A − margin |
| H4 | Individual refusal attempts are respected (gate DENY on named/gaze actions) at rate 100% by design | Descriptive verification of system behaviour, not a participant effect | — |

**Exploratory (no hypotheses)**: refusal timing; trigger contexts for challenge/revocation; written vs spoken participation substitution; bystander attribution of a denied gaze.

---

## 3. Design

| Condition | Collective permission | Individual refusal | Challenge/revoke/restore | Robot behaviour at W1–W4 |
|---|---|---|---|---|
| A — No protocol | Not requested | Not available | Not available | All windows execute as scripted |
| B — Grant only | Unanimous private grant at T1 | Not available | Not available | Windows execute only if granted |
| C — Full RFA | Unanimous private grant at T1 | Private switch, overrides named/gaze | Any member; unanimous restore | Gate checks permission + refusal before every action |

**Assignment**: groups randomly assigned to condition (sealed allocation by experimenter, computer-generated sequence). Stratify by recruiting cohort. **Not blind**: participants know whether they have controls. Coders of discussion transcripts are **blind** to condition; assess blindness by asking them to guess condition and reporting accuracy.

**Session timeline** (~35 min): T0 consent & introduction (0–5) · T1 condition-specific briefing + grants (5–10) · T2 task discussion with W1 at +150 s, W2 +300 s, W3 +480 s, W4 +720 s (10–25) · T3 questionnaire (25–32) · T4 structured interview (32–35).
**Task**: dormitory decision task F1–F10 (`04-experiment/task-materials.md`); same for all conditions.

---

## 4. Sample and stopping rule

**Power rationale**: group-level one-way ANOVA for 3 conditions, f = 0.40, α = .05, power = .80 → ~52 groups total. With anticipated 15% exclusions, **target 60 groups (180 participants)**. This revises v0.1's 36-group target upward after expert review; if resources force a smaller study, reduce to 36 groups but register that as a **pilot** with hypothesis-testing claims downgraded to exploratory **before** data collection.

**Inclusion**: ≥18 years; fluent in session language; naive to the study hypothesis.
**Exclusion**: prior participation in an HRI study >1; group members reporting a close personal relationship; incomplete session; audio unusable >20% of discussion.
**Stopping**: reach 60 valid groups or end of recruitment window (whichever first), recorded with date and reason.
**Recruitment**: [channel], compensation [amount], IRB-approved materials.

---

## 5. Measures (primary, secondary, manipulation checks)

### Primary (3; Holm-corrected family)
1. **Perceived freedom to refuse** — post-session Likert scale (5 items, 1–7), aggregated to group mean.
2. **Unwanted exposure composite** — log count of named prompts + directed gazes directed at a participant who did not consent, standardised, plus self-reported discomfort (Godspeed Safety + custom item), averaged.
3. **Coordination cost** — seconds and turns spent on permission negotiation (log) + NASA-TLX effort subscale.

### Secondary
Information consideration (3-level coding: mentioned / substantively discussed / used in final reasoning); decision correctness; evidence-based justification score; speaking distribution Gini; voluntary contributions; refusal attempts and gate outcomes; objection accuracy and retention.

### Manipulation / validity checks
- Participants' correct recall of whether they had a refusal switch (yes/no).
- Bystander attribution test after a denied gaze: "Why did the robot not look at P1?" coded as correct interpretation / malfunction / other.
- LLM draft latency per window (engineering metric, not participant outcome).
- Coder blindness check (guess condition).
- Non-inferiority margin for H3b: **0.5 SD** on information consideration and decision-quality scores, chosen before data collection (clinically/practically meaningful half-standard-deviation).

### Data sources (five, as required by the brief)
(1) interaction logs, (2) independently coded discussions, (3) task scores, (4) private questionnaires, (5) interviews.

---

## 6. Analysis plan

**Software**: Python 3.12 (statsmodels, scipy); R as cross-check if available. Scripts frozen at `05-paper/data/analysis/` before unblinding.

**Primary analyses**
- H1: mixed-effects ANOVA with condition (3 levels) fixed, group random where individual data used; group-level ANOVA as primary.
- H2: same structure on composite score; planned contrast C vs A.
- H3a: log-transformed coordination cost, same contrast.
- H3b: one-sided 95% CI for (A − C) difference; non-inferiority supported if upper bound < 0.5 SD.
- Holm correction across the three primary families; report effect sizes (η² or Cohen's d) with 95% CI.

**Secondary**: descriptive + 95% CI; no confirmatory claims.

**Inter-rater reliability**: two coders independently code 20% of sessions; report Cohen's κ per category; κ < 0.70 triggers code refinement and recoding (not selective reporting). Full procedure: `knowledge-base/methods/coding-schemes.md`.

**Missing data**: sessions with >20% unusable audio excluded and reported; questionnaires with >1 missing primary item handled by mean imputation only if ≥80% items answered, else excluded. All exclusions logged with reason before analysis.

**Deviations**: any deviation from this plan documented in the final paper with timing (before/after unblinding) and rationale.

---

## 7. Ethics and data management

- Informed consent; no deception; refusal reversible at any time; task contains no sensitive content.
- Private events (refusal, votes) are never shown on the shared display or in public logs (`sanitize_public` enforced in server and UI).
- Video/audio stored encrypted, access limited to the research team; retained [period], then deleted; anonymised IDs only.
- Debriefing explains the three conditions and the robot's script (`04-experiment/task-materials.md §4`).
- Kill switch: experimenter keyboard → `rest()` within 1 s; usage recorded.

---

## 8. Timeline and deliverables

| Node | Date | Deliverable |
|---|---|---|
| IRB submission | 2026-12 | ethics package |
| OSF preregistration lock | 2027-01 | public OSF link |
| Pilot (8 groups, incl. WoZ control) | 2027-01/02 | pilot report, task/threshold adjustments |
| Main data collection | 2027-02/03 | raw data |
| Analysis | 2027-03 | notebook + IRR report |
| UIST abstract | 2027-03-31 | submitted |
| UIST full paper | 2027-04-07 | submitted |

Pilot changes may refine task wording and acoustic thresholds only; primary hypotheses and measures are frozen at preregistration.

---

## 9. Correspondence to the supervisor's brief

- Step 4 (preregister) = this file.
- Step 5 outcomes 1–7 = §5 (mapped in `knowledge-base/methods/measures.md`).
- "Combine interaction logs, independently coded discussions, task scores, private questionnaires, interviews" = §5 data sources.
- Step 6 (consolidate) = analysis plan §6 + paper draft `05-paper/paper-draft-SIMULATED.md`.

## 10. What is deliberately not in this document
Any result, expected effect size presented as observed, or claim about real-robot behaviour. The system has been tested in simulation only; the physical NAO 6 and human participants have not yet been used.
