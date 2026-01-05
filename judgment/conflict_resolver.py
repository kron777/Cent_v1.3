"""
judgment/conflict_resolver.py

Resolves conflicts between competing candidates.

This module:
- detects contention among retained candidates
- applies resolution pressure
- reduces cognitive overload
- does not make final decisions

Conflict resolution is constraint management, not choice.
"""

import time


class ConflictResolver:
    def __init__(self):
        self.resolution_count = 0
        self.last_resolution = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Resolution is event-driven via resolve().
        """
        pass

    def resolve(self, candidates):
        """
        Apply conflict resolution pressure.

        Strategy:
        - If multiple 'keep' candidates exist,
          softly down-weight lower relevance ones.
        """
        if not candidates:
            return candidates

        # Identify keep candidates
        keepers = [c for c in candidates if c.get("judgment") == "keep"]

        if len(keepers) <= 1:
            return candidates

        # Sort by relevance descending
        sorted_keepers = sorted(
            keepers,
            key=lambda c: c.get("drifted_relevance", c.get("relevance", 0.0)),
            reverse=True,
        )

        # Apply penalty to all but strongest
        strongest = sorted_keepers[0]
        weakened = []

        for candidate in candidates:
            if candidate is strongest:
                weakened.append(candidate)
            elif candidate in sorted_keepers:
                weakened.append({
                    **candidate,
                    "conflict_penalty": 0.1,
                    "conflict_resolved_at": time.time(),
                })
                self.resolution_count += 1
            else:
                weakened.append(candidate)

        self.last_resolution = weakened
        return weakened

    def snapshot(self):
        """
        Return a read-only snapshot of conflict resolution state.
        """
        return {
            "resolution_count": self.resolution_count,
            "last_resolution": self.last_resolution,
        }
#
