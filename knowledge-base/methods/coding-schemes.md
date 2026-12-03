# Discourse coding and inter-rater reliability

## The problem
The supervisor's brief requires "independently coded discussions". Wang et al. CHI'26 reports Cohen's kappa for its own coding (modality IRR 0.768, morphology 0.894, application domain 0.904, lower for ambiguous categories). Reporting coded counts without IRR would be a visible methodological gap.

## Coding scheme for RFA discussions (three passes)

**Pass 1 — Critical fact units.** Segment transcript into propositions that bear on the decision. Code each as:
- `mentioned` — stated at least once
- `substantively_discussed` — taken up by another participant (question, challenge, elaboration)
- `used_in_final_reasoning` — cited in the group's justification

**Pass 2 — Participation events.**
- `turn` (speaker, start, end)
- `interruption` (overlap > 0.3 s)
- `voluntary_contribution` (spoken or written)
- `robot_window` (W1–W4, with gate outcome)

**Pass 3 — Authority events.**
- `permission_negotiation` (vote / challenge / restore / revoke turns)
- `refusal_attempt` (private log only; never in public coding)
- `objection_retention` (participant-confirmed accuracy)

## IRR procedure
1. Two coders, independently code 20% of sessions (≥5 groups) after training on 2 pilot sessions.
2. Compute **Cohen's κ** per code category; report all values in the paper.
3. Target κ ≥ 0.70 for each; below that, refine code definitions and recode — do not report only the good categories.
4. After agreement, one coder completes the remainder; note this in Methods.

## What the corpus says about coding discipline
- Pelikan 2016 (EMCA): rigorous transcription with overlap and silence timing; evidence is recurrence across a collection, not frequency counts. Our Pass 2/3 borrow the timing discipline but add counts.
- Hadjiantonis 2024: acoustic/body-language features annotated from real discussions; public dataset can be used to train our coder on turn timing.
- Wang 2026: lower-agreement categories were fixed by calibration meetings + second coding pass — copy this procedure.

## Required output files (to be produced when real data arrives)
- `05-paper/data/coded/<session_id>.json` — per-session event codes
- `05-paper/data/irr_report.md` — κ table, disagreement examples, resolution log
- `05-paper/data/codebook_v1.md` — frozen code definitions used for preregistration

No real discussion data exists yet; these paths are prepared but intentionally empty.
