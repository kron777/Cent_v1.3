"""
core/clock.py

Authoritative timekeeper for the Synthetic Sentience Hub.

This module:
- provides monotonic time
- tracks uptime
- computes stable delta-time (dt)
- resists system clock jumps

This is temporal grounding, not scheduling.
"""

import time


class Clock:
    def __init__(self):
        # Monotonic reference (immune to system clock changes)
        self._start_monotonic = time.monotonic()
        self._last_tick = self._start_monotonic

        # Public state
        self.uptime = 0.0
        self.dt = 0.0
        self.tick_count = 0

    def tick(self):
        """
        Advance the clock by one tick.
        Must be called exactly once per main loop iteration.
        """
        now = time.monotonic()
        self.dt = now - self._last_tick
        self._last_tick = now

        self.uptime = now - self._start_monotonic
        self.tick_count += 1

        return self.dt

    def snapshot(self):
        """
        Return a read-only snapshot of current time state.
        """
        return {
            "uptime": self.uptime,
            "dt": self.dt,
            "tick_count": self.tick_count,
        }
#
