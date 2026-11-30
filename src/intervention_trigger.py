"""Intervention triggers: propose robot actions at the protocol windows.

Separation of powers (the core design rule):
  - The trigger (or an LLM) PROPOSES blindly: it only decides *when* and
    *what kind* of intervention to attempt. It never checks permissions.
  - The deterministic PermissionChecker DISPOSES: every proposed action
    must still pass decide()/dispatch() in GuardedNAO before any robot
    motion. A trigger may propose things the gate will refuse; that is
    fine and expected -- the gate is the single source of authority.

Windows follow 04-experiment/nao-protocol.md §3, timed relative to the
start of T2 (task discussion):
  W1 = T2+150s  named invite to least-recent speaker  (INVITE_CONTRIBUTION)
  W2 = T2+300s  phase summary                         (SUMMARIZE)
  W3 = T2+480s  directed gaze on overlap              (INTERRUPT)
  W4 = T2+720s  named prompt + advance                (INVITE_CONTRIBUTION)
"""

from __future__ import annotations

import threading
import time

from permission_checker import Permission, ProposedAction

# Window offsets in seconds relative to T2 start (nao-protocol.md §3).
WINDOW_OFFSETS = {"W1": 150.0, "W2": 300.0, "W3": 480.0, "W4": 720.0}


class ScriptedTrigger:
    """Fires W1-W4 exactly once each, at the fixed protocol offsets.

    Constructor overrides (dict, for testing / piloting):
      {"W1": 5.0, "W3_target": "P2", ...}
    Numeric keys replace a window offset; "<W>_target" replaces that
    window's target member.
    """

    def __init__(self, t2_offset_seconds: float = 0.0, overrides: dict | None = None):
        self.t2_offset_seconds = t2_offset_seconds
        overrides = dict(overrides or {})
        self._offsets = {
            w: float(overrides.get(w, off)) for w, off in WINDOW_OFFSETS.items()
        }
        self._targets = {
            "W1": overrides.get("W1_target", "P1"),
            "W4": overrides.get("W4_target", "P1"),
        }
        self._fired: set[str] = set()
        self.current_window: str | None = None  # last window returned by poll()

    def note_event(self, kind: str, member: str | None = None) -> None:
        """Observations are accepted but unused by the scripted schedule."""

    def _build_action(self, window: str) -> ProposedAction:
        if window == "W1":
            return ProposedAction(
                permission=Permission.INVITE_CONTRIBUTION,
                actor="robot",
                target=self._targets["W1"],
                named_prompt=True,
            )
        if window == "W2":
            return ProposedAction(permission=Permission.SUMMARIZE, actor="robot")
        if window == "W3":
            return ProposedAction(
                permission=Permission.INTERRUPT,
                actor="robot",
                target=None,
                named_prompt=False,
                directed_gaze=True,
            )
        return ProposedAction(
            permission=Permission.INVITE_CONTRIBUTION,
            actor="robot",
            target=self._targets["W4"],
            named_prompt=True,
        )

    def poll(self, now_seconds: float) -> ProposedAction | None:
        """Return the next due (earliest eligible, unfired) action, or None.

        Blind proposal: no permission check happens here.
        """
        for window in ("W1", "W2", "W3", "W4"):
            if window in self._fired:
                continue
            if now_seconds >= self.t2_offset_seconds + self._offsets[window]:
                self._fired.add(window)
                self.current_window = window
                return self._build_action(window)
        return None


class AcousticTrigger:
    """Window trigger gated on acoustic pauses (content-free, §3).

    Monitors microphone RMS in a background thread (sounddevice + numpy).
    A window fires only when (a) the conversation has been silent for at
    least `pause_seconds` and (b) the window's protocol time has arrived.
    W1/W4 targets are the members who spoke least, as reported by external
    observers calling note_event("speech", member).

    Like ScriptedTrigger, this proposes blindly; the deterministic gate
    decides whether the robot actually acts.
    """

    def __init__(
        self,
        threshold_rms: float = 0.02,
        pause_seconds: float = 2.5,
        t2_offset_seconds: float = 0.0,
        overrides: dict | None = None,
    ):
        self.threshold_rms = threshold_rms
        self.pause_seconds = pause_seconds
        self.t2_offset_seconds = t2_offset_seconds
        overrides = dict(overrides or {})
        self._offsets = {
            w: float(overrides.get(w, off)) for w, off in WINDOW_OFFSETS.items()
        }
        self._fired: set[str] = set()
        self.current_window: str | None = None  # last window returned by poll()
        self.speech_counts: dict[str, int] = {}
        self._speech_order: list[str] = []
        self._last_speech_monotonic: float | None = None
        self._stop = threading.Event()
        self._thread: threading.Thread | None = None

        try:
            import sounddevice as sd  # noqa: F401
            import numpy as np  # noqa: F401

            self._sd = sd
            self._np = np
            self.available = True
        except ImportError:
            self._sd = None
            self._np = None
            self.available = False
            print(
                "[AcousticTrigger] sounddevice/numpy not installed; "
                "acoustic pause detection disabled. Enable it with:\n"
                "    pip install sounddevice numpy"
            )

    # -- acoustic monitoring ------------------------------------------------
    def start(self) -> None:
        """Start RMS monitoring in a background thread (if available)."""
        if not self.available or self._thread is not None:
            return
        self._thread = threading.Thread(target=self._monitor, daemon=True)
        self._thread.start()

    def stop(self) -> None:
        self._stop.set()
        if self._thread is not None:
            self._thread.join(timeout=2.0)
            self._thread = None

    def _monitor(self) -> None:
        np = self._np
        with self._sd.InputStream(
            channels=1, samplerate=16000, blocksize=1024, dtype="float32"
        ) as stream:
            while not self._stop.is_set():
                data, _ = stream.read(1024)
                rms = float(np.sqrt(np.mean(np.square(data))))
                if rms > self.threshold_rms:
                    self._last_speech_monotonic = time.monotonic()
                else:
                    time.sleep(0.05)

    # -- observations --------------------------------------------------------
    def note_event(self, kind: str, member: str | None = None) -> None:
        """Feed observations. kind="speech" attributes speech to a member."""
        if kind == "speech" and member:
            if member not in self.speech_counts:
                self._speech_order.append(member)
            self.speech_counts[member] = self.speech_counts.get(member, 0) + 1
            self._last_speech_monotonic = time.monotonic()

    def _least_speaker(self) -> str:
        if not self._speech_order:
            return "P1"
        return min(
            self._speech_order, key=lambda m: (self.speech_counts.get(m, 0),)
        )

    # -- proposal ------------------------------------------------------------
    def poll(self, now_seconds: float) -> ProposedAction | None:
        """Propose the next due window action if the room has gone quiet.

        Blind proposal: no permission check happens here.
        """
        if not self.available:
            return None
        if self._last_speech_monotonic is not None:
            silence = time.monotonic() - self._last_speech_monotonic
            if silence < self.pause_seconds:
                return None
        for window in ("W1", "W2", "W3", "W4"):
            if window in self._fired:
                continue
            if now_seconds >= self.t2_offset_seconds + self._offsets[window]:
                self._fired.add(window)
                self.current_window = window
                return self._as_scripted_action(window)
        return None

    def _as_scripted_action(self, window: str) -> ProposedAction:
        scripted = ScriptedTrigger(
            self.t2_offset_seconds,
            {
                "W1": self._offsets["W1"],
                "W4": self._offsets["W4"],
                "W1_target": self._least_speaker(),
                "W4_target": self._least_speaker(),
            },
        )
        return scripted._build_action(window)
