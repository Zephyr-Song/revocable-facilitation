"""Real-robot adapter: connects the authority gate to a physical NAO.

Your Python code runs on YOUR computer, not on the robot. It talks to the
NAOqi broker running inside NAO over TCP/IP (default port 9559).

Two supported SDK styles:
  1. classic  -> from naoqi import ALProxy   (NAOqi 2.1/2.5, Python 2.7)
  2. qi       -> import qi; session.service(...)   (NAOqi 2.8+, Python 3)

The adapter auto-detects whichever import is available. If neither is
installed it falls back to a MockNAO so you can still run the full decision
logic without hardware (this is what the simulator is for -- only a stand-in).

Critical invariant: EVERY say()/gaze() passes through PermissionChecker.decide()
before a single NAOqi call is made. See guarded_say / guarded_gaze.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

from permission_checker import (
    Decision,
    Permission,
    PermissionChecker,
    ProposedAction,
    Verdict,
)

ROBOT_IP = os.getenv("NAO_IP", "192.168.1.100")
ROBOT_PORT = int(os.getenv("NAO_PORT", "9559"))


class MockNAO:
    """Offline stand-in. Logs actions instead of moving a real robot."""

    def __init__(self):
        self.calls: list[str] = []

    def say(self, text: str) -> None:
        self.calls.append(f"say:{text}")

    def set_angles(self, joints, angles, speed) -> None:
        self.calls.append(f"angles:{dict(zip(joints, angles))}")

    def wake_up(self) -> None:
        self.calls.append("wakeUp")

    def rest(self) -> None:
        self.calls.append("rest")


class NAOBridge:
    """Thin wrapper around NAOqi. Holds ALMotion / ALTextToSpeech proxies."""

    def __init__(self, ip: str = ROBOT_IP, port: int = ROBOT_PORT, sdk: str = "auto"):
        self.ip = ip
        self.port = port
        self._mode = sdk
        self._tts = None
        self._motion = None
        self._session = None

        if sdk == "mock":
            self._mode = "mock"
            self._impl = MockNAO()
            return

        # Try modern qi (Python 3, NAOqi 2.8+)
        if sdk in ("auto", "qi"):
            try:
                import qi  # type: ignore

                session = qi.Session()
                session.connect(f"tcp://{ip}:{port}")
                self._session = session
                self._tts = session.service("ALTextToSpeech")
                self._motion = session.service("ALMotion")
                self._mode = "qi"
                return
            except Exception:
                if sdk == "qi":
                    raise

        # Fall back to classic pynaoqi (Python 2.7)
        if sdk in ("auto", "classic"):
            try:
                from naoqi import ALProxy  # type: ignore

                self._tts = ALProxy("ALTextToSpeech", ip, port)
                self._motion = ALProxy("ALMotion", ip, port)
                self._mode = "classic"
                return
            except Exception:
                if sdk == "classic":
                    raise

        # Nothing available: use mock so development can continue.
        self._mode = "mock"
        self._impl = MockNAO()

    @property
    def mode(self) -> str:
        return self._mode

    def say(self, text: str) -> None:
        if self._mode == "mock":
            self._impl.say(text)
        else:
            self._tts.say(text)

    def gaze(self, yaw: float, pitch: float = 0.0, speed: float = 0.2) -> None:
        """Turn head. Directed gaze is exactly what individual refusal blocks."""
        if self._mode == "mock":
            self._impl.set_angles(["HeadYaw", "HeadPitch"], [yaw, pitch], speed)
        else:
            self._motion.setAngles(["HeadYaw", "HeadPitch"], [yaw, pitch], speed)

    def wake_up(self) -> None:
        if self._mode == "mock":
            self._impl.wake_up()
        else:
            self._motion.wakeUp()

    def rest(self) -> None:
        if self._mode == "mock":
            self._impl.rest()
        else:
            self._motion.rest()


@dataclass
class GuardedResult:
    verdict: Verdict
    executed: bool


class GuardedNAO:
    """The only object your experiment code should touch.

    Every public action calls the permission checker FIRST. If denied, the
    robot does nothing and no NAOqi call is made -- this is the 'deterministic
    permission checker before every robot action' requirement from the brief.
    """

    def __init__(self, checker: PermissionChecker, bridge: NAOBridge):
        self.checker = checker
        self.bridge = bridge

    def guarded_say(self, text: str, target: str | None = None) -> GuardedResult:
        action = ProposedAction(
            permission=Permission.INVITE_CONTRIBUTION,
            actor="robot",
            target=target,
            named_prompt=target is not None,
        )
        verdict = self.checker.dispatch(action)
        if verdict.decision == Decision.ALLOW:
            self.bridge.say(text)
            self.checker.complete_current()
            return GuardedResult(verdict, True)
        return GuardedResult(verdict, False)

    def guarded_gaze(self, yaw: float, target: str | None = None) -> GuardedResult:
        action = ProposedAction(
            permission=Permission.INTERRUPT,
            actor="robot",
            target=target,
            directed_gaze=True,
        )
        verdict = self.checker.dispatch(action)
        if verdict.decision == Decision.ALLOW:
            self.bridge.gaze(yaw)
            self.checker.complete_current()
            return GuardedResult(verdict, True)
        return GuardedResult(verdict, False)

    def guarded_summarize(self, text: str) -> GuardedResult:
        """General, non-targeted intervention: allowed even if someone refused."""
        action = ProposedAction(permission=Permission.SUMMARIZE, actor="robot")
        verdict = self.checker.dispatch(action)
        if verdict.decision == Decision.ALLOW:
            self.bridge.say(text)
            self.checker.complete_current()
            return GuardedResult(verdict, True)
        return GuardedResult(verdict, False)


if __name__ == "__main__":
    pc = PermissionChecker(["A", "B", "C"])
    bridge = NAOBridge(sdk="mock")
    robot = GuardedNAO(pc, bridge)

    print(f"bridge mode: {bridge.mode}")
    robot.bridge.wake_up()

    print("before grant:", robot.guarded_say("Hello"))
    pc.grant(Permission.INVITE_CONTRIBUTION, ["A", "B", "C"])
    pc.grant(Permission.SUMMARIZE, ["A", "B", "C"])
    print("after grant:", robot.guarded_say("Hello"))

    pc.record_refusal("B")
    print("B refused, named prompt:", robot.guarded_say("B, what do you think?", target="B"))
    print("B refused, general:", robot.guarded_summarize("Let me summarize."))

    pc.revoke(Permission.INVITE_CONTRIBUTION, "A")
    print("after revoke:", robot.guarded_say("Anyone?"))
    print("NAO calls:", bridge._impl.calls)
