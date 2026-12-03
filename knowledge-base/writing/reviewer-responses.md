# Anticipated reviewer objections → evidence-based answers

Each answer cites specific cards from the knowledge base. Never answer with assertion alone.

## R1 · "Is this just Observe–Ask–Intervene with a robot body?"
**Answer**: OAI (P02) asks *per incident* and the ask is a design-time choice; the group cannot revoke it, and there is no individual veto. RFA makes authority a runtime right (grant → challenge → revoke → restore) and adds a private individual override of named prompts and directed gaze. Delegation work (P08) shows authority from delegation creates accountability risk — which is why restoration requires unanimity rather than automatic resumption. Only the *motivation* ("ask before intervening") is shared.

## R2 · "Why does each individual need to refuse privately? Why not just say no?"
**Answer**: Agarwal et al. (P03) show anonymity is what makes dissent socially affordable, and surface a privacy-vs-group-dynamics tension; Niinivaara et al. (N08) hide signaler identity so signals can be expressed without social cost; Shinohara et al. (N05 discussion) show gaze raises public self-awareness. A public refusal creates exactly the exposure the mechanism is meant to prevent. Our design therefore logs refusal privately only and shows an unaffected robot behaviour to the group.

## R3 · "A screen agent could do this without a robot."
**Answer**: Pelikan & Broth (P01) show that listening is displayed *bodily* and that head orientation is the resource by which turn transitions are projected; Kim et al. (P10) show embodied behaviour has measurable effects that must be controlled. The intervention being refused in RFA includes directed gaze (W3), which a screen agent cannot allocate in the same way. Our scope is deliberately restricted to TTS + head yaw (hardware card), so the embodiment claim is narrow and testable.

## R4 · "Where are the results? The paper reports simulated data."
**Answer**: The current draft is explicitly a pipeline rehearsal with every number marked `[SIM]`. The study is preregistered (`04-experiment/preregistration-v1.md`) with frozen hypotheses, primary measures, non-inferiority margin (0.5 SD), Holm correction, and IRR procedure. No effect claim is made. This is honest scaffolding, not a finding.

## R5 · "Did you actually run the robot?"
**Answer**: No — state this plainly. The system has been validated with 23 unit/e2e tests and a 5/5 logic-level simulation pilot (`simulation_pilot.py`, fallback mode). qiBullet installation is blocked in the authoring sandbox and the physical NAO 6 (H25600) has not been connected; the preregistration reserves all embodiment claims for the real-robot study. See `knowledge-base/hardware/nao6.md` and `hardware` constraints. Never imply otherwise.

## R6 · "Isn't the simulator model the wrong NAO version?"
**Answer**: Yes — qiBullet ships v5-era meshes while the study robot is NAO 6. Joint names (`HeadYaw`, `HeadPitch`) and TTS strings are version-independent at the API level, so the logic pilot is valid; we make no claim about physical fidelity, walking, or manipulation (excluded by the behaviour whitelist). This is disclosed in `04-experiment/simulator-selection.md`.

## R7 · "How do you know the field hasn't done this?"
**Answer**: We searched ACM DL abstracts, arXiv, Google Scholar snippets and open preprints; two independent 2026 reviews (N01: 108 papers; N03: 86 papers) name the constituent problems as open but describe authority as static/per-incident; the closest designs (P02, P08, N08) implement only one component each. The paper says "to our knowledge" and "no study in our searched corpus", never "nobody has". A final full-text ACM DL/IEEE Xplore check is registered as a pre-submission task.

## R8 · "Coordination cost might eliminate the benefit."
**Answer**: That is H3a, a preregistered confirmatory hypothesis, not an afterthought. We measure negotiation time, turns, and NASA-TLX as a *primary* outcome. If cost is high, the paper reports a trade-off rather than hiding it — the review (N01) specifically calls for work on second-order effects, and OAI (P02) found engagement decays with repeated asking. A negative result here is informative.

## R9 · "How do you code discussions, and is it reliable?"
**Answer**: Three-pass scheme (critical facts / participation events / authority events) in `knowledge-base/methods/coding-schemes.md`; two blind coders, ≥20% double-coded, Cohen's κ reported per category, κ<0.70 triggers recoding. Wang et al. (N03) report their own κ values; we follow the same discipline.

## R10 · "Why 3-person groups and a 35-minute session?"
**Answer**: Three-person groups match the task materials and the group-HRI precedent (Hadjiantonis N09 uses 3-person discussions; OAI P02 uses 4–7). 35 minutes follows our protocol and is disclosed as a snapshot design — Wang et al. (N03, Challenge-10) note the field's lack of longitudinal evidence, which we list as a limitation rather than claiming generalization over time.
