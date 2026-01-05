"""
decision/path_locking.py

Locks long-term cognitive trajectory after commitment.

This module:
- constrains future option spaces
- biases cognition based on past commitments
- enforces path dependence
- does not make new decisions

Path locking is momentum, not force.
"""

import time


class PathLocking:
    def __init__(self, lock_strength=0.5):
        """
        lock_strength: degree to which past commitments constrain future paths
        (0.0 = no lock, 1.0 = full lock)
        """
        self.lock_strength = max(0.0, min(1.0, lock_strength))
        self.locked_paths = []
        self.last_lock = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        """
        pass

    def lock(self, commitment):
        """
        Lock trajectory based on a commitment.
        """
        if commitment is None:
            return None

        lock = {
            "choice": commitment["choice"],
            "locked_at": time.time(),
            "strength": self.lock_strength,
        }

        self.locked_paths.append(lock)
        self.last_lock = lock
        return lock

    def apply(self, candidates):
        """
        Apply path constraints to incoming candidates.
        """
        if not self.locked_paths or not candidates:
            return candidates

        constrained = []

        for candidate in candidates:
            penalty = 0.0
            for lock in self.locked_paths:
                if candidate.get("source") != lock["choice"].get("source"):
                    penalty += lock["strength"]

            adjusted = {
                **candidate,
                "path_penalty": penalty,
                "path_locked_at": time.time(),
            }
            constrained.append(adjusted)

        return constrained

    def snapshot(self):
        """
        Return a read-only snapshot of path locking state.
        """
        return {
            "lock_strength": self.lock_strength,
            "locked_paths": self.locked_paths,
            "last_lock": self.last_lock,
        }
#
