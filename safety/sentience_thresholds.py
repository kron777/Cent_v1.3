"""
integration/disconnect_handler.py

Handles disconnection of embodied agents from the Sentience Hub.

This module:
- detects robot disconnection events
- cleans up embodiment references
- preserves cognitive continuity
- does not trigger shutdown or panic

Bodies may leave. The mind remains.
"""

import time


class DisconnectHandler:
    def __init__(self):
        self.disconnections = []
        self.last_disconnect = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Disconnection handling is event-driven.
        """
        pass

    def handle(self, robot_id, reason="unspecified"):
        """
        Handle a robot disconnection event.
        """
        record = {
            "robot_id": robot_id,
            "reason": reason,
            "disconnected_at": time.time(),
        }

        self.disconnections.append(record)
        self.last_disconnect = record
        return record

    def snapshot(self):
        """
        Return a read-only snapshot of disconnection state.
        """
        return {
            "disconnect_count": len(self.disconnections),
            "last_disconnect": self.last_disconnect,
        }
#
