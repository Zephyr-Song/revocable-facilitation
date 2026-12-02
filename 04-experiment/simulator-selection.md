# NAO simulator selection (2026-12-02)

> Decision record for the "Build and pilot the prototype" step.
> Hardware evidence: photos of the shipping box — **NAO 6, model H25600, designation "NAO 6 Humanoid robot APAC3"**, Dark Grey, SoftBank Robotics.

## 1. What the robot actually is

| Field | Value | Source |
|---|---|---|
| Model | NAO 6 / H25600 (APAC3) | Shipping box photo |
| Generation | Sixth generation, ~2018+ (new board, 25 DoF, Atom E3845, 5.48 kg) | Maxtronics datasheet 2025; humanoid-robots.io |
| OS | NAOqi OS 2.8.x, embedded Linux 4.4 64-bit | Aldebaran NAO6 downloads; vendor pages |
| Official SDK | **pynaoqi 2.8.x (Python 2.7)** + C++ 2.8.5; Choregraphe 2.8.7+ | Aldebaran NAO6 downloads |
| Python 3 path | `qi` (libqi) bindings; NOT the classic `naoqi` module — see Stack Overflow "Is there an naoqi SDK for Python 3?" | Community docs |
| Note | Aldebaran liquidated 2025; assets now maintained by Maxtronics. Support channel changed, protocols unchanged. | humanoidversus.com, 2026-10 |

**Implication for our code**: `src/nao_adapter.py` already has both SDK paths (`qi` for Python 3, `naoqi.ALProxy` for Python 2.7). NAO 6 is compatible with both — no adapter change needed for the real robot. The Python 3.13 problem is only on the **host** machine, not on the robot.

## 2. What other papers actually used (the supervisor's explicit request)

Supervisor asked: "any simulators would do, but please check what other papers have used."

| Paper | Platform used for the NAO-side work | Simulator? |
|---|---|---|
| **Tanneberg et al. 2024** (AttentiveSupport, IROS) — the brief's suggested starting point | **Smile workspace + Bullet Physics + OpenSceneGraph + Qt5** (custom simulation of a tabletop manipulation scene, Python 3.8–3.11, OpenAI API) — confirmed from the repo README | ✅ custom sim, **not a NAO simulator** |
| **Hadjiantonis et al. 2024** (ROMAN) — cited in the brief for topic-transition prediction | Real robot + human participants (3-person group discussions); data and annotation publicly released at `ghadj/topic-change-robot-discussions-data-2024` | ❌ **real robot, no simulator** |
| **Pelikan & Broth 2016** (CHI, Why That Nao?) | Real NAO, EMCA video analysis | ❌ real robot |
| **Ding et al. 2025** (Humanoids, head-motion imitation for active-speaker detection) | Real NAO, group conversation; code/data public | ❌ real robot |
| **Gillet et al.** (HRI'21/'22/'25, interaction-shaping / gaze balancing participation) | Real robots in group HRI | ❌ real robot |
| HRI gaze/navigation studies with simulation (e.g. IJSR 2024 social presence) | **Gazebo** for generating videos for online studies, paired with real-robot studies | ✅ Gazebo for videos only |
| **Busy & Caniot 2019** (qiBullet, arXiv:1909.00779) | NAO-simulator survey paper: explicitly lists **Gazebo, V-REP, Webots, Choregraphe** as having NAO/Pepper models, notes they "lack the ability to accurately handle the physics of the model or to simulate complex environments"; also mentions a Morse-based Pepper sim "focuses on human-robot interactions and not on reliable physics" | ✅ simulator comparison, original text |
| Our 10-paper CCF-A reading library | **No NAO simulator named in any of the 10 deep-reading reports** (grep for Webots/Gazebo/qiBullet/NAOsim/Choregraphe: zero hits; Kim 2026 explicitly stresses using a physical NAO rather than simulation) | ❌ real robots throughout |

**Answer to give supervisor**: the closest methodological precedents — the brief's own AttentiveSupport baseline and the cited robot-moderated-discussion work — use a **custom Bullet simulation for the decision logic** and **real NAO robots for anything involving gaze/participants**. No existing paper in this area simulates a NAO for authority/gaze studies; simulation is used to validate decision logic, not social effects. We are not deviating from the literature by using a lightweight simulator for the logic layer.

## 3. Simulator compatibility with our actual hardware (NAO 6)

| Simulator | NAO 6 support | Python | Install burden | Fit for RFA |
|---|---|---|---|---|
| **qiBullet 1.4.6** | Models = legacy NAO/Pepper/Romeo (pre-v6). Joint names (`HeadYaw`, `HeadPitch`) identical; geometry is v5-era. Last release 2022-12-30. | `py3-none-any` wheel; classifiers up to 3.9, but installs on 3.12; requires `pybullet` + `numpy` | **Low** (pip install, ~6 MB + meshes on first spawn) | **Best for our scope**: we need HeadYaw ±0.96 rad and TTS text — both are joint/string calls, not hardware-specific |
| **Webots** | Official NAO PROTO covers v3.x–v5.0 per the brief; v6 model not confirmed. Windows installer ~250 MB. | Python controller API available | Medium-high (GUI app, PROTO model config) | Good visuals, but v6 mismatch and heavy for a logic pilot |
| **Gazebo + ROS2** | `nao_gazebo_plugin` targets older URDF models; ROS2 Humble/Jazzy setup needed | Python via rclpy | **High** (ROS2 + Ubuntu recommended; our host is Windows) | Overkill; no benefit for gaze/permission logic |
| **NAOsim** | Commercial, Choregraphe integration; no evidence of v6 support | Proprietary | High (license) | Not worth it |

## 4. Decision

**Use qiBullet for the pilot**, with these explicit boundaries:

1. **In scope**: simulate the intervention sequence — `HeadYaw` to ±0.96 rad (W3 directed gaze), `say()` events, wake/rest, and the deterministic gate before every action. Verify with the existing 23 tests + a recorded sim video.
2. **Out of scope**: TTS audio quality on the real NAO 6, human perception of being gazed at, acoustic pause detection on real microphones. These require the real robot and human participants (IRB stage).
3. **Honesty note**: qiBullet's NAO model is v5-era, not v6. Our intervention set uses only head joints and TTS strings, which are version-independent at the API level. The model mismatch does not affect the logic claims; it would matter for walking/manipulation, which we explicitly exclude (`nao-protocol.md` §4.1 whitelist).

## 5. Implementation plan

- Install qiBullet in `D:\WorkBuddy\revocable-facilitation\.venv-sim` using **Python 3.12** (`C:\Users\song\AppData\Local\Programs\Python\Python312\python.exe`) — the host default 3.13 cannot load the official `qi` bindings, and qiBullet's last release predates 3.13.
- Add `src/simulated_nao.py`: a `NAOBridge`-compatible adapter whose `say()` logs text and whose `gaze()` calls `qibullet.NaoVirtual.setAngles(["HeadYaw","HeadPitch"], ...)`. Keep `GuardedNAO` unchanged — every action still passes `decide()` first.
- Add a pilot script `simulation_pilot.py`: spawn NAO in qiBullet, drive W1–W4 through `SessionController`, record video + log, assert the refusal negative test (P1 refuses → no head motion, summary still speaks).
- Report to supervisor: simulation pilot video + the "what other papers used" table above. Ask only the remaining environment question (Python/SDK on the lab machine) if not already answered.

## 6. Sources

- Busy & Caniot 2019, *qiBullet, a Bullet-based simulator for the Pepper and NAO robots*, arXiv:1909.00779 — **explicit simulator landscape quote** (Gazebo / V-REP / Webots / Choregraphe; none physically accurate; Morse sim HRI-focused)
- AttentiveSupport repo README (setup, Smile/Bullet/OpenSceneGraph, Python 3.8–3.11) — `github.com/HRI-EU/AttentiveSupport`
- Hadjiantonis et al. 2024, arXiv:2504.02123 / ROMAN 2024, DOI 10.1109/RO-MAN60168.2024.10731390 — real robot + public dataset
- qiBullet 1.4.6 PyPI metadata (release 2022-12-30; py3-none-any; numpy + pybullet) — `pypi.org/project/qibullet`
- Aldebaran NAO6 software downloads (SDK 2.8.6+, Python 2.7 pynaoqi, Choregraphe) — `aldebaran.com/en/support/kb/nao6/...`
- NAO 6 H25600 datasheet 2025 (Maxtronics) and humanoidversus.com hardware record (2026-10)
