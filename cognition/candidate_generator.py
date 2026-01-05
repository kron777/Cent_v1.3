"""
cognition/candidate_generator.py

Expands raw thought tokens into candidate possibilities.

This module:
- receives raw thoughts
- generates multiple candidate continuations
- does not evaluate or rank them
- feeds possibility forward to later stages

This is imagination without preference.
"""

import random
import time


class CandidateGenerator:
    def __init__(self, max_candidates=5):
        self.max_candidates = max_candidates
        self.last_input = None
        self.generated_total = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Candidate generation is event-driven via generate().
        """
        pass

    def generate(self, thought):
        """
        Generate candidate continuations from a raw thought.
        """
        if thought is None:
            return []

        self.last_input = thought
        candidates = []

        count = random.randint(1, self.max_candidates)

        for i in range(count):
            candidate = {
                "source": thought["token"],
                "candidate_id": f"{thought['token']}_cand_{i}",
                "timestamp": time.time(),
                "variation": random.random(),
            }
            candidates.append(candidate)
            self.generated_total += 1

        return candidates

    def snapshot(self):
        """
        Return a read-only snapshot of generator state.
        """
        return {
            "max_candidates": self.max_candidates,
            "generated_total": self.generated_total,
            "last_input": self.last_input,
        }
#
