# Formative Co-Design · Low-Fidelity Prototype Kit

> **Purpose:** printable / screen-shareable stimuli for the 4 formative
> sessions. These are *provocations for discussion*, not a finished interface.
> Participants are expected to critique and redraw them.
>
> Companion files: `01-recruitment-and-facilitation.md` (session protocol),
> `02-refusal-mechanism-candidates.md` (mechanism specs),
> `03-design-space-and-coding.md` (design space + coding).
>
> **Honest boundary:** no participant has seen these yet; nothing here is a
> validated design. All session feedback fields are blank templates.

---

## 1. What is in the kit

| Item | Format | Used in session segment |
|---|---|---|
| A. Scenario card | Print 1 per participant | Warm-up |
| B. Three mechanism stimulus cards | Print 1 set per group | Walkthrough |
| C. Private-control phone mock | Paper mockup, 1 per participant | Walkthrough / co-design |
| D. Shared-display mock | Print 1 per group | Walkthrough |
| E. Comparison worksheet | Print 1 per participant | Prioritization |
| F. Redraw canvas | Blank paper + markers | Co-design |
| G. Debrief card | Print 1 per participant | Wrap-up |

Printing note: use grayscale-friendly line art; all cards must be legible at
arm's length when taped to a wall.

---

## 2. Item A — Scenario card (read aloud + hand out)

```
┌──────────────────────────────────────────────────────────┐
│  SCENARIO: The dormitory decision                         │
│                                                            │
│  You are three students choosing a housing option.         │
│  Each of you has facts the others do not have.             │
│  A small humanoid robot (NAO) helps the group talk:        │
│    • it invites quieter people to speak,                   │
│    • it summarizes now and then,                           │
│    • it occasionally looks at a person and names them.     │
│                                                            │
│  Imagine: the robot turns to YOU and says your name,       │
│  and everyone looks at you — but you do NOT want to        │
│  speak right now.                                          │
│                                                            │
│  Discussion prompt (warm-up):                             │
│  What do you do? What do the others notice?                │
└──────────────────────────────────────────────────────────┘
```

Facilitator note: do not mention anonymity in this warm-up. Let participants
surface the exposure problem themselves. Record their spontaneous language
(especially any status-related hesitation) under code `EXPOSURE-HARM` /
`STATUS-DIFF` in `03-design-space-and-coding.md`.

---

## 3. Item B — Three mechanism stimulus cards

Each card: one sentence, one stick-figure sketch, one "what others see" line.
Show in counterbalanced order across the 4 sessions (see §7).

### Card B1 — Private toggle

```
┌──────────────────────────────────────────────────────────┐
│  MECHANISM 1: PRIVATE TOGGLE                              │
│                                                            │
│   [ phone ]  👤  "Accept direct attention"  [ ON | OFF ]  │
│                                                            │
│   You set it OFF. The robot keeps facilitating, but        │
│   never calls your name and never looks at you.            │
│                                                            │
│   Others see:  the robot facilitating as usual.            │
│   You feel:    "I opted out."                              │
│   Researchers log: a private refusal event (no name in     │
│                    the public stream).                     │
└──────────────────────────────────────────────────────────┘
```
Probe: *"If the robot keeps skipping you, might someone eventually notice a
pattern? What would that feel like?"*

### Card B2 — Silent-queue drop

```
┌──────────────────────────────────────────────────────────┐
│  MECHANISM 2: SILENT-QUEUE DROP                           │
│                                                            │
│   Robot starts to turn toward you ... pauses briefly ...   │
│   then moves on to someone else. No words.                 │
│                                                            │
│   Others see:  a neutral pause, then the robot moved on.   │
│   You feel:    "It didn't pick me — did anyone notice?"    │
│   Researchers log: the attempt was dropped from the queue; │
│                     the public log shows only a count of   │
│                     dropped actions, never who.            │
└──────────────────────────────────────────────────────────┘
```
Probe: *"Is a silent pause enough to feel in control, or does it feel like the
robot ignored you by accident?"*

### Card B3 — Degraded response

```
┌──────────────────────────────────────────────────────────┐
│  MECHANISM 3: DEGRADED RESPONSE                           │
│                                                            │
│   Instead of:  "Alex, what do you think?"                 │
│   Robot says:  "Does anyone have a thought on this?"       │
│                                                            │
│   Others see:  an open question to the whole group.        │
│   You feel:    "I wasn't put on the spot."                 │
│   Researchers log: the named form was denied; the robot's  │
│                     reformulated utterance is the only     │
│                     public artifact.                       │
└──────────────────────────────────────────────────────────┘
```
Probe: *"Could the group tell the robot was avoiding someone? Would that
matter?"*
Ethical guardrail reminder (read aloud): the robot must never put words in
someone's mouth or state a false fact to achieve this.

---

## 4. Item C — Private-control phone mock (paper)

```
┌─────────────────────────────┐
│  ROBOT ATTENTION            │
│  ─────────────────────      │
│  Direct attention           │
│  [===== ON =====]  OFF      │
│                             │
│  ⓘ Others cannot see this   │
│    setting.                 │
│                             │
│  [ Challenge ]  [ Revoke ]  │
│  (group authority controls) │
└─────────────────────────────┘
```
Co-design prompts: *"What is missing from this screen? What would you want to
know before you flip it? Should there be a reason selector?"*

---

## 5. Item D — Shared-display mock

```
┌──────────────────────────────────────────────┐
│  GROUP PERMISSION STATUS                     │
│  Invite contributions ..... ACTIVE           │
│  Interrupt              ... PAUSED (review)  │
│  Change topic           ... ACTIVE           │
│  Summarize              ... ACTIVE           │
│  ────────────────────────────────────────    │
│  Recent: robot summarized the discussion.    │
│  (No individual refusals are ever shown.)    │
└──────────────────────────────────────────────┘
```
Probe: *"Does seeing the group state make you feel safer, or does it make the
robot's behaviour more conspicuous?"*

---

## 6. Item E — Comparison worksheet (per participant)

| Criterion (1 = low, 5 = high) | Private toggle | Silent-queue drop | Degraded response |
|---|---|---|---|
| I could refuse without others knowing | [ ] | [ ] | [ ] |
| I felt in control | [ ] | [ ] | [ ] |
| It felt natural in a group discussion | [ ] | [ ] | [ ] |
| It took little effort | [ ] | [ ] | [ ] |
| I would trust the robot more | [ ] | [ ] | [ ] |
| Others might still figure it out | [ ] | [ ] | [ ] |
| One thing I would change | ______ | ______ | ______ |

Space for a 4th mechanism if participants propose one:
`______________________________`  Ratings: ___ ___ ___ ___ ___ ___

---

## 7. Presentation order (counterbalancing)

| Session | Order of B cards | Rationale |
|---|---|---|
| S1 | B1 → B2 → B3 | baseline order |
| S2 | B2 → B3 → B1 | rotate |
| S3 | B3 → B1 → B2 | rotate |
| S4 | B3 → B2 → B1 | reverse-balance recency |

Record any order effect in the session notes.

---

## 8. Item F — Redraw canvas instructions

Hand each participant a blank sheet and markers:

> *"Draw your own version of the control you would actually use. It does not
> have to look like any of the cards. Show what you would see, what others
> would see, and anything you would want the robot to tell you."*

Collect all canvases, photograph them, and log distinctive features under
`NEW-*` inductive codes in `03-design-space-and-coding.md`.

---

## 9. Item G — Debrief card

```
┌──────────────────────────────────────────────┐
│  Thank you.                                   │
│  • Your refusal would be visible to researchers│
│    in private logs, never to the other members │
│    in this room.                                │
│  • You may ask us to delete your session data   │
│    before we begin analysis (date: __________). │
│  • Questions / concerns: ____________________  │
└──────────────────────────────────────────────┘
```

---

## 10. Session logistics checklist

- [ ] Print all cards (A×participants, B×1 set/group, C×participants, D×1, E×participants, F blank, G×participants)
- [ ] Photocopy consent forms from `01-recruitment-and-facilitation.md`
- [ ] Prepare voice recorder + note-taker sheet
- [ ] Verify counterbalanced B-card order for this session (§7)
- [ ] Confirm participant mix (quieter + status-differentiated) with screener data
- [ ] Set up NAO or a tablet stand-in for the walkthrough
- [ ] Remind: no participant's real name is written on any worksheet (use anonymous IDs)
