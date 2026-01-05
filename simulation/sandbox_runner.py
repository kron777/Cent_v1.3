"""
simulation/sandbox_runner.py

Runs isolated simulation sessions for the Synthetic Sentience Hub.

This module:
- coordinates synthetic worlds and tests
- ensures isolation from the live system
- records simulation sessions
- does not alter live cognition or memory

Sandboxing is separation with intent.
"""

import time
import uuid


class SandboxRunner:
    def __init__(self):
        self.sessions = {}
        self.last_session = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Sandbox execution is event-driven.
        """
        pass

    def start_session(self, world):
        """
        Start a new sandbox simulation session.
        """
        if world is None:
            return None

        session_id = str(uuid.uuid4())
        session = {
            "session_id": session_id,
            "world_id": world.get("world_id"),
            "started_at": time.time(),
            "events": [],
            "active": True,
        }

        self.sessions[session_id] = session
        self.last_session = session
        return session

    def record_event(self, session_id, event):
        """
        Record an event within a sandbox session.
        """
        session = self.sessions.get(session_id)
        if not session or not session.get("active"):
            return None

        record = {
            "event": event,
            "timestamp": time.time(),
        }

        session["events"].append(record)
        return record

    def end_session(self, session_id, reason="completed"):
        """
        End a sandbox simulation session.
        """
        session = self.sessions.get(session_id)
        if not session:
            return None

        session["active"] = False
        session["ended_at"] = time.time()
        session["end_reason"] = reason
        return session

    def snapshot(self):
        """
        Return a read-only snapshot of sandbox runner state.
        """
        return {
            "session_count": len(self.sessions),
            "last_session": self.last_session,
        }
#
