"""
memory/consolidation.py

Consolidates episodic memory into stable long-term form.

This module:
- selects memories for consolidation
- strengthens retained memories
- bridges episodic and semantic layers
- does not decide initial storage

Consolidation is survival, not recording.
"""

import time


class Consolidation:
    def __init__(self, strength_threshold=0.5):
        """
        strength_threshold: minimum strength required for consolidation
        """
        self.strength_threshold = strength_threshold
        self.consolidated_count = 0
        self.last_consolidation = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Consolidation occurs via consolidate().
        """
        pass

    def consolidate(self, episodic_memories):
        """
        Select and strengthen memories for long-term retention.
        """
        if not episodic_memories:
            return []

        consolidated = []
        now = time.time()

        for memory in episodic_memories:
            strength = memory.get("strength", 1.0)

            if strength >= self.strength_threshold:
                entry = {
                    **memory,
                    "strength": min(1.0, strength + 0.1),
                    "consolidated_at": now,
                }
                consolidated.append(entry)
                self.consolidated_count += 1

        self.last_consolidation = now
        return consolidated

    def snapshot(self):
        """
        Return a read-only snapshot of consolidation state.
        """
        return {
            "strength_threshold": self.strength_threshold,
            "consolidated_count": self.consolidated_count,
            "last_consolidation": self.last_consolidation,
        }
#
