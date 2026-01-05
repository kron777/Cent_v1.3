"""
safety/oversight_hooks.py

Provides oversight hooks for human or external review.

This module:
- exposes internal safety-relevant events
- allows read-only observation
- records oversight access
- does not permit intervention or control

Oversight is visibility, not authority.
"""

import time


class OversightHooks:
    def __init__(self):
        self.access_log = []
        self.last_access = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Oversight access is event-driven.
        """
        pass

    def observe(self, snapshot, observer_id="unknown"):
        """
        Record an oversight observation event.
        """
        record = {
            "observer": observer_id,
            "snapshot": snapshot,
            "observed_at": time.time(),
        }

        self.access_log.append(record)
        self.last_access = record
        return record

    def snapshot(self):
        """
        Return a read-only snapshot of oversight access state.
        """
        return {
            "access_count": len(self.access_log),
            "last_access": self.last_access,
        }
#
