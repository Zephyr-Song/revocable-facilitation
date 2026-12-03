# Master index — all papers × dimensions

Filter by any column to find the right card. `P` = 10 CCF-A corpus; `N` = newly searched 2023–2026 papers. See `README.md` for schema and evidence rules.

## A. All papers at a glance

| ID | Year | Venue | Platform | Type | N | NAO | Key topic | Evidence |
|---|---|---|---|---|---|---|---|---|
| P01 | 2016 | CHI | NAO | qualitative | n/v | ✅ | turn-taking, gaze, conditional invitation | empirical |
| P02 | 2025 | CHI | virtual (Discord) | formative lab | 68/12 groups | ❌ | Observe–Ask–Intervene, ask before intervening | empirical |
| P03 | 2024 | CSCW | virtual (WhatsApp) | formative | [see card] | ❌ | anonymity, dissent, privacy vs group | empirical |
| P04 | 2020 | CSCW | various | review | n/a | partial | roles of robots in groups | review |
| P05 | 2026 | UIST | NAO | elicitation | [see card] | ✅ | robot-initiated touch, design space | empirical |
| P06 | 2026 | UIST | MR agent | system study | [see card] | ❌ | proactive group conversation | empirical |
| P07 | 2026 | CHI | mobile robot | lab | 32/16 pairs | ❌ | MirrorBot, withdrawal/consent/alternatives | empirical |
| P08 | 2024 | CSCW | virtual delegate | focus groups + WoZ | 24 + 39 | ❌ | delegation, accountability, reputation | empirical |
| P09 | 2022 | CHI | NAO | lab | [see card] | ✅ | embodied reasoning, bounded benefits | empirical |
| P10 | 2026 | CHI | NAO | 4×2 mixed | 60 | ✅ | affective/cognitive feedback as controlled variable | empirical |

`n/v` = not verified in the source reading report; `[see card]` = exact number in the card. Never quote an unverified number.

| ID | Year | Venue | Platform | Type | N | NAO | Key topic | Evidence |
|---|---|---|---|---|---|---|---|---|
| N01 | 2026 | THRI | various | **scoping review** | 108 papers | partial | authority static, ownership/intent understudied, unintended effects | review |
| N02 | 2026 | DIS | virtual video | vignette | 225 | ❌ | robot ownership changes perceived power/cohesion | empirical |
| N03 | 2026 | CHI | various | **systematic review** | 86 papers | partial | 11 challenges, no revocable authority; simulation = complementary | review |
| N04 | 2026 | HRI | simulated agent | benchmark | 54 vignette | ❌ | robots refusing *unsafe commands* (opposite direction) | benchmark |
| N05 | 2026 | HRI | mobile mirrors | lab | 32 | ❌ | mediated mutual gaze, shallow shared attention | empirical |
| N06 | 2026 | HRI | various | **scoping review** | — | ❌ | bystander information privacy, Contextual Integrity | review |
| N07 | 2026 | HRI-C | Pepper | qualitative | 24/6 groups | ❌ | competence-agency paradox in deliberation | empirical |
| N08 | 2023 | HRI | conversational agent | position | n/a | ❌ | hiding identity of turn-signalers | conceptual |
| N09 | 2024 | RO-MAN | robot moderator | ML on data | dataset | ✅? | acoustic-only topic-transition prediction | empirical |
| N10 | 2024 | IROS | simulated robot | simulation | 6 scenarios | ❌ | attentive support: when to assist vs stay silent | empirical (sim) |

## B. Fast lookup by question

**"Who says robots influence groups?"** → P04, N01 (scoping review, 108 papers).
**"Who asked users before intervening?"** → P02 (OAI, ask preferred even under perfect inference).
**"Who studied authority/delegation?"** → P08 (delegation → accountability), N01 (authority as static context), N02 (ownership framing).
**"Who studied individual refusal of robot attention?"** → **none in corpus**; closest: P02 (ask), N08 (anonymous signalling), N04 (opposite direction).
**"Who studied gaze as public attention?"** → P01 (NAO bodily listening), N05 (mediated gaze), [Shinohara 2025 in N03 discussion].
**"Who supplies timing triggers?"** → N09 (acoustic topic change), P01 (TRP), N10 (silent/assist policy).
**"Who supplies the NAO experiment method?"** → P10 (4×2, N=60, manipulation check), P01 (EMCA transcription), P05 (elicitation).
**"Why simulation is OK for logic but not for HRI claims?"** → N03 §6.1.6, N10 (custom Bullet sim), our `knowledge-base/methods/study-designs.md` D7.

## C. Evidence-strength ladder
1. **Reviews** (N01, N03, N06, P04): safe for "the field has/has not done X" claims. Not for effects.
2. **Empirical with NAO** (P01, P05, P09, P10): safe for "in this NAO study, X happened".
3. **Empirical without NAO** (P02, P03, P07, P08, N02, N05, N07): safe for mechanism claims but cannot support embodied-attention arguments.
4. **Conceptual / benchmark / simulation** (N04, N08, N10): safe for design vocabulary only.

## D. Citation-name map (avoid the supervisor-brief conflation)
- "Weisswange et al. 2026 **review**" = **N01**, THRI 15(2), DOI 10.1145/3777455. The scoping review.
- "Pham et al. 2026 DIS ownership study" = **N02**, DOI 10.1145/3800645.3812876. **Not a review.** Both authors include Weisswange; do not merge them.
- "AttentiveSupport" = **N10** (IROS 2024) + our local reproduction note `01-reading/06-...`.
