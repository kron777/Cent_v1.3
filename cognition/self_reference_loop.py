"""
cognition/self_reference_loop.py

Implements a minimal self-referential loop.

This module:
- observes internal cognitive activity
- generates meta-signals about thought flow
- does not judge or act
- introduces "about itself" structure

This is reflection, not selfhood.
"""

import time


class SelfReferenceLoop:
    def __init__(self):
        self.last_observation = None
        self.observation_count = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Observation is event-driven via observe().
        """
        pass

    def observe(self, thought, candidates=None):
        """
        Observe internal cognitive artifacts.
        """
        observation = {
            "timestamp": time.time(),
            "thought_present": thought is not None,
            "candidate_count": len(candidates) if candidates else 0,
        }

        self.last_observation = observation
        self.observation_count += 1

        return observation

    def snapshot(self):
        """
        Return a read-only snapshot of self-referential state.
        """
        return {
            "last_observation": self.last_observation,
            "observation_count": self.observation_count,
        }
#
