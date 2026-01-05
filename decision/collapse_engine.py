"""
decision/collapse_engine.py

Collapses decision space into a single committed option.

This module:
- selects one option from the decision space
- closes alternative futures
- records irreversibility
- does not execute action

Collapse is commitment, not motion.
"""

import time
import random


class CollapseEngine:
    def __init__(self):
        self.last_choice = None
        self.collapse_count = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Collapse occurs via collapse().
        """
        pass

    def collapse(self, decision_space):
        """
        Collapse the decision space into one choice.
        """
        if not decision_space:
            return None

        # Prefer highest relevance, but allow stochasticity
        weighted = sorted(
            decision_space,
            key=lambda c: c.get("drifted_relevance", c.get("relevance", 0.0)),
            reverse=True,
        )

        # Soft randomness: top option most likely, not guaranteed
        choice = weighted[0]
        if len(weighted) > 1 and random.random() < 0.1:
            choice = weighted[1]

        self.last_choice = {
            **choice,
            "collapsed_at": time.time(),
        }

        self.collapse_count += 1
        return self.last_choice

    def snapshot(self):
        """
        Return a read-only snapshot of collapse state.
        """
        return {
            "collapse_count": self.collapse_count,
            "last_choice": self.last_choice,
        }
#
