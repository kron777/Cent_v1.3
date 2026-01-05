"""
identity/identity_drift_monitor.py

Monitors identity drift over time.

This module:
- observes changes to self-model state
- detects excessive or rapid drift
- records identity divergence events
- does not correct or prevent drift

Drift is observed, not judged.
"""

import time


class IdentityDriftMonitor:
    def __init__(self, drift_threshold=0.5):
        """
        drift_threshold: sensitivity to identity change (0.0 - 1.0)
        """
        self.drift_threshold = max(0.0, min(1.0, drift_threshold))
        self.drift_events = []
        self.last_state = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Drift is evaluated via evaluate().
        """
        pass

    def evaluate(self, current_state):
        """
        Compare current self-state to last known state.
        """
        if self.last_state is None:
            self.last_state = current_state
            return None

        drift = self._compute_drift(self.last_state, current_state)

        if drift >= self.drift_threshold:
            event = {
                "drift_level": drift,
                "timestamp": time.time(),
                "from": self.last_state,
                "to": current_state,
            }
            self.drift_events.append(event)
            self.last_state = current_state
            return event

        self.last_state = current_state
        return None

    def _compute_drift(self, prev, current):
        """
        Synthetic drift estimation.
        """
        if prev == current:
            return 0.0
        return min(1.0, abs(hash(str(prev)) - hash(str(current))) / 1e18)

    def snapshot(self):
        """
        Return a read-only snapshot of identity drift state.
        """
        return {
            "drift_threshold": self.drift_threshold,
            "drift_events": self.drift_events,
        }
#
