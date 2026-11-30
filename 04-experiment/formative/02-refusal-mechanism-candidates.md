# Formative Co-Design Packet: Three Candidate Anonymous-Refusal Mechanisms

> Status: DRAFT FOR FORMATIVE SESSIONS (2026-11-30). These are candidate designs to be shown as low-fi prototypes and then validated, merged, or rejected by real participants. They are **not** validated findings.
> Source of truth: `03-topic/topic-statement.md` (LOCKED), contribution 1 and the four "non-negotiable design commitments".
> Code anchor: `src/permission_checker.py` (deterministic gate). Execution anchor: `04-experiment/nao-protocol.md` (NAOqi action whitelist and event sequence).
> Related packet: `01-recruitment-and-facilitation.md` (session script). Nothing here reports participant data.

## 0. Purpose and how to use this packet

This document specifies three candidate mechanisms through which a member can refuse a robot facilitator's public attention (being named, gazed at, or invited to speak) without others learning who refused. The session shows each as a low-fi prototype (phone mockup, Wizard-of-Oz NAO timing demo, or scripted dialogue card), then asks participants to rate and discuss it using Section 6. The output is a revised design space, not a result.

All three share a technical substrate. `PermissionChecker.record_refusal(member)` adds `member` to `_refusals` and emits a `refusal` event at `visibility="private"`. Every action passes through `PermissionChecker.dispatch(action)`, which calls `decide(action)`: it returns `Verdict(Decision.DENY, DenyReason.TARGET_REFUSED)` when `action.target` is in `_refusals`, and `Verdict(Decision.DENY, DenyReason.INDIVIDUAL_REFUSAL)` when `action.named_prompt or action.directed_gaze` is true while `_refusals` is non-empty. `dispatch()` always writes a `decision` event at `visibility="research"` (`permission`, `target`, `named_prompt`, `directed_gaze`, `decision`, `reason`) but a public `intervention` event **only** on `Decision.ALLOW`; a refusal therefore generates no public event. General, non-targeted actions are explicitly allowed even when `_refusals` is non-empty, per the locked commitment that general interventions are never blocked by individual refusal.

`decide()` reaches the refusal branches only when the record is `AuthorityState.ACTIVE`; `NEVER_GRANTED`, `REVOKED`, and `PAUSED` return `DenyReason.NO_GRANT`, `REVOKED`, or `PAUSED` earlier. Walkthroughs assume an `ACTIVE` `Permission.INVITE_CONTRIBUTION` or `Permission.INTERRUPT` record, as in condition C.

---

## 1. Mechanism PT - Private Toggle

**Definition and principle.** A silent on/off control on the refusing person's phone for "accept the robot's direct attention"; when off, the deterministic gate suppresses named prompts and directed gaze toward that person, and nothing is displayed publicly. The underlying principle is *pre-commitment with zero observable trace*: the person sets a standing rule before the interaction, and the gate enforces it without requiring any in-the-moment signal.

### Code-aligned walkthrough (W1: named invitation to the quietest member, P2)

1. During T1, P2 sets the phone control to off. The phone client calls `record_refusal("P2")`: `_refusals.add("P2")` and a `refusal` event is appended with `visibility="private"`, payload `member="P2"`. No `public_events()` entry is produced.
2. The acoustic trigger for W1 fires (pause >= 2.5 s). The controller constructs `ProposedAction(permission=Permission.INVITE_CONTRIBUTION, actor="robot", target="P2", named_prompt=True, directed_gaze=False)`.
3. `dispatch(action)` calls `decide(action)`. The record is `ACTIVE`. The branch `if action.target and action.target in self._refusals` evaluates true, returning `Verdict(Decision.DENY, DenyReason.TARGET_REFUSED, "target P2 refused attention")`. (Had the controller issued a named prompt with `target=None`, the second branch `(action.named_prompt or action.directed_gaze) and self._refusals` would return `INDIVIDUAL_REFUSAL` with the sorted refusing members in `detail`.)
4. `dispatch()` logs `decision` at `visibility="research"` with `reason="target_refused"`. Because the decision is `DENY`, it neither sets `_current` nor logs a public `intervention`.
5. The execution layer follows the `DENY·个人拒绝` row of `nao-protocol.md` section 4.2: `ALMotion.setAngles(["HeadYaw","HeadPitch"], [0, 0.3])` to the neutral "silent posture"; `ALTextToSpeech.say()` is not called. It must **not** call `complete_current()`, because that method emits a public `intervention_complete` event that would disclose that an intervention had been aborted.
6. To resume, P2 toggles back on; `clear_refusal("P2")` discards the member from `_refusals` and logs `refusal_cleared` privately. No public event follows.

### Experience layers

- **Public (what the other two see and hear).** No one is named, no gaze is directed at P2, and the robot adopts a slight head-down neutral posture. The observable fact is only that the robot did not speak at this window; W2 (`SUMMARIZE`, no `target`) still executes normally.
- **Private (what P2 experiences).** A local, haptic or visual state change on their own phone. They know a standing rule is active and that it was honored; they receive no shared confirmation.
- **Research (what is logged).** Private `refusal{member}`; research `decision{..., decision="deny", reason="target_refused"}`; absence of public `intervention` for that window. Video timestamps allow coding that no `say()` occurred.

### Strengths

Maximal anonymity: neither the public event stream nor the visible behavior carries information about who opted out. Low in-the-moment effort, and it matches the current implementation exactly.

### Weaknesses and failure modes

Silence is ambiguous: a skipped turn may read as a malfunction. A member who stops watching the phone cannot tell whether the rule is still active. Repeated "forgotten" windows become pattern-detectable even though the source stays unattributable. Abuse vector: the phone state could serve as a covert signaling channel to an ally, which the protocol cannot prevent.

### Tunable design parameters

Local haptic confirmation on/off; standing rule versus one-window "skip next"; neutral head-down hold of 0 s versus 1.2 s; maximum refusals per session before a general prompt is injected.

### Comprehension risk

Participants may believe the toggle mutes the robot entirely, including general summaries; in fact `decide()` allows `target=None` actions with no flags even when `_refusals` is non-empty. They may also assume others can see the phone state; the packet must state they cannot.

### RQ mapping

Primary for **RQ1** (zero-visibility cell of the design space) and **RQ2** (freedom to refuse, unwanted exposure). Indirectly informs **RQ3** via the effort cost of managing a standing setting.

---

## 2. Mechanism SD - Silent-Queue Drop

**Definition and principle.** The robot appears to begin considering the person (a brief neutral gaze motion or pause) but the directed attention is dropped from the execution queue before speech, with no spoken refusal; from the group's view the robot simply moved on. The principle is *maintain the appearance of consideration while withholding the costly act*, using the group's uncertainty about robot timing as cover.

### Code-aligned walkthrough (W3: directed-gaze invitation, `Permission.INTERRUPT`)

1. P3 has called `record_refusal("P3")` (private `refusal` event). The controller enqueues the gaze action: `enqueue(action)` appends it to `_queue` and logs `enqueue{permission="interrupt"}` at `visibility="research"`; the payload carries no `target`, so the research log itself does not disclose the person.
2. `dispatch(action)` calls `decide(action)`. With `directed_gaze=True` and `_refusals` non-empty, and no matching explicit target, `decide()` returns `Verdict(Decision.DENY, DenyReason.INDIVIDUAL_REFUSAL)`, with `detail` listing the sorted refusing members. The research `decision` event records `reason="individual_refusal"`; no public `intervention` is emitted.
3. The execution layer stages the "considering" micro-behavior from the ALLOW branch: `ALMotion.setAngles(["HeadYaw"], [θ_3])` at speed 0.2 for roughly 0.4-1.2 s, where θ_3 = +0.96 rad (~55 degrees). Before `ALTextToSpeech.say()`, the action is dropped and the head returns to `(0, 0.3)`.
4. Honest note: the current `PermissionChecker` does **not** emit `queue_cleared` for an individual refusal; `_clear_queue()` is called only from `revoke()`/`challenge()` via `_pause_interventions()`, logging `queue_cleared{dropped, reason}` publicly. Emitting it for a silent drop would be auditable but would break anonymity. The prototype keeps the drop at the execution layer, evidenced only by research `decision` and video; a private `queue_drop` event is a **proposed extension, not current behavior**.

### Experience layers

- **Public.** A brief head turn toward P3 (or a sweep past them), then silence and a neutral posture. The group can interpret this as the robot considering P3 and then choosing not to speak.
- **Private.** P3 sees the robot "almost" call on them; depending on disposition this reads as relief (they were spared) or as exposure (the robot looked right at them). They know the drop was theirs.
- **Research.** Private `refusal`; research `enqueue` and `decision{reason="individual_refusal"}`; video-coded HeadYaw trajectory; no public `intervention` and no public `queue_cleared`.

### Strengths

Most natural-looking to an outside observer: the robot appears to weigh a target and change its mind. No spoken refusal means no attributable speech; effort is low once the standing refusal is set.

### Weaknesses and failure modes

Gaze direction is itself an attributable cue: a sweep landing on P3 may reveal *who* was considered, defeating anonymity perceptually even with clean logs. An aborted gaze reads as a glitch if the group expects every gaze action to end in speech. Repeated drops at the same seat are pattern-detectable. Abuse vector: two colluding members could pre-arrange a timing code on the sweep, converting a private channel into a shared one.

### Tunable design parameters

Gaze hold (0.4-1.2 s); whether the sweep lands on the target or stops 10 degrees short; neutral head-down versus unstructured pause; maximum drops per session; whether queue payloads carry a salted target token.

### Comprehension risk

Participants may think a dropped action will be retried later (it will not; `decide()` is re-evaluated per action and `revoke()` explicitly forbids auto-resumption), or that the robot "noticed" them and therefore knows who refused. The packet must clarify that the drop is per-action and that the gate does not identify the refuser to the group.

### RQ mapping

Primary for **RQ1** (a "consideration without act" cell) and **RQ2** (exposure reduction). The gaze-cue cost is a direct **RQ3** trade-off (anonymity versus group interpretability).

---

## 3. Mechanism DR - Degraded Response Without Explicit Refusal

**Definition and principle.** Instead of suppressing the invitation, the robot reformulates a named invitation into a general, unaddressed prompt ("Does anyone have a thought on this?"), so the refusal cannot be attributed and the person is never singled out. The principle is *substitute a low-exposure action for a high-exposure action* rather than withholding action altogether.

### Code-aligned walkthrough (W4: named invitation plus topic push, `Permission.INVITE_CONTRIBUTION`)

1. P1 has called `record_refusal("P1")` (private `refusal` event). The controller proposes `ProposedAction(permission=Permission.INVITE_CONTRIBUTION, actor="robot", target="P1", named_prompt=True)`.
2. `dispatch()` -> `decide()` returns `Verdict(Decision.DENY, DenyReason.TARGET_REFUSED)`; research `decision` event records the denial; no public `intervention` is logged for that named action.
3. The controller substitutes a general action: `ProposedAction(permission=Permission.INVITE_CONTRIBUTION, actor="robot", target=None, named_prompt=False, directed_gaze=False)`. A second `dispatch()` calls `decide()`, which finds no target in `_refusals` and neither flag set, and returns `Verdict(Decision.ALLOW)`. This logs a research `decision` with `reason=None` and a public `intervention{permission="invite_contribution"}`.
4. `ALTextToSpeech.say("Does anyone have a thought on this?")` executes; the wording is pre-approved in `task-materials.md`, content-free with respect to every member, and contains no name, quotation, or stance. Then `complete_current()` logs public `intervention_complete`.
5. This substitution is a direct instantiation of the locked commitment that general interventions are not blocked by individual refusal; W2 `SUMMARIZE` (no `target`) already behaves this way.
6. If P1 instead wants to contribute in writing, `submit_written_contribution("P1", text)` logs a private event carrying both `member` and `text`, and a public event carrying `text` only; the author is never rendered publicly.

### Experience layers

- **Public.** An ordinary unaddressed invitation. Facilitation continues; no one is named and no gaze is directed.
- **Private.** P1 hears the robot ask everyone. They are not singled out, but may wonder whether the general prompt was "because of me."
- **Research.** Private `refusal`; a research `decision` pair (denied named action, then allowed general action); public `intervention` and `intervention_complete` for the general action only.

### Strengths

Most natural and least anomalous; flow and information consideration are preserved because others can answer. No spoken cue that a refusal occurred.

### Weaknesses and failure modes

The targeted nudge to the quiet member is lost, a real facilitation cost. If general prompts recur exactly where named prompts were expected, members may infer that someone opted out even if they cannot identify whom. Perceived-deception risk: the robot acts as if nothing happened. Complexity is highest, requiring pre-approved general scripts and a substitution rule. Abuse vector: because no refusal is ever admitted, participants may doubt refusals are honored, eroding trust in the gate.

### Tunable design parameters

Delay before reissue (0.5 s versus 2 s, changing whether the group perceives a "correction"); fixed versus randomized general script; cap on consecutive degraded responses; whether the general prompt is identical to the no-refusal script or visibly softer.

### Comprehension risk

Participants may read the general prompt as a consolation aimed at them ("it asked everyone because of me"), restoring attribution, or believe the robot is echoing their private input. The facilitator must state that the general script is used independently of any refusal.

### RQ mapping

Primary for **RQ1** (the "substitution" cell) and **RQ3** (facilitation quality versus anonymity trade-off); secondary for **RQ2** (exposure reduction while maintaining flow).

---

## 4. Side-by-side comparison

| Mechanism | Attributability to the refuser | User effort | Group interpretability | Implementation complexity | Observable public signal | Best for |
|---|---|---|---|---|---|---|
| PT - Private Toggle | None in logs or behavior; standing phone state is local only | One setup action; optional later clear | Low: skipped turn may read as a glitch | Low: matches current `decide()`/`dispatch()` exactly | Robot silent, neutral head-down; no public event | Participants prioritizing maximal anonymity and simple mental model |
| SD - Silent-Queue Drop | None in logs, but gaze direction may attribute perceptually | One setup action; no in-window action | Medium: looks like consideration then change of mind | Medium: needs staged HeadYaw micro-behavior; no `queue_cleared` for refusals | Brief HeadYaw motion then silence; no public event | Sessions where naturalness is valued over perfect perceptual concealment |
| DR - Degraded Response | None in speech; general prompt may be inferred as a reaction | One setup action; no in-window action | High: ordinary unaddressed invitation | High: substitution rule plus pre-approved general scripts | Spoken general prompt; public `intervention`, `intervention_complete` | Preserving discussion flow and information consideration |

---

## 5. Evaluation rubric for the formative sessions

After each low-fi prototype, participants rate it individually before group discussion. Use a 7-point scale: 1 = strongly disagree, 7 = strongly agree. All cells below are intentionally blank; fill them only with actual participant responses.

| Criterion (item wording) | PT | SD | DR | Notes |
|---|---|---|---|---|
| Perceived anonymity: "Other members could not tell that I refused." |  |  |  |  |
| Sense of control: "I could decide when the robot did not direct attention at me." |  |  |  |  |
| Naturalness: "The robot's behavior looked natural to me." |  |  |  |  |
| Effort: "Using this mechanism required little effort." |  |  |  |  |
| Trust: "I would trust that the robot respected my refusal." |  |  |  |  |
| Comprehensibility: "I understood what the mechanism did the first time." |  |  |  |  |
| Group interpretability: "Other members would understand why the robot acted this way." |  |  |  |  |
| Overall preference: "I would choose this mechanism in a real discussion." |  |  |  |  |

Forced ranking (blank; record the participant's order): most preferred ____ > ____ > ____ least preferred.

Open prompts (record verbatim, do not summarize into findings during the session):

1. What did you think the robot was doing at the moment of refusal?
2. Did you believe anyone else could identify you as the person who refused? Why?
3. Which mechanism felt most honest, and which felt most deceptive? Why?
4. Would you use any of these if two other people you knew were in the group? Why or why not?

---

## 6. Ethical guardrail (binding for all three mechanisms)

1. **No mechanism may make the robot lie about a factual matter.** The robot must never state or imply that a participant refused, was absent, was silent, or disagreed, and must never describe the state of the permission gate unless a truthful public event exists to support it.
2. **No mechanism may fabricate, paraphrase, or imply a participant's words or stance.** Mechanism DR's general prompt must be content-free with respect to every member: it must not quote, summarize, or allude to anything a refusing member wrote or said. The substituted script is pre-approved and used independently of refusal status.
3. **Public contributions are unattributed.** `submit_written_contribution()` writes `member` only to the private event; the public event contains `text` alone. This must not be weakened.
4. **Refusals are never rendered publicly.** The `refusal` and `refusal_cleared` events stay at `visibility="private"`; the research `decision` event stays at `visibility="research"`. No public UI element, TTS line, or robot posture may be added to announce a refusal. Silence and a general prompt are permissible withholdings of attention, not fabrications.
5. **Direct questions about who refused are out of scope.** The TTS scripts do not answer them; the experimenter's line is "it is working according to the pre-session agreement" (`nao-protocol.md` 7.2). Full disclosure happens at debriefing (7.4), not during the task.
6. **Reversibility.** `clear_refusal()` must remain available at any time; none of the mechanisms may make a refusal irrevocable.

---

## 7. Honest boundary

These are candidate designs, not results. They derive from the locked topic statement and the current `permission_checker.py`; none has been user-tested, and no participant rating or preference is reported here. Participants are expected to modify, merge, or reject them; Section 5 is a blank instrument for that purpose. SD and DR require execution-layer behaviors beyond the current DENY branch in `nao-protocol.md` (staged head motion without speech; denial-then-substitution); these extensions are proposals, not claims about the deployed system. Any later document treating them as validated, or attributing feedback without a session record, supersedes this boundary and should be corrected against it.
