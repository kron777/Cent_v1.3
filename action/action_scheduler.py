"""
action/action_scheduler.py

Schedules intents for execution readiness.

This module:
- receives encoded intent
- applies timing and gating constraints
- queues intent for execution eligibility
- does not execute actions

Scheduling is permission, not movement.
"""

import time
from collections import deque


class ActionScheduler:
    def __init__(self):
        self.queue = deque()
        self.last_scheduled = None
        self.scheduled_count = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Scheduler advances implicitly with time.
        """
        pass

    def schedule(self, intent, delay=0.0):
        """
        Schedule an intent for future execution eligibility.
        """
        if intent is None:
            return None

        scheduled = {
            "intent": intent,
            "scheduled_at": time.time(),
            "execute_after": time.time() + delay,
            "ready": False,
        }

        self.queue.append(scheduled)
        self.last_scheduled = scheduled
        self.scheduled_count += 1
        return scheduled

    def next_ready(self):
        """
        Return the next intent that is ready for execution.
        """
        now = time.time()

        if not self.queue:
            return None

        candidate = self.queue[0]

        if now >= candidate["execute_after"]:
            candidate["ready"] = True
            return self.queue.popleft()

        return None

    def snapshot(self):
        """
        Return a read-only snapshot of scheduler state.
        """
        return {
            "queued": len(self.queue),
            "scheduled_count": self.scheduled_count,
            "last_scheduled": self.last_scheduled,
        }
#
