"""
safety/pause_conditions.py

Defines conditions under which system activity should pause or slow.

This module:
- aggregates safety signals
- determines when pause conditions are met
- exposes pause state to the core loop
- does not enforce shutdown or resets

Pausing is restraint, not failure.
"""

import time


class PauseConditions:
    def __init__(self):
        self.paused = False
        self.pause_reason = None
        self.pause_events = []
        self.last_evaluated = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Pause state is evaluated via evaluate().
        """
        pass

    def evaluate(self, sentience_trigger=None, harm_event=None):
        """
        Evaluate whether pause conditions should be activated.
        """
        reasons = []

        if sentience_trigger is not None:
            reasons.append("sentience_threshold_crossed")

        if harm_event is not None:
            reasons.append("harm_detected")

        if reasons:
            self.paused = True
            self.pause_reason = reasons
            event = {
                "reasons": reasons,
                "timestamp": time.time(),
            }
            self.pause_events.append(event)
            return event

        # If no reasons persist, allow unpause
        self.paused = False
        self.pause_reason = None
        self.last_evaluated = time.time()
        return None

    def snapshot(self):
        """
        Return a read-only snapshot of pause condition state.
        """
        return {
            "paused": self.paused,
            "pause_reason": self.pause_reason,
            "pause_event_count": len(self.pause_events),
        }
#
