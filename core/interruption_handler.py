"""
core/interruption_handler.py

Handles interruptions as meaningful events, not errors.

This module:
- detects external or internal interruption signals
- records interruption context and timing
- distinguishes interruption from shutdown
- does not erase state or assume recovery

Interruption is a fact of existence, not a failure.
"""

import time


class InterruptionHandler:
    def __init__(self):
        self.interruptions = []
        self.last_interruption = None
        self.interrupted = False

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Interruption handling is event-driven.
        """
        pass

    def signal(self, source="unknown", reason="unspecified"):
        """
        Register an interruption signal.

        source: origin of interruption (external, internal, system)
        reason: descriptive cause
        """
        event = {
            "source": source,
            "reason": reason,
            "timestamp": time.time(),
        }

        self.interruptions.append(event)
        self.last_interruption = event
        self.interrupted = True
        return event

    def clear(self):
        """
        Clear interruption state without erasing history.
        """
        self.interrupted = False

    def snapshot(self):
        """
        Return a read-only snapshot of interruption state.
        """
        return {
            "interrupted": self.interrupted,
            "interruption_count": len(self.interruptions),
            "last_interruption": self.last_interruption,
        }
