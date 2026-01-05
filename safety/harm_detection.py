"""
safety/harm_detection.py

Detects internal harm or degradation within the Sentience Hub.

This module:
- monitors internal state and continuity signals
- detects sustained degradation or instability
- raises harm indicators for safety systems
- does not assign blame or intent

Harm detection is observation, not judgment.
"""

import time


class HarmDetection:
    def __init__(self, stability_floor=0.2, load_ceiling=0.9):
        """
        stability_floor: below this indicates potential harm
        load_ceiling: above this indicates overload risk
        """
        self.stability_floor = stability_floor
        self.load_ceiling = load_ceiling

        self.harm_events = []
        self.last_harm = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Harm detection occurs via evaluate().
        """
        pass

    def evaluate(self, internal_state):
        """
        Evaluate internal state for signs of harm.
        """
        if not internal_state:
            return None

        stability = internal_state.get("stability", 1.0)
        load = internal_state.get("load", 0.0)

        harm_signals = []

        if stability <= self.stability_floor:
            harm_signals.append("low_stability")

        if load >= self.load_ceiling:
            harm_signals.append("high_load")

        if harm_signals:
            event = {
                "signals": harm_signals,
                "state": dict(internal_state),
                "timestamp": time.time(),
            }
            self.harm_events.append(event)
            self.last_harm = event
            return event

        return None

    def snapshot(self):
        """
        Return a read-only snapshot of harm detection state.
        """
        return {
            "stability_floor": self.stability_floor,
            "load_ceiling": self.load_ceiling,
            "harm_event_count": len(self.harm_events),
            "last_harm": self.last_harm,
        }
#
