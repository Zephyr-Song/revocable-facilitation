# softbankrobotics.com site analysis — what is official NAO 6 information in 2026?

Checked 2026-12-11. Purpose: locate authoritative NAO 6 specifications and understand the **current ownership/support situation**, which affects the RFA project's hardware risk and the paper's system-description accuracy.

## 1. Headline finding

**softbankrobotics.com no longer sells or documents NAO 6.** The corporate site has repositioned as a "robot integrator" (their own words) focused on cleaning robots (Whiz), food-service delivery/cooking robots, logistics, and a Universal Data Platform. Its HUMANOID section describes generic humanoid robots "widely utilized across various fields such as education and customer service" but **does not name NAO or Pepper on the page text** — the product names live on separate regional/legacy sites.

This is consistent with the corporate history: SoftBank Robotics Group's humanoid business was spun off to Aldebaran; Aldebaran entered liquidation in 2025 and the NAO/Pepper IP and assets were acquired by Shenzhen Mornx / Maxtronics (French branch). We previously recorded this in `nao6.md`; the site visit confirms the consumer-facing consequence: **the .com homepage no longer is a NAO resource**.

## 2. Where official NAO 6 material actually lives now

| Source | What it contains | Authority |
|---|---|---|
| **softbankrobotics.com.cn** (China corporate site) | `NAO_Daily_Use_en.pdf` / `NAO_Daily_Use_cn.pdf` — the most useful *operational* FAQ: NAO V6 cannot be rooted; minimum supported OS version is **2.8**; cannot `sudo pip` — must upload local packages via Choregraphe; official **NAO V6 URDF/virtual model download**; `ALMemory` key access; C++ SDK cross-compilation; `ALVideoDevice.getImageRemote()` | Official regional site — **primary source for V6 operations** |
| **static.generation-robots.com** (Génération ROBOTS = SoftBank Robotics France legacy distributor) | `datasheet-nao-v6.pdf` — full NAO 6 datasheet, model H25600: size 574×311×275 mm, 5.48 kg, Atom E3845 1.91 GHz, 4 GB DDR3, 32 GB eMMC; **4 omnidirectional head microphones** (−12 dBV/Pa @1 kHz, 100 Hz–10 kHz); 2×5 MP OV5640 cameras (2592×1944, 67.4° DFOV, autofocus, 640×480@30fps output); head 12 tactile + 16 white-level LEDs, eyes 2×8 RGB, ears 2×10 blue, chest/feet RGB; TTS & ASR in 22 languages including Standard and Taiwanese Mandarin | Distributor-hosted but labelled "SoftBank Robotics" — **primary source for hardware specs** |
| **cdn.robotshop.com** (`RB-Ald-18`) | Identical NAO 6 datasheet mirror | Confirms specs, secondary |
| **aldebaran.com/support/kb/nao6/** | NAO6 software downloads: Robot Settings 2.8.6+, Choregraphe 2.8.7+, Python SDK **2.8.6 (Python 2.7)**, C++ 2.8.5, NAO Flasher 2.1.0+ | Manufacturer support KB — **primary source for SDK versions** |
| **softbankrobotics.com** (global .com) | Corporate profile, group companies (21 locations / 10 countries; includes SoftBank Robotics China Corp), solution categories; **no NAO 6 datasheet, no NAO SDK, no model H25600 anywhere in page text** | Current corporate entity — **not a NAO technical source** |

## 3. What the datasheet confirms for our experiment design

1. **4 head microphones** — our `AcousticTrigger` (RMS pause detection at 2.5 s) is physically supported; no external mic needed. Spec: omnidirectional, −12 dBV/Pa @1 kHz.
2. **Cameras are 5 MP OV5640, output 640×480@30 fps, 67.4° diagonal FOV** — sufficient for coded gaze/attention checks; not for face recognition (we deliberately don't use it).
3. **LEDs**: eyes 2×8 RGB, ears 2×10 blue levels, head 12 tactile + 16 white levels, chest/feet RGB — we currently use *none* of these. Possible future condition: LED-based status without speech (relevant to Proposal B, silent gaze withdrawal).
4. **22 TTS/ASR languages including Mandarin** — our scripted lines can be delivered in Chinese if the participant sample requires; current script is English, keep as control variable.
5. **Atom E3845 / 4 GB / 32 GB** — all LLM inference stays on the host laptop; robot executes only TTS/motion (matches our architecture).
6. **Battery 60–90 min** — a 35-minute session fits, but back-to-back sessions need charging time; schedule buffer into the experiment timeline.

## 4. Operational constraints from the official China-site FAQ (decisive for setup)

- **V6 cannot be rooted** — no installing arbitrary Linux packages on the robot. All third-party Python libraries must be downloaded locally and uploaded via Choregraphe, then referenced from the project. This means our on-robot code must be stdlib-only or pre-bundled.
- **Minimum supported OS is 2.8** — a 2.1.4 image (sometimes found on second-hand units) is not supported; confirm the unit's image version at smoke test.
- **Cannot `sudo pip`** — same consequence as above.
- **Official V6 virtual model (URDF) download exists** — relevant to the simulator decision: an official V6 URDF may be a better match than qiBullet's v5-era model. Action item: locate the actual download URL from the FAQ (the extracted text lost the link targets) and test loading it in a URDF-capable simulator (PyBullet/Gazebo) if qiBullet install remains blocked.
- C++ code can be cross-compiled to run outside Choregraphe via `qi`; matches our Python 3 `qi` path.

## 5. Implications for the paper and the supervisor email

- **System description**: cite the NAO 6 datasheet (H25600) for hardware specs; cite Aldebaran NAO6 software downloads for SDK; say "NAO 6 (H25600), NAOqi 2.8.x" — do **not** cite softbankrobotics.com global pages for robot specs (they don't have them).
- **Risk section**: the manufacturer situation (Aldebaran liquidation 2025 → assets acquired by Maxtronics) belongs in the hardware/risks discussion only if relevant to reproducibility; otherwise keep it in the lab notebook. It does not invalidate the robot or the SDK.
- **Supervisor email**: if asked "which NAO model/SDK", answer from §2/§4 of this document — "NAO 6 / H25600, NAOqi 2.8.x, SDK Python 2.7 pynaoqi plus qi for Python 3; V6 cannot be rooted and needs 2.8+ image". This is now fully sourced.

## 6. Sources with retrieval status

| URL | Status | Note |
|---|---|---|
| https://www.softbankrobotics.com/ | fetched, full text | corporate site; no NAO specs |
| https://www.softbankrobotics.com/solution/ | fetched, full text | HUMANOID section generic, no NAO name |
| https://www.softbankrobotics.com/group/ | fetched, full text | 21 locations / 10 countries; China corp listed |
| https://www.softbankrobotics.com.cn/index_files/pdf/NAO_Daily%20Use_en.pdf | downloaded + pdftotext | full FAQ, 60 lines; **link targets not preserved in text extraction** |
| https://static.generation-robots.com/media/datasheet-nao-v6.pdf | WebSearch snippet (full datasheet content visible), local download incomplete | specs via search snippet; URL valid |
| https://cdn.robotshop.com/media/A/Ald/RB-Ald-18/pdf/nao-6-humanoid-robot-datasheet.pdf | WebSearch snippet | mirrors same datasheet |
| https://aldebaran.com/en/support/kb/nao6/downloads/ | WebSearch snippet | SDK versions |
| softbankrobotics.com.cn NAO_Daily_Use_cn.pdf | WebSearch snippet | Chinese FAQ same content |

## 7. Honest limitations
- The datasheet PDF could not be fully downloaded through this sandbox (proxy partial transfer); specifications above come from the search engine's full-text extraction of that PDF, cross-checked against an identical mirror. For a paper, download once on a normal connection and verify the tables visually.
- The global .com site's HUMANOID section may link to NAO product pages behind JavaScript; the fetched text did not expose them. We only claim "NAO is not named in the page text", not "NAO is absent from the entire domain".
