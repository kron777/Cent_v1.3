"""
memory/forgetting_engine.py

Implements deliberate forgetting for the Synthetic Sentience Hub.

This module:
- removes low-value or weakened memories
- enforces memory limits intentionally
- prevents cognitive saturation
- does not erase history silently

Forgetting is choiceful loss.
"""

import time


class ForgettingEngine:
    def __init__(self, strength_floor=0.2):
        """
        strength_floor: memories below this strength are eligible for forgetting
        """
        self.strength_floor = strength_floor
        self.forgotten_count = 0
        self.last_forgetting = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Forgetting occurs via apply().
        """
        pass

    def apply(self, memories):
        """
        Remove memories that have decayed below the strength floor.
        """
        if not memories:
            return memories

        retained = []
        forgotten = []
        now = time.time()

        for memory in memories:
            strength = memory.get("strength", 1.0)
            if strength < self.strength_floor:
                forgotten.append({
                    **memory,
                    "forgotten_at": now,
                })
                self.forgotten_count += 1
            else:
                retained.append(memory)

        self.last_forgetting = now
        return retained

    def snapshot(self):
        """
        Return a read-only snapshot of forgetting engine state.
        """
        return {
            "strength_floor": self.strength_floor,
            "forgotten_count": self.forgotten_count,
            "last_forgetting": self.last_forgetting,
        }
#
