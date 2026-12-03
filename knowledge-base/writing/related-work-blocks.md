# Reusable related-work paragraphs (English, draft)

Each block is a starting point: adapt tense/citations to the final venue. Every claim maps to a card and an entry in `claims-ledger.md`.

## Block 1 — Robot facilitation and its unresolved questions (F1–F3)
> Robots are increasingly positioned as facilitators of human groups, with evidence that they can shape participation, coordination, and decision outcomes (Weisswange et al., 2026). A recent scoping review of 108 publications and 85 distinct application targets consolidates these effects but notes that questions of ownership and intent remain "an important yet understudied consideration", and that unintended social effects — including conformity pressure, exclusion, and the amplification of human bias — are only beginning to be examined. This motivates treating a facilitator's authority not as a fixed property of the system but as a relationship that group members may negotiate.

*Sources*: card N01 (Weisswange THRI review), F1–F3. Safe to use as-is.

## Block 2 — The missing runtime protocol (F4, F5)
> Prior approaches locate intervention authority either in the design: designer-fixed policies that decide when to assist or remain silent (Tanneberg et al., 2024), or in a per-incident consultation step: the Observe–Ask–Intervene framework, in which users consistently preferred being asked before an agent acted on their behaviour (Houtti et al., 2025). Delegation research further shows that authority granted to an embodied delegate entails accountability and social risk (Leong et al., 2024). None of these designs makes authority a runtime right that a group can grant, challenge, modify, and revoke while an intervention is pending, nor do the eleven challenges identified in a recent systematic review of LLM-driven HRI include revocable authority as a design problem (Wang et al., 2026).

*Sources*: cards for AttentiveSupport, Houtti, Leong, Wang; F4–F5. Add "to our knowledge" before the novelty sentence until final full-text check.

## Block 3 — Individual attention as a protected resource (adjacent work)
> A parallel line of work treats visibility as a social cost. Research on bystander privacy shows that people affected by robots in shared spaces are not necessarily the robot's direct users, and that the agentic qualities of robots complicate conventional information-boundary models (Dietrich et al., 2026). Gaze studies show that a robot's looking behaviour raises perceived agency and public self-awareness (Shinohara et al., 2025), while ethnomethodological work on NAO demonstrates that head orientation is how a robot displays that it is listening and projects the next turn (Pelikan & Broth, 2016). Designs have also begun to hide the identity of individuals who signal discomfort in meetings (Niinivaara et al., 2023). What remains untested is whether an individual can continuously opt out of being named or looked at by a facilitator without that opt-out becoming visible to the group.

*Sources*: Dietrich, Shinohara, Pelikan, Niinivaara cards. Note: describe as "unasked", not "nobody has ever studied".

## Block 4 — Why a deterministic gate (S5, F6)
> LLM-based systems have been proposed for deciding when a robot should intervene, but the reliability of LLM-driven understanding remains a first-order challenge in HRI (Wang et al., 2026). Our architecture separates the two functions: a language model drafts wording only, while a deterministic permission checker evaluates every proposed action against the current authority state before any speech or motion is issued. This separation follows the field's call for hybrid autonomy and human-in-the-loop oversight, and it makes each denial auditable in the research log.

*Sources*: Wang 2026 Challenge-1/6; our `facilitator_agent.py`; S5.

## Block 5 — Simulation framing (F6, S7/S8)
> Simulation in LLM-driven HRI is used as a complementary method for safe, scalable testing rather than as a substitute for user evaluation (Wang et al., 2026). Accordingly, our simulation pilot validates decision logic and action sequencing only; claims about participant experience are reserved for the preregistered study with the physical robot.

*Sources*: F6; must NOT include S7/S8 claims.

## Reviewer-response seeds
- **"Isn't this just OAI?"** → Block 2 + Houtti card: per-incident ask vs runtime right, plus individual veto and no automatic restoration.
- **"Why not a screen agent?"** → `hardware/nao6.md` + Pelikan/Shinohara cards: gaze is bodily; a screen cannot manipulate who is looked at.
- **"Where is the effect size?"** → current draft contains `[SIM]` results only; preregistration defines the real study; no effect claim is made.
- **"Is the simulator faithful?"** → Block 5; state the v5/v6 model mismatch openly.
