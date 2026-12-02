"""qiBullet-backed NAO adapter for the logic-level simulation pilot.

DROP-IN for NAOBridge: same say()/gaze()/wake_up()/rest()/mode surface, so
GuardedNAO and SessionController need no changes. Every call still passes
through PermissionChecker.decide() before reaching this adapter.

qiBullet is an OPTIONAL dependency. If it is unavailable, the adapter falls
back to logging calls only (like MockNAO) and sets available=False, so the
existing test suite and the no-hardware workflow keep working.

Setup (run in a normal terminal, Python 3.12):
    python -m pip install -i https://pypi.org/simple qibullet
"""

from __future__ import annotations

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from nao_adapter import MockNAO  # noqa: E402

DEFAULT_YAW = {"P1": -0.96, "P2": 0.0, "P3": 0.96}  # rad, nao-protocol.md §4


class SimulatedNAO:
    """NAOBridge-compatible wrapper around a qiBullet virtual NAO."""

    def __init__(self, gui: bool = True, latency: float = 0.0):
        self._impl = MockNAO()  # always records calls, even when sim is absent
        self._virtual = None
        self._manager = None
        self._client = None
        self.available = False
        self.init_error: str | None = None
        self.latency = latency

        try:
            from qibullet import NaoVirtual, SimulationManager  # type: ignore
        except ImportError as exc:
            self.init_error = (
                f"qiBullet not installed ({exc}). Install with: "
                "python -m pip install -i https://pypi.org/simple qibullet "
                "(Python 3.12 recommended). Calls will be logged only."
            )
            return

        try:
            self._manager = SimulationManager()
            self._client = self._manager.launchSimulation(gui=gui)
            self._virtual = self._manager.spawnNao(
                self._client, spawn_ground_plane=True
            )
            self.available = True
        except Exception as exc:  # e.g. no OpenGL / mesh download refused
            self.init_error = f"qiBullet simulation unavailable: {exc}"
            self._manager = None
            self._client = None
            self._virtual = None

    @property
    def mode(self) -> str:
        return "qibullet" if self.available else "mock"

    def say(self, text: str) -> None:
        self._impl.say(text)
        # qiBullet has no TTS audio; the call is logged for the event stream
        # and video captions. Real TTS validation needs the NAO 6 hardware.

    def gaze(self, yaw: float, pitch: float = 0.0, speed: float = 0.2) -> None:
        self._impl.set_angles(["HeadYaw", "HeadPitch"], [yaw, pitch], speed)
        if self._virtual is None:
            return
        try:
            # qiBullet's API: setAngles(joint_names, angles, speed)
            self._virtual.setAngles(
                ["HeadYaw", "HeadPitch"], [yaw, pitch], max(speed, 0.01)
            )
            if self.latency:
                import time

                time.sleep(self.latency)
        except Exception as exc:
            self.init_error = f"gaze call failed: {exc}"

    def wake_up(self) -> None:
        self._impl.wake_up()
        # Virtual NAO spawns standing; no explicit wakeUp in qiBullet.

    def rest(self) -> None:
        self._impl.rest()
        if self._manager is not None and self._client is not None:
            try:
                self._manager.stopSimulation(self._client)
            except Exception:
                pass

    def gaze_at(self, member: str) -> None:
        """Convenience: look at a member by roster ID."""
        self.gaze(DEFAULT_YAW.get(member, 0.0))

    def close(self) -> None:
        self.rest()


if __name__ == "__main__":
    bridge = SimulatedNAO(gui=True)
    print("mode:", bridge.mode)
    if bridge.init_error:
        print("note:", bridge.init_error)
    bridge.wake_up()
    bridge.gaze_at("P1")
    bridge.say("P1, would you like to add anything?")
    print("calls:", bridge._impl.calls)
    bridge.rest()
