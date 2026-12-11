# NAO 6 (H25600, APAC3) — capability card

Source: shipping-box photograph (model/designation/colour), SoftBank Robotics NAO 6 datasheet (H25600), Aldebaran NAO6 software downloads, softbankrobotics.com.cn official FAQ, humanoidversus.com record (2026-10). Verified 2026-12-02; SoftBank site analysis added 2026-12-11 in `softbankrobotics-site-analysis.md` (primary source for specs and operational constraints).

## Physical / sensing
- 574 × 311 × 275 mm, 5.48 kg, 25 DoF.
- Intel Atom E3845 @1.91 GHz, 4 GB RAM, 32 GB eMMC.
- 2 × 5 MP cameras, 4 microphones, tactile sensors, sonar, IMU.
- LED eyes; TTS in 22 languages including Mandarin; battery 60–90 min active, ~90 min charge.

## Software
- NAOqi OS 2.8.x, embedded Linux 4.4 64-bit (Yocto build).
- Official SDK: **pynaoqi 2.8.x (Python 2.7)** + C++ 2.8.5; Choregraphe 2.8.7+.
- Python 3 path: `qi` (libqi) bindings, e.g. PyPI qi 3.1.5 supports Python 3.7–3.11 — **not 3.13**.
- Aldebaran liquidated 2025; assets now with Maxtronics; protocols unchanged, support channel changed.

## Capability → RFA mapping
| RFA need | NAO 6 capability | Adapter call | Status |
|---|---|---|---|
| Named invitation (W1/W4) | TTS | `guarded_say(line, target=...)` | code ready, hardware untested |
| Directed gaze (W3) | HeadYaw ±0.96 rad, speed 0.2 | `guarded_gaze(yaw, target=...)` | code ready, hardware untested |
| General summary (W2) | TTS, no target | `guarded_summarize(line)` | code ready, hardware untested |
| Pause trigger | 4-mic RMS (content-free) | `AcousticTrigger` (needs sounddevice+numpy) | scaffold; threshold to calibrate |
| Private controls | phone browser | `control.html` + `/api/*` | code ready |
| Shared display | projector browser | `display.html` | code ready |
| Silent refusal behaviour | head → neutral (0, 0.3), no speech | gate DENY path | code ready, hardware untested |

## Constraints (design decisions, not bugs)
- No walking / arm gestures / autonomous life — deliberately excluded from the whitelist (`nao-protocol.md §4.1`) to keep conditions identical.
- No face recognition — refusal is tied to anonymous IDs P1/P2/P3, not biometric identity.
- No real TTS in qiBullet — simulated speech is a logged event; social effects require the real robot.

## Known integration risks
1. Host Python 3.13 cannot load official `qi`; use Python 3.12 venv (`C:\Users\song\AppData\Local\Programs\Python\Python312\python.exe`) for simulator; confirm lab machine's stack (question sent to supervisor).
2. qiBullet model is v5-era, joint names identical; safe for head/TTS validation, not for locomotion claims. Official V6 URDF download exists per the China-site FAQ — preferred if a URDF simulator is used.
3. NAOqi broker port 9559; if connection fails, `smoke_test.py` fails loudly with setup hints and never silently falls back to mock for real-robot test.
4. **V6 cannot be rooted and cannot use `sudo pip`** (official FAQ). On-robot code must be stdlib-only or pre-bundled via Choregraphe. Minimum supported image is 2.8 — verify at smoke test.

## Official documentation map (2026)
- Global `softbankrobotics.com` is now a robot integrator site — **no NAO 6 specs there**.
- Specs: `softbankrobotics.com.cn` + Génération ROBOTS / RobotShop NAO 6 datasheet mirrors (H25600).
- SDK: `aldebaran.com/support/kb/nao6/downloads/` (pynaoqi Python 2.7 2.8.6+, Choregraphe 2.8.7+).
- Operations: `softbankrobotics.com.cn/.../NAO_Daily_Use_en.pdf` (root/pip/2.8/URDF/ALMemory/ALVideoDevice).
Site-restricted search of `softbankrobotics.com` (no NAO 6 / H25600 found; only generic NAO in two 2020/2022 press releases): `softbankrobotics-site-analysis.md`. That report deliberately excludes the China site and other subdomains — those sources are documented in this card only.
