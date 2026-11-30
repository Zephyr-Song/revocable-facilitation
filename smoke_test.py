"""Real-robot smoke test for the RFA facilitator stack.

Usage:
    NAO_IP=192.168.1.100 python smoke_test.py [--port 9559] [--sdk qi]

Five steps, each printed PASS/FAIL with timing. Fails loudly if the bridge
falls back to MockNAO (no real robot/SDK). Windows-safe, UTF-8 output.
"""

import argparse
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

from nao_adapter import NAOBridge
from permission_checker import Permission, PermissionChecker

ROSTER = ["P1", "P2", "P3"]


class CountingBridge:
    """Wraps a NAOBridge, recording every say/gaze for the negative test."""

    def __init__(self, inner):
        self._inner = inner
        self.calls = []

    @property
    def mode(self):
        return self._inner.mode

    def say(self, text):
        self.calls.append(f"say:{text}")
        self._inner.say(text)

    def gaze(self, yaw, pitch=0.0, speed=0.2):
        self.calls.append(f"gaze:{yaw},{pitch}")
        self._inner.gaze(yaw, pitch, speed)

    def wake_up(self):
        self.calls.append("wakeUp")
        self._inner.wake_up()

    def rest(self):
        self.calls.append("rest")
        self._inner.rest()


def main():
    parser = argparse.ArgumentParser(description="NAO real-robot smoke test")
    parser.add_argument("--port", type=int, default=9559)
    parser.add_argument("--sdk", default="qi", choices=["qi", "classic", "auto"])
    args = parser.parse_args()
    ip = os.getenv("NAO_IP", "192.168.1.100")

    holder = {}
    results = []

    def step(name, fn):
        t0 = time.time()
        try:
            fn()
            ok, detail = True, ""
        except Exception as e:
            ok, detail = False, f"-> {e}"
        results.append(ok)
        print(f"[{'PASS' if ok else 'FAIL'}] {name} ({time.time() - t0:.1f}s) {detail}")
        return ok

    def s1_connect():
        bridge = NAOBridge(ip=ip, port=args.port, sdk=args.sdk)
        if bridge.mode == "mock":
            raise RuntimeError(
                "MockNAO fallback -- this test requires a REAL robot. Setup hints: "
                "1) pip install qi (NAOqi 2.8+) or pynaoqi (Python 2.7 classic); "
                "2) verify NAO_IP is reachable (ping); "
                "3) confirm the NAOqi broker listens on port 9559."
            )
        holder["bridge"] = CountingBridge(bridge)
        print(f"      bridge mode: {bridge.mode} @ tcp://{ip}:{args.port}")

    def _need_bridge():
        if "bridge" not in holder:
            raise RuntimeError("skipped: step 1 failed (no bridge)")

    def s2_wake():
        _need_bridge()
        holder["bridge"].wake_up()

    def s3_say():
        _need_bridge()
        checker = PermissionChecker(ROSTER)
        checker.grant(Permission.SUMMARIZE, ROSTER)
        holder["guarded"] = __import__("nao_adapter").GuardedNAO(
            checker, holder["bridge"]
        )
        r = holder["guarded"].guarded_summarize("你好，我是主持人机器人")
        if not r.executed:
            raise RuntimeError(f"gate denied: {r.verdict}")

    def s4_gaze():
        _need_bridge()
        b = holder["bridge"]
        b.gaze(-0.96, 0.0, 0.2)
        time.sleep(2.0)
        b.gaze(0.0, 0.3, 0.2)

    def s5_negative():
        _need_bridge()
        guarded = holder["guarded"]
        guarded.checker.record_refusal("P1")
        before = len(holder["bridge"].calls)
        r = guarded.guarded_say("P1，请说说你的看法？", target="P1")
        if r.executed or len(holder["bridge"].calls) != before:
            raise RuntimeError("refusal did NOT block the named prompt")

    step("1. bridge connect (mode != mock)", s1_connect)
    step("2. wakeUp", s2_wake)
    step("3. guarded_summarize TTS", s3_say)
    step("4. gaze left -> neutral", s4_gaze)
    step("5. refusal blocks named prompt", s5_negative)

    passed = sum(results)
    print(f"summary: {passed}/{len(results)} PASS" + ("  -> REST()" if passed < len(results) else ""))
    if holder.get("bridge"):
        if passed < len(results):
            holder["bridge"].rest()
        print("bridge calls:", holder["bridge"].calls)
    sys.exit(0 if passed == len(results) else 1)


if __name__ == "__main__":
    main()
