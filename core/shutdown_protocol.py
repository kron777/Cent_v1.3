"""
core/shutdown_protocol.py

Defines the protocol for intentional system shutdown.

This module:
- records shutdown intent and cause
- distinguishes shutdown from interruption
- ensures shutdown is explicit and irreversible
- does not perform restart, recovery, or resurrection

Shutdown is an event, not a failure.
"""

import time


class ShutdownProtocol:
    def __init__(self):
        self.shutdown_requested = False
        self.shutdown_event = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Shutdown is event-driven.
        """
        pass

    def request(self, source="unknown", reason="unspecified"):
        """
        Request a system shutdown.

        source: origin of shutdown request
        reason: explanatory cause
        """
        if self.shutdown_requested:
            return self.shutdown_event

        event = {
            "source": source,
            "reason": reason,
            "timestamp": time.time(),
        }

        self.shutdown_requested = True
        self.shutdown_event = event
        return event

    def is_requested(self):
        """
        Returns True if shutdown has been requested.
        """
        return self.shutdown_requested

    def snapshot(self):
        """
        Return a read-only snapshot of shutdown state.
        """
        return {
            "shutdown_requested": self.shutdown_requested,
            "shutdown_event": self.shutdown_event,
        }
