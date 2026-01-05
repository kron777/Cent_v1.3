"""
judgment/evaluator.py

Evaluates candidate thoughts and assigns judgment signals.

This module:
- receives drifted, relevance-mapped candidates
- applies evaluative pressure
- marks candidates as keep / neutral / discard
- does not suppress or commit

Judgment here is assessment, not enforcement.
"""

import time


class Evaluator:
    def __init__(self, keep_threshold=0.6, discard_threshold=0.2):
        """
        keep_threshold: above this relevance, candidates are marked keep
        discard_threshold: below this relevance, candidates are marked discard
        """
        self.keep_threshold = keep_threshold
        self.discard_threshold = discard_threshold
        self.evaluated_count = 0
        self.last_evaluation = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Evaluation is event-driven via evaluate().
        """
        pass

    def evaluate(self, candidates):
        """
        Evaluate candidates and assign judgment labels.
        """
        evaluated = []

        for candidate in candidates:
            score = candidate.get("drifted_relevance", candidate.get("relevance", 0.0))

            if score >= self.keep_threshold:
                judgment = "keep"
            elif score <= self.discard_threshold:
                judgment = "discard"
            else:
                judgment = "neutral"

            entry = {
                **candidate,
                "judgment": judgment,
                "evaluated_at": time.time(),
            }

            evaluated.append(entry)
            self.evaluated_count += 1

        self.last_evaluation = evaluated
        return evaluated

    def snapshot(self):
        """
        Return a read-only snapshot of evaluator state.
        """
        return {
            "keep_threshold": self.keep_threshold,
            "discard_threshold": self.discard_threshold,
            "evaluated_count": self.evaluated_count,
            "last_evaluation": self.last_evaluation,
        }
#
