# Measures used in the corpus → RFA outcome mapping

Derived from Wang et al. CHI'26 §6.2 (taxonomy) and the empirical cards. Use this table to justify every RFA measure in the paper and preregistration.

| RFA outcome | Corpus measure / instrument | Source card | Our operationalisation |
|---|---|---|---|
| Information consideration | "granular accuracy scores tailored to specific tasks"; error logs | Wang 2026 §6.2.1 (Task Accuracy) | count unique critical facts in 3 categories: mentioned / substantively discussed / used in final reasoning |
| Decision quality | task success rate + predefined evidence-based justification | Wang 2026 §6.2.1 | correct dorm choice + scored justification against F1–F10 facts |
| Participation | dialogue turns, interaction duration, speaking distribution | Wang 2026 §6.2.1; Hadjiantonis 2024 | speaking time share (Gini) + voluntary spoken/written contributions |
| Freedom to disagree/refuse | "adjustable features that enhance transparency and control" (Usability); perceived freedom ratings; refusal attempts + respected rate | Wang 2026 §6.2.2 [109]; Houtti 2025 (ask preferred) | private perceived-freedom Likert + logged refusal attempts and gate outcomes |
| Unwanted public exposure | Safety (Godd-speed comfort), Cognitive Load (NASA-TLX), unwanted naming/gaze/disclosure | Wang 2026 §6.2.2; Shinohara 2025 (gaze → public self-awareness) | count of unwanted named prompts/directed gazes + discomfort ratings + bystander omission test |
| Coordination costs | Task Completion Time, response latency, number of dialogue turns, NASA-TLX | Wang 2026 §6.2.1–2 | seconds and turns spent on permission negotiation + TLX effort item |
| Unresolved objections | error logs; participant-approved accuracy; transparency | Wang 2026 §6.2.1 + Challenge-8 | participant-confirmed accuracy and retention in final record |

## Standard instruments confirmed in the corpus
- **Godspeed Questionnaire** (likeability, perceived safety, animacy) — Wang 2026 §6.2.2, used widely.
- **NASA-TLX** — cognitive/workload; Wang 2026 §6.2.2.
- **System Usability Scale** — Wang 2026 §6.2.2 [59, 68, 73, 81, 87, 94, 164, 175].
- **Davison meeting constructs** — Houtti 2025 (Communication, Discussion Quality, Status Effects, Teamwork).
- **Need for Closure / CHBWS / TAM** — Real-Time LLM Facilitation (charity allocation) — optional for our task.

## Technical metrics to log regardless of condition
- LLM draft latency per window (Wang 2026 flags API latency as "critical for real-time turn-taking" [115]).
- Gate decision + reason for every window (research log, already implemented).
- Public event count and private event count separately (privacy audit).
- Intervention window timing error vs protocol offsets W1–W4 (engineering validation).

## Measurement gaps we must disclose
- No corpus measure exists for "authority legibility" — we add it as an exploratory item.
- "Unresolved objections" has no standard instrument; our measure is an extension (state this explicitly).
- Snapshot-only measurement is the field norm (Wang 2026 Challenge-10); disclose as limitation.
