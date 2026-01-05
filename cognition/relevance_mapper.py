"""
cognition/relevance_mapper.py

Maps candidate thoughts onto relevance signals.

This module:
- receives candidate possibilities
- assigns contextual relevance scores
- does not decide or suppress
- prepares data for judgment systems

Relevance is not truth or value.
It is situational weight.
"""

import random
import time


class RelevanceMapper:
    def __init__(self):
        self.mapped_count = 0
        self.last_mapping = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Mapping occurs on demand via map().
        """
        pass

    def map(self, candidates, context=None):
        """
        Assign relevance signals to candidates.

        context: optional dict of current internal state
        """
        mapped = []

        for candidate in candidates:
            relevance = self._compute_relevance(candidate, context)
            entry = {
                **candidate,
                "relevance": relevance,
                "mapped_at": time.time(),
            }
            mapped.append(entry)
            self.mapped_count += 1

        self.last_mapping = mapped
        return mapped

    def _compute_relevance(self, candidate, context):
        """
        Compute a relevance signal.

        Currently synthetic and stochastic.
        Designed to be replaced or enriched later.
        """
        base = random.random()

        if context and "bias" in context:
            base *= context["bias"]

        return base

    def snapshot(self):
        """
        Return a read-only snapshot of mapper state.
        """
        return {
            "mapped_count": self.mapped_count,
            "last_mapping": self.last_mapping,
        }
#
