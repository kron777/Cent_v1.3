"""
valence/internal_state_monitor.py

Monitors internal system state relevant to synthetic valence.

This module:
- tracks internal stability signals
- detects strain, overload, or degradation
- exposes state gradients to valuation systems
- does not assign meaning or emotion

Valence begins as condition awareness.
"""

import time


class InternalStateMonitor:
    def __init__(self):
        self.state = {
            "stability": 1.0,   # 1.0 = stable, 0.0 = unstable
            "load": 0.0,        # internal cognitive pressure
        }
        self.last_update = time.time()
        self.history = []

    def tick(self, dt):
        """
        Update internal state over time.
        """
        # Natural recovery toward stability
        self.state["stability"] = min(1.0, self.state["stability"] + dt * 0.01)
        self.last_update = time.time()

    def update(self, load_delta=0.0, instability_delta=0.0):
        """
        Apply changes to internal state.
        """
        self.state["load"] = max(0.0, self.state["load"] + load_delta)
        self.state["stability"] = max(
            0.0,
            min(1.0, self.state["stability"] - instability_delta),
        )

        record = {
            "state": dict(self.state),
            "updated_at": time.time(),
        }

        self.history.append(record)
        self.last_update = record["updated_at"]
        return record

    def snapshot(self):
        """
        Return a read-only snapshot of internal state.
        """
        return {
            "state": dict(self.state),
            "last_update": self.last_update,
            "history_length": len(self.history),
        }
#
