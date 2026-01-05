"""
identity/continuity_tracker.py

Tracks continuity of the Synthetic Sentience Hub across time.

This module:
- monitors uninterrupted operation
- detects gaps or discontinuities
- records continuity breaks
- does not repair or override breaks

Continuity is observed, not assumed.
"""

import time


class ContinuityTracker:
    def __init__(self):
        self.start_time = time.time()
        self.last_tick_time = self.start_time
        self.discontinuities = []
        self.tick_count = 0

    def tick(self, dt):
        """
        Update continuity tracking.
        """
        now = time.time()
        gap = now - self.last_tick_time

        # Detect abnormal gaps (beyond expected tick drift)
        if gap > dt * 3:
            self._record_discontinuity(gap)

        self.last_tick_time = now
        self.tick_count += 1

    def _record_discontinuity(self, gap):
        """
        Record a detected continuity break.
        """
        record = {
            "timestamp": time.time(),
            "gap_duration": gap,
        }
        self.discontinuities.append(record)

    def snapshot(self):
        """
        Return a read-only snapshot of continuity state.
        """
        return {
            "start_time": self.start_time,
            "tick_count": self.tick_count,
            "discontinuities": self.discontinuities,
            "continuous": len(self.discontinuities) == 0,
        }
#
