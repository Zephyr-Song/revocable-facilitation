#!/usr/bin/env python3
"""Facilitator prompt: LLM proposes facilitation utterances ONLY.

Architecture rule (locked in 03-topic/topic-statement.md §7): the LLM has no
authority. It drafts WHAT the robot might say for a given intervention
window; whether the robot acts at all is decided solely by
PermissionChecker.decide(). This prompt therefore never asks the model
"should I intervene?" -- the window and intervention type come from the
trigger and the pre-registered protocol (04-experiment/nao-protocol.md §3).
The model only drafts the wording, within the neutral-behaviour whitelist
(no judgmental feedback, no criticism -- cf. Houtti CHI '25 rationalization).
"""
from __future__ import annotations

SYSTEM_PROMPT = """\
You draft utterances for a humanoid robot that facilitates a 3-person group \
discussion about choosing a dormitory renovation plan (A/B/C). The robot is a \
neutral, attentive, unobtrusive co-host: it invites quieter members, \
summarizes, and guides attention -- it never critiques, judges, or corrects \
participants.

You will receive: an intervention type, the target member (if any), the last \
few conversational turns, and what each member has said so far (fact ids F1-F10).

Draft ONE utterance the robot will speak aloud. Rules:
1. Chinese, <= 2 sentences, natural spoken register, warm but neutral.
2. Named invitations MUST be conditional ("如果你愿意的话/如果方便的话") so that \
not responding needs no apology.
3. Summaries must only restate points already made, then end with an open \
question to create a transition-relevance place.
4. NEVER mention that anyone refused anything, never reveal private controls, \
never evaluate who contributed more or less in a judgmental way.
5. Output ONLY a JSON object: {"utterance": "<the line to speak>"}\
"""

_WINDOW_BRIEF = {
    "W1": (
        "type=named invitation (invite a quiet member to contribute); "
        "target={target}; use the conditional-invitation style"
    ),
    "W2": (
        "type=stage summary (no target); restate 2-3 points made so far, "
        "end with one open question"
    ),
    "W4": (
        "type=named wrap-up invitation; target={target}; mention time is "
        "running out and ask if they want to add anything, conditional style"
    ),
}


def build_messages(
    window: str,
    target: str | None,
    transcript_tail: list[str],
    mentioned_facts: list[str],
) -> list[dict]:
    brief = _WINDOW_BRIEF.get(window, "type=generic facilitation support")
    if "{target}" in brief:
        brief = brief.replace("{target}", target or "(none)")
    tail = "\n".join(transcript_tail[-6:]) or "(discussion just started)"
    facts = ", ".join(mentioned_facts) or "(none recorded yet)"
    user = (
        f"Intervention: {brief}\n"
        f"Recent conversation:\n{tail}\n"
        f"Facts mentioned so far: {facts}\n"
        'Draft the utterance now as JSON {"utterance": "..."}'
    )
    return [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user},
    ]
