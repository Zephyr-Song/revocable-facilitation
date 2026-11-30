"""HTTP control server for the Revocable Facilitation Authority experiment.

Standard library only. Serves:
  - src/web/control.html  (participant phones, one per member)
  - src/web/display.html  (shared wall display)

All robot interventions and authority transitions flow through
PermissionChecker; when src/facilitator_agent.py is available a
SessionController is used, otherwise the server degrades to a
checker-only mode where the handle_* routes operate directly on the
checker and tick() is a no-op.

Privacy invariant: /api/state and the display must NEVER carry member
identifiers from private events. sanitize_public() enforces this by
dropping any event dict that contains a "member" key.
"""

from __future__ import annotations

import json
import os
import sys
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

from permission_checker import AuthorityState, Permission, PermissionChecker
from nao_adapter import NAOBridge

_WEB_DIR = os.path.join(_HERE, "web")


# ----------------------------------------------------------------------
# Public payload privacy filter
# ----------------------------------------------------------------------
def sanitize_public(events: list[dict]) -> list[dict]:
    """Drop any event containing a member identifier (defense in depth).

    Public events produced by the checker should already be member-free,
    but we never trust that alone: anything with a "member" key is removed
    here before it can reach /api/state or the display.
    """
    safe = []
    for e in events:
        if not isinstance(e, dict):
            continue
        if "member" in e:
            # Should never happen on a public event; refuse to forward it.
            continue
        clean = {k: v for k, v in e.items() if k != "member"}
        safe.append(clean)
    return safe


# ----------------------------------------------------------------------
# Application state (single session)
# ----------------------------------------------------------------------
class App:
    def __init__(self, roster: list[str]):
        self.checker = PermissionChecker(roster, clock=time.time)
        self.roster = list(roster)
        self.lock = threading.Lock()

        # Local mirrors used for the per-member private view. They only
        # ever answer "what did *I* do" and are keyed by the member in the
        # request URL, so they cannot leak across members.
        self.votes: dict[str, dict[str, bool]] = {p.value: {} for p in Permission}
        self.restore_votes: dict[str, dict[str, bool]] = {p.value: {} for p in Permission}
        self.refusals: set[str] = set()

        # Optional session controller (facilitator_agent.py, parallel work).
        self.controller = None
        self._build_controller()

    def _build_controller(self) -> None:
        """Lazily import facilitator_agent; degrade gracefully if absent."""
        try:
            from facilitator_agent import SessionController  # type: ignore
        except ImportError as exc:
            print(
                f"[server] facilitator_agent unavailable ({exc}); "
                "running in checker-only mode.",
                flush=True,
            )
            return
        try:
            bridge = NAOBridge(sdk=os.getenv("NAO_SDK", "mock"))
            self.controller = SessionController(
                # Pass the raw bridge: SessionController wraps it in its own
                # GuardedNAO around the SAME checker. Passing a GuardedNAO
                # here would double-wrap and break say/gaze dispatch.
                checker=self.checker, nao_bridge=bridge, llm=None, trigger=None
            )
            print("[server] SessionController loaded.", flush=True)
        except Exception as exc:  # defensive: keep the server usable
            self.controller = None
            print(
                f"[server] SessionController construction failed ({exc}); "
                "running in checker-only mode.",
                flush=True,
            )

    # ---------------- route handlers ----------------
    def handle_vote(self, member: str, permission: str, approve: bool) -> dict:
        perm = self._parse_permission(permission)
        self._assert_member(member)
        with self.lock:
            self.votes[perm.value][member] = bool(approve)
        if self.controller:
            return self.controller.handle_vote(member, perm.value, bool(approve))
        # Checker-only mode: grant() itself enforces unanimity and logs
        # the attempt/failure privately.
        approvals = [m for m, v in self.votes[perm.value].items() if v]
        granted = self.checker.grant(perm, approvals)
        return {"ok": True, "granted": granted}

    def handle_restore(self, member: str, permission: str, approve: bool) -> dict:
        perm = self._parse_permission(permission)
        self._assert_member(member)
        with self.lock:
            self.restore_votes[perm.value][member] = bool(approve)
        if self.controller:
            return self.controller.handle_restore_vote(member, perm.value, bool(approve))
        state = self.checker.state_of(perm)
        if state not in (AuthorityState.PAUSED, AuthorityState.REVOKED):
            return {"ok": False, "error": "permission is not paused or revoked"}
        approvals = [m for m, v in self.restore_votes[perm.value].items() if v]
        restored = self.checker.restore(perm, approvals)
        return {"ok": True, "restored": restored}

    def handle_challenge(self, member: str, permission: str) -> dict:
        perm = self._parse_permission(permission)
        self._assert_member(member)
        if self.controller:
            return self.controller.handle_challenge(member, perm.value)
        ok = self.checker.challenge(perm, member)
        return {"ok": ok}

    def handle_revoke(self, member: str, permission: str) -> dict:
        perm = self._parse_permission(permission)
        self._assert_member(member)
        if self.controller:
            return self.controller.handle_revoke(member, perm.value)
        ok = self.checker.revoke(perm, member)
        return {"ok": ok}

    def handle_refusal(self, member: str, on: bool) -> dict:
        self._assert_member(member)
        with self.lock:
            if on:
                self.refusals.add(member)
            else:
                self.refusals.discard(member)
        if self.controller:
            return self.controller.handle_refusal(member, bool(on))
        # These are "private" in event-visibility terms, not callable-name
        # terms; the checker API for refusal is record_/clear_refusal.
        if on:
            self.checker.record_refusal(member)
        else:
            self.checker.clear_refusal(member)
        return {"ok": True}

    def handle_contribution(self, member: str, text: str) -> dict:
        self._assert_member(member)
        if self.controller:
            return self.controller.handle_contribution(member, text)
        self.checker.submit_written_contribution(member, text)
        return {"ok": True}

    def tick(self, now: float) -> None:
        if self.controller:
            self.controller.tick(now)

    def start_t2(self) -> dict:
        """Reset the intervention clock: W1-W4 now run from *this* moment.

        W1=T2+150s, W2=+300s, W3=+480s, W4=+720s (nao-protocol.md §3).
        Without this, a ScriptedTrigger with the default offset would fire
        all four windows the instant the server starts.
        """
        if self.controller is None:
            return {"ok": False, "error": "no session controller"}
        trig = getattr(self.controller, "trigger", None)
        if trig is None or not hasattr(trig, "t2_offset_seconds"):
            return {"ok": False, "error": "trigger does not support T2 reset"}
        now = time.time()
        trig.t2_offset_seconds = now
        fired = getattr(trig, "_fired", None)
        if isinstance(fired, set):
            fired.clear()
        return {"ok": True, "t2_started_at": now}

    # ---------------- views ----------------
    def public_state(self) -> dict:
        events_src = (
            self.controller.public_events() if self.controller else self.checker.public_events()
        )
        events = sanitize_public(events_src)[-50:]
        return {
            "permissions": {p.value: self.checker.state_of(p).value for p in Permission},
            "public_events": events,
            "refusing_count": len(self.refusals),
            "mode": "controller" if self.controller else "checker_only",
        }

    def private_state(self, member: str) -> dict:
        self._assert_member(member)
        with self.lock:
            return {
                "member": member,
                "votes": {
                    p.value: self.votes[p.value].get(member) for p in Permission
                },
                "restore_votes": {
                    p.value: self.restore_votes[p.value].get(member) for p in Permission
                },
                "refusal_on": member in self.refusals,
            }

    # ---------------- helpers ----------------
    def _parse_permission(self, value: str) -> Permission:
        for p in Permission:
            if p.value == value or p.name == value:
                return p
        raise ValueError(f"unknown permission: {value}")

    def _assert_member(self, member: str) -> None:
        if member not in self.roster:
            raise ValueError(f"unknown member: {member}")


APP: App  # set in main()


# ----------------------------------------------------------------------
# HTTP layer
# ----------------------------------------------------------------------
class Handler(BaseHTTPRequestHandler):
    server_version = "RFA/1.0"

    # ---- plumbing ----
    def _cors(self) -> None:
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")

    def _json(self, code: int, payload: dict) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self._cors()
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _file(self, path: str) -> None:
        try:
            with open(path, "rb") as f:
                body = f.read()
        except OSError:
            self._json(404, {"error": "not found"})
            return
        self.send_response(200)
        self._cors()
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _body(self) -> dict:
        length = int(self.headers.get("Content-Length", "0") or 0)
        if length <= 0:
            return {}
        raw = self.rfile.read(length)
        try:
            data = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise ValueError("invalid JSON body")
        if not isinstance(data, dict):
            raise ValueError("JSON body must be an object")
        return data

    def log_message(self, fmt: str, *args) -> None:  # one line per request
        sys.stdout.write(
            f"[{time.strftime('%H:%M:%S')}] {self.client_address[0]} "
            f"{fmt % args}\n"
        )
        sys.stdout.flush()

    # ---- routes ----
    def do_OPTIONS(self) -> None:
        self.send_response(204)
        self._cors()
        self.send_header("Content-Length", "0")
        self.end_headers()

    def do_GET(self) -> None:
        path = urlparse(self.path).path.rstrip("/") or "/"
        try:
            if path == "/":
                self._file(os.path.join(_WEB_DIR, "control.html"))
            elif path == "/display":
                self._file(os.path.join(_WEB_DIR, "display.html"))
            elif path == "/api/state":
                self._json(200, APP.public_state())
            elif path.startswith("/api/private/"):
                member = path.rsplit("/", 1)[-1]
                try:
                    self._json(200, APP.private_state(member))
                except ValueError as exc:
                    self._json(404, {"error": str(exc)})
            else:
                self._json(404, {"error": "not found"})
        except Exception as exc:  # never crash the server thread
            self._json(500, {"error": str(exc)})

    def do_POST(self) -> None:
        path = urlparse(self.path).path.rstrip("/")
        try:
            data = self._body()
            member = data.get("member", "")
            permission = data.get("permission", "")
            out = None
            if path == "/api/vote":
                out = APP.handle_vote(member, permission, bool(data.get("approve")))
            elif path == "/api/restore":
                out = APP.handle_restore(member, permission, bool(data.get("approve")))
            elif path == "/api/challenge":
                out = APP.handle_challenge(member, permission)
            elif path == "/api/revoke":
                out = APP.handle_revoke(member, permission)
            elif path == "/api/refusal":
                out = APP.handle_refusal(member, bool(data.get("on")))
            elif path == "/api/contribution":
                out = APP.handle_contribution(member, str(data.get("text", "")))
            elif path == "/api/t2":
                out = APP.start_t2()
            else:
                self._json(404, {"error": "not found"})
                return
            self._json(200, out if out is not None else {"ok": True})
        except ValueError as exc:
            self._json(400, {"error": str(exc)})
        except Exception as exc:
            self._json(500, {"error": str(exc)})


def _tick_loop(app: App) -> None:
    while True:
        try:
            app.tick(time.time())
        except Exception as exc:
            print(f"[server] tick error: {exc}", flush=True)
        time.sleep(1.0)


def main() -> None:
    global APP
    port = int(os.getenv("PORT", "8765"))
    roster = [m.strip() for m in os.getenv("ROSTER", "P1,P2,P3").split(",") if m.strip()]
    APP = App(roster)
    threading.Thread(target=_tick_loop, args=(APP,), daemon=True).start()
    server = ThreadingHTTPServer(("0.0.0.0", port), Handler)
    print(f"[server] RFA control server on 0.0.0.0:{port} roster={roster}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.shutdown()


if __name__ == "__main__":
    main()
