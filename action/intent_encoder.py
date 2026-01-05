"""
action/intent_encoder.py

Encodes committed decisions into actionable intent.

This module:
- translates commitments into intent structures
- preserves context and constraints
- prepares actions without executing them
- exposes intent to downstream action systems

Intent is readiness, not movement.
"""

import time


class IntentEncoder:
    def __init__(self):
        self.last_intent = None
        self.intent_count = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Intent is generated via encode().
        """
        pass

    def encode(self, commitment):
        """
        Encode a commitment into an intent object.
        """
        if commitment is None:
            return None

        intent = {
            "source_choice": commitment["choice"],
            "committed_at": commitment["committed_at"],
            "encoded_at": time.time(),
            "duration": commitment.get("duration", 0.0),
            "constraints": self._extract_constraints(commitment),
        }

        self.last_intent = intent
        self.intent_count += 1
        return intent

    def _extract_constraints(self, commitment):
        """
        Derive constraints from commitment history.
        """
        constraints = {
            "reversible": False,
            "priority": "normal",
        }

        if commitment.get("duration", 0.0) > 5.0:
            constraints["priority"] = "high"

        return constraints

    def snapshot(self):
        """
        Return a read-only snapshot of intent encoding state.
        """
        return {
            "intent_count": self.intent_count,
            "last_intent": self.last_intent,
        }
#
