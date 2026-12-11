# Claim → evidence ledger (writing-time hard constraint)

**Rule**: no claim in abstract/introduction/discussion may be stronger than its Status here. Promote only when real evidence exists. Updated 2026-12-03.

## Claims about the field

| # | Claim | Evidence | Status |
|---|---|---|---|
| F1 | Robot facilitation effectively influences group dynamics but lacks consolidated design theory | Weisswange 2026 THRI scoping review (108 papers / 85 targets) | **supported** |
| F2 | "Ownership and intent" is explicitly named as understudied in robot group facilitation | Weisswange 2026, p.41: "an important yet understudied consideration" | **supported** |
| F3 | Robot facilitation has unintended social effects (conformity, exclusion, bias) | Weisswange 2026 §7; Shen et al. [345], Hitron et al. [171], [281] | **supported** |
| F4 | No study in our searched corpus implements runtime grant/challenge/revoke/restore of an embodied facilitator's authority | Searched corpus: 21 cards; closest are Houtti (per-incident ask), Leong (one-time delegation), Niinivaara (anonymous signalling) | **supported by searched corpus — requires final full-text check before submission** |
| F5 | LLM-HRI reviews list 11 challenges but none about revocable authority | Wang 2026 CHI'26, §8 and our reading note | **supported** |
| F6 | Simulation is a complementary method, not an HRI evaluation strategy | Wang 2026 §6.1.6; AttentiveSupport uses custom sim for logic only | **supported** |
| F7 | Nobody has ever studied private refusal of robot attention | **Not established** — only "not found in searched corpus" | **do not claim — use F4 wording** |

## Claims about our system

| # | Claim | Evidence | Status |
|---|---|---|---|
| S1 | Deterministic gate precedes every robot action | `GuardedNAO` code; `tests/test_permission_checker.py` 17 tests | **supported (implementation)** |
| S2 | Individual refusal blocks named prompts and directed gaze but not general summaries | Gate 1 test `test_refusal_blocks_directed_gaze_but_not_summary`; simulation pilot 5/5 | **supported (implementation + simulation), not user-validated** |
| S3 | Public event stream contains no member identifiers | `sanitize_public` + Gate 1 leak test | **supported (implementation), not user-validated** |
| S4 | Challenge pauses, revocation stops current/queued, restore requires unanimity | 23 unit/e2e tests | **supported (implementation)** |
| S5 | The LLM never decides whether the robot acts | `facilitator_agent.py`: LLM drafts wording only; gate decides | **supported (architecture)** |
| S6 | AttentiveSupport decision logic is reproducible with a local LLM | Local Ling-3.0-tiny: 5/6 scenarios; oracle 6/6 | **supported (logic-level reproduction)** |
| S7 | The replication generalises to real NAO 6 hardware | qiBullet model is v5-era, real robot untested | **needs evidence — do not claim** |
| S8 | Simulated pilot predicts real-robot behavior | Only fallback-mode pilot run; no real NAOqi call | **needs evidence — do not claim** |
| S9 | Refusal attempts are respected at 100% | Code enforces it (23 tests), but `simulated_results.csv` has refusal_respected_rate mean 0.963 / min 0.932 — the *simulated data* are inconsistent with the code. Real event logs must show 100%; if not, investigate. | **code supported, simulated data inconsistent — verify with real logs** |

## Claims that are explicitly forbidden (prior art found 2026-12-11)

| Claim | Why forbidden | Use instead |
|---|---|---|
| "First robot host of a murder-mystery game" | POIROT (arXiv:2603.08136, 2026): custom robot GM, 6-player murder mystery, N=67, VAD/ASR/LLM/TTS, 95–100 min | Cite POIROT and differentiate by **dependent variable** (authority/freedom vs immersion) |
| "First to use a small trigger + large generator in HRI" | TGL proactive agents (arXiv:2605.30152, 2026) uses a 220 MiB sentinel + LLM generator; FrugalGPT/RouteLLM/HybridLLM establish routing | Describe as engineering choice, cite as precedent |
| "Novel jubensha task" | ACL Findings 2024 has 1,115-script Jubensha dataset | Our contribution is the three matched scripts + authority protocol, not jubensha itself |

## Claims requiring the real study (currently forbidden in paper)

| # | Claim | What would support it |
|---|---|---|
| E1 | RFA increases freedom to disagree/refuse | private freedom ratings + refusal attempts respected (main study) |
| E2 | RFA reduces unwanted public exposure | unwanted naming/gaze counts + discomfort + bystander test |
| E3 | RFA preserves information consideration and decision quality | 3-level fact coding + decision score (main study) |
| E4 | Coordination costs are acceptable | TCT + turns + NASA-TLX |
| E5 | Anonymous refusal is perceived as anonymous by bystanders | bystander omission test |
| E6 | Unresolved objections are retained accurately | participant-confirmed accuracy |

## How to write safely before the study
- Abstract: describe **design + protocol + preregistered study**, not results. Our `draft-abstract-simulated-results.md` already uses `[SIM]` markers — keep them.
- Introduction: F1–F6 are safe; never F7.
- System Design: S1–S6 are safe.
- Evaluation section: label all numbers `[SIMULATED]` and include the replacement checklist.
- Discussion: frame E1–E6 as hypotheses to be tested, not findings.
