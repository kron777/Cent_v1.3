"""
memory/decay_manager.py

Manages decay of stored memories over time.

This module:
- applies gradual weakening to memory entries
- prevents permanent fixation
- supports forgetting as a continuous process
- does not decide what is remembered initially

Decay is erosion, not erasure.
"""

import time


class DecayManager:
    def __init__(self, decay_rate=0.001):
        """
        decay_rate: rate at which memory strength decays per second
        """
        self.decay_rate = decay_rate
        self.last_decay = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Decay is applied via apply().
        """
        pass

    def apply(self, memories):
        """
        Apply decay to a list of memory records.
        """
        if not memories:
            return memories

        decayed = []
        now = time.time()

        for memory in memories:
            strength = memory.get("strength", 1.0)
            new_strength = max(0.0, strength - self.decay_rate)

            entry = {
                **memory,
                "strength": new_strength,
                "decayed_at": now,
            }

            decayed.append(entry)

        self.last_decay = now
        return decayed

    def snapshot(self):
        """
        Return a read-only snapshot of decay manager state.
        """
        return {
            "decay_rate": self.decay_rate,
            "last_decay": self.last_decay,
        }
#
