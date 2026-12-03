# Reusable study designs from the NAO/HRI corpus

Every entry gives the source card and the transferable decision. Numbers are copied from sources; do not treat them as RFA's planned sample without re-deriving power.

## D1 · Three-condition between-subjects group study
- **Source**: Houtti et al. CHI'25 (card N/P); Gillet-style group HRI studies.
- **Shape**: control vs partial mechanism vs full mechanism; 3–7 people per group; 15–30 min task.
- **Why it fits RFA**: our A/B/C (no protocol / grant-only / full RFA) is this template.
- **Transfer decision**: keep group as the unit of analysis; report group-level N, not just participant N.

## D2 · Formative co-design before system freezing
- **Source**: Houtti 2025 (9 ideation sessions), Wang 2026 CHI review (§6.1.6 co-design/bodystorming/think-aloud), our `04-experiment/formative/`.
- **Shape**: ideation → low-fi probe → mechanism ranking → design implications.
- **Transfer decision**: use the review's own method vocabulary when describing this in the paper; deliberately include quieter/lower-status participants (our recruitment protocol).

## D3 · Wizard-of-Oz control
- **Source**: Houtti 2025; Wang 2026 review says WoZ is "prevalent" [6, 56, 58, 126, 144, 188]; Leong 2024; Furhat facilitation thesis (Tampere).
- **Shape**: same script, human-hidden controller, identical robot behaviour.
- **Transfer decision**: add a pilot-only WoZ arm (8 groups) to separate "mechanism effect" from "robot presence effect". This closes gap #1 in `11-wang2026-llm-hri-review.md`.

## D4 · Real-robot 4×2 factorial with NAO
- **Source**: Kim et al. CHI'26 (card P10), N=60, NAO vs human collaborator × 4 feedback types.
- **Shape**: mixed design, manipulation check (76.67% self-attributed failure).
- **Transfer decision**: copy the manipulation-check discipline; keep robot feedback style constant across conditions as a control variable.

## D5 · Video-based vignette study for ownership framing
- **Source**: Pham et al. DIS'26, n=225, 5 ownership framings, identical nodding behaviour.
- **Shape**: between-subjects video; measures cohesion, status, role attribution.
- **Transfer decision**: if IRB/recruitment slips, a vignette version of RFA (phone UI + scripted video) is a valid fallback experiment — but it cannot support embodiment claims.

## D6 · Acoustic-only trigger study with public dataset
- **Source**: Hadjiantonis et al. RO-MAN'24; public dataset `ghadj/topic-change-robot-discussions-data-2024`.
- **Shape**: annotate real group discussions, train acoustic-only classifier, compare with rule-based.
- **Transfer decision**: our W1/W2/W4 pause triggers can be validated offline on this dataset before real robot use; note it is topic-change data, not authority data.

## D7 · Simulated decision logic + real robot for embodiment
- **Source**: AttentiveSupport IROS'24 (Smile/Bullet for logic), Wang 2026 review (simulation = complementary method, §6.1.6), our `simulation_pilot.py`.
- **Shape**: logic validated deterministically in simulation; social effects measured only with real robot + users.
- **Transfer decision**: mandatory framing — the simulated pilot is engineering validation, never an HRI finding.

## D8 · Bystander / third-party perspective
- **Source**: Dietrich et al. HRI'26 scoping review (Contextual Integrity); Shinohara et al. HRI'25 (gaze cue → agency → public self-awareness).
- **Shape**: measure the non-target participants' perception, not only the target's.
- **Transfer decision**: in RFA sessions, ask bystanders "why did the robot not look at P1?" — if they attribute refusal to malfunction, the anonymity claim fails. This is a cheap, decisive manipulation check.

## Sampling reference points (reported, not adopted)
| Study | N | Unit |
|---|---|---|
| Houtti 2025 | 68 across 12 groups (+18 interviews) | group |
| Pham 2026 | 225 | individual (video) |
| Kim 2026 | 60 | individual |
| Guo 2026 | 32 strangers / 16 pairs | pair |
| Hadjiantonis 2024 | public annotated dataset | discussion |
| Our preregistration v1.0 | 24–30 groups target | group |
