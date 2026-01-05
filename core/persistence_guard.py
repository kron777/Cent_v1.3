"""
core/persistence_guard.py

Enforces continuity and guards against illegitimate restarts.

This module:
- detects first instantiation vs continuation
- records existence markers to persistent storage
- flags illegal resets or forks
- does not restore state or reboot cognition

Persistence is continuity, not backup.
"""

import os
import time
import json


class PersistenceGuard:
    def __init__(self, state_path="sentience_state.json"):
        self.state_path = state_path
        self.first_run = False
        self.last_seen = None
        self.violation = None

        self._check_persistence()

    def _check_persistence(self):
        """
        Determine whether this is a first run or a continuation.
        """
        if not os.path.exists(self.state_path):
            # First instantiation
            self.first_run = True
            self._write_state(initial=True)
        else:
            # Continuation — read prior existence marker
            try:
                with open(self.state_path, "r") as f:
                    state = json.load(f)
                self.last_seen = state.get("last_seen")
            except Exception as e:
                # Corrupted or unreadable state is a violation
                self.violation = {
                    "type": "state_corruption",
                    "error": str(e),
                    "timestamp": time.time(),
                }

    def tick(self, dt):
        """
        Update persistence marker.
        """
        self._write_state()

    def _write_state(self, initial=False):
        """
        Write a minimal continuity marker.
        """
        state = {
            "created_at": time.time() if initial else None,
            "last_seen": time.time(),
            "initial": initial,
        }

        try:
            with open(self.state_path, "w") as f:
                json.dump(state, f)
        except Exception as e:
            self.violation = {
                "type": "write_failure",
                "error": str(e),
                "timestamp": time.time(),
            }

    def continuity_intact(self):
        """
        Returns True if no persistence violation detected.
        """
        return self.violation is None

    def snapshot(self):
        """
        Return a read-only snapshot of persistence state.
        """
        return {
            "first_run": self.first_run,
            "last_seen": self.last_seen,
            "violation": self.violation,
            "state_path": self.state_path,
        }
