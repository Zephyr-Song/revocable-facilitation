# Deep reading · How Do We Research HRI in the Age of LLMs? (CHI '26)

> Wang, Xu, Nikolova et al. (2026). CHI '26, Barcelona. DOI 10.1145/3772318.3790920.
> PRISMA systematic review, 86 studies, open database at https://llms-hri.github.io/.
> Read 2026-12-02. Source: user-supplied PDF (28 pages).

## 1. What the paper is

A systematic review of **LLM-driven HRI** (2021–2025, ACM DL + IEEE Xplore + Nature/Science Robotics/CHB/IJSR; 904 records → 86 included). Three contributions: (1) **Sense–Interaction–Alignment framework** for how LLMs change HRI fundamentals; (2) a taxonomy over nine coding dimensions (IRR reported, Cohen's kappa for agreement); (3) 11 design challenges + an open searchable database of the 86 papers.

Relevant scope definition: the review includes **physical robots or high-fidelity simulated proxies with spatial/interactive presence** (VR/AR avatars), excludes purely disembodied chatbots, and excludes studies with no user interaction/evaluation. It explicitly treats "simulation" as one of the **Other Methods** alongside Wizard-of-Oz, case studies, co-design workshops, bodystorming, think-aloud (§6.1.6), citing one study [164] for simulations enabling safe/scalable testing.

## 2. Direct answers to our open questions

### 2.1 Simulator question (supervisor asked what other papers used)

- The review does **not** name any NAO simulator. It lists NAO as one of the humanoid platforms in the corpus [32, 48, 127, 182] and Pepper more frequently [12, 47, 49, 53, 63, 69, 124, 140, 141, 159]; all appear in **empirical user studies**, not simulator papers.
- "Simulation" appears only as a **complementary method** (§6.1.6), not a primary HRI evaluation strategy. The six primary methods are: laboratory experiment, field deployment, interview, questionnaire, technical evaluation, other (WoZ/case study/simulation/co-design/bodystorming/think-aloud).
- **Implication**: our plan — simulator for logic-level pilot, real robot + users for the study — matches the review's own division of labour. We should not claim the simulated pilot as HRI evaluation.

### 2.2 Metrics — our 7 outcomes mapped to the review's taxonomy

| RFA outcome | Review's metric family | Note |
|---|---|---|
| Information consideration | Task Accuracy & Performance (§6.2.1) — "granular accuracy scores tailored to specific tasks"; error logs | Our "unique critical facts: mentioned / discussed / used" is a custom but defensible instance |
| Decision quality | Task Accuracy & Performance — task success rate + predefined evidence-based justification | Aligns exactly |
| Participation | Objective: dialogue turns / interaction duration; Subjective: user perceptual experience | "Speaking distribution + voluntary contributions" fits objective; add turn counts |
| Freedom to disagree/refuse | Subjective: **Usability** — "adjustable features that enhance transparency and control" [109] + Safety — "constraining output tokens or modifying robot behavior" [76, 73] | Best precedent in the review for our core construct |
| Unwanted public exposure | Subjective: **Safety** (perceived comfort, Godspeed) + **Cognitive Load** (NASA-TLX); Challenge-4 equitable engagement in multi-user settings | Challenge-4 is our closest theoretical anchor |
| Coordination costs | **Task Efficiency and Timing** — TCT, response latency, number of dialogue turns; **Cognitive Load** — NASA-TLX; Challenge-4 | Our "time and turns negotiating permissions" maps 1:1 |
| Unresolved objections | Task Accuracy (error logs) + Challenge-8 "semantic privacy / transparency" | Review has no exact equivalent; our construct is a genuine extension |

### 2.3 Design components — what we already have

- **Modality**: we use Voice (TTS preselected lines), Visual (shared permission display + phone controls), Motion (directed gaze), Hybrid. Review's Hybrid category explicitly includes synchronizing TTS with gaze [114, 162] — exactly our W1/W3/W4 design.
- **Morphology**: NAO is listed as humanoid platform [32, 48, 127, 182].
- **Autonomy**: our system is **Semi-Autonomy** in the review's terms (§5.3.2): human-in-the-loop via per-incident collective veto; the review says semi-autonomy is a "practical strategy to mitigate system failures... inappropriate LLM responses" and "managing social dynamics like turn-taking and gaze" [37, 54, 126] — directly supports RFA's design logic.
- **LLM role**: our LLM only drafts wording; the deterministic gate decides action. This is a deliberate answer to **Challenge-1** (reliability of LLM-driven understanding) and **Challenge-6** (balancing autonomy/human oversight).

## 3. The five challenges that position our contribution

| Review challenge | What it says | RFA's answer |
|---|---|---|
| **C4 Equitable engagement in multi-user scenarios** | "critical yet underexplored"; robots must avoid conflict/exclusion, implicit biases from human-human interaction carry over | Our whole design: private refusal + unanimous grant + individual override |
| **C6 Balancing autonomy and human oversight** | Calls for "hybrid autonomy... shared-control or Human-in-the-Loop frameworks" | Exactly our grant/challenge/revoke/restore protocol; LLM never decides action |
| **C7 Trust and overtrust** | "trust mediates delegation of authority to robots"; overtrust from anthropomorphic cues; "trust repair remains asymmetric" | Revocable authority is a *structural* trust-calibration mechanism — not just a questionnaire measure |
| **C8 Privacy / semantic surveillance** | "robots act as embodied observers in private spaces" | Refusal kept private; written contribution unattributed; no member ID in public stream |
| **C5 Morphology-aligned social intelligence** | "mismatches between fluent linguistic output and rudimentary physical behavior produce expectation gaps" | Our W3 gaze is deliberately minimal and gated — avoids over-humanization |

## 4. Honest gaps this review exposes in our current plan

1. **We have no WoZ condition.** WoZ remains "prevalent for simulating advanced dialogue capabilities and mitigating model unreliability during user studies" [6, 56, 58, 126, 144, 188]. Our study has A (no protocol) / B (grant only) / C (full RFA) but no explicitWoZ baseline. Consider adding as a pilot-only control or acknowledging the omission.
2. **No longitudinal evidence** (Challenge-10): "most empirical evidence remains limited to snapshot observations." Our 35-minute session is a snapshot; say so in limitations.
3. **Response latency not measured**: review flags LLM API latency as "critical for real-time turn-taking" [115]. Our local Ling-3.0-tiny draft latency should be logged as a technical metric — cheap to add.
4. **Inter-rater reliability**: the review reports Cohen's kappa for its coding. Our "independently coded discussions" (brief step 5) should report IRR, not just coded counts.
5. **The review excludes LBRs and purely technical work**; our simulator pilot would be out of scope for such a review — reinforces that it must be framed as engineering validation, not an HRI finding.

## 5. Use in the paper

- **Introduction / Related Work**: cite as the current methodological state of LLM-driven HRI; use C4, C6, C7, C8 to argue that authority negotiation is missing from the review's eleven challenges.
- **System Design**: cite §5.3.2 semi-autonomy and Challenge-6 as direct precedent for keeping a deterministic gate above the LLM.
- **Methods**: cite §6.1 for the six-method taxonomy; position our multi-method design (logs + coding + task scores + questionnaires + interviews) as aligned with the review's recommendation.
- **Metrics**: cite §6.2 for TCT / turns / NASA-TLX / Godspeed mapping; note our novel measures (facts consideration, unresolved objections) extend the taxonomy.
- **Limitations**: cite Challenge-10 for snapshot design; Challenge-1 for LLM reliability.

## 6. Reading notes / extraction limits

- Extracted with `workbuddy-pdf -f md` to `/tmp/pdf-hri-llm.okOE0V/content.md`; 847 lines, 12 images omitted (figures 1–12 not inspected visually — claims from figure captions only).
- All section/challenge numbers above verified against the extracted text; reference numbers [xx] are the paper's own.
