# Reply to supervisor (draft, 2026-12-02)

Context: supervisor said "any simulators would do, but please check what other papers have used."
We identified the robot from the shipping box as **NAO 6 (H25600, APAC3)**.
The simulator-preference question is now obsolete — do not ask it again.

---

Subject: Re: Project Revocable Facilitation Authority — simulator choice and next steps

Hi [Name],

Thanks for the clarification that any simulator would do. I checked what the
closest papers actually used, and identified the unit from its box: it is a
**NAO 6 (H25600, APAC3)**, running NAOqi 2.8.x.

On simulators: the AttentiveSupport baseline uses a custom Bullet/Smile
simulation for the decision logic (not a NAO simulator), and the robot-moderated
discussion work you cited — Hadjiantonis et al. 2024 — collected its data with
a real robot and human participants. I could not find prior work simulating a
NAO for authority or gaze studies. So I will use **qiBullet** for the logic-level
pilot: it is lightweight, Python-native, and exposes the same head-joint API
(HeadYaw/HeadPitch) that our interventions need. Webots' NAO model covers v3.x–v5
and Gazebo would require a ROS2 setup, neither of which adds anything for
testing permission decisions.

One environment point to confirm: my host runs Python 3.13, which cannot load
the official `qi` bindings (supported up to 3.11). I have Python 3.12 available
and can run qiBullet there. Could you tell me which Python/SDK version the lab
machine uses, so I match the real-robot setup when we move off simulation?

Progress so far:
- Reproduced AttentiveSupport at the logic level with a local LLM: 5/6 scenarios
  consistent with the paper (the one mismatch is exactly the "should stay silent
  but assisted" case, which motivates the deterministic gate).
- Co-design toolkit ready: recruitment/facilitation, three anonymous-refusal
  mechanism specs aligned to the permission checker, design-space codebook and
  low-fi prototype kit. Not yet run with real participants.
- Prototype built: private participant controls, shared permission display,
  deterministic gate before every action, four intervention windows, 23 passing
  tests including end-to-end refusal/challenge/restore scenarios.
- Next: qiBullet pilot with a recorded intervention video, then IRB and study
  preregistration.

One citation check, minor: the "Weisswange et al., 2026 review" in the brief
appears to be an empirical study (Pham et al., DIS 2026) rather than a review.
I will verify before using it in related work.

Best,
Zephyr
