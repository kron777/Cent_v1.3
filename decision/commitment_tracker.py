"""
decision/commitment_tracker.py

Tracks ongoing commitments resulting from collapsed decisions.

This module:
- records active commitments
- enforces persistence over time
- prevents immediate reversal
- exposes commitment pressure to later systems

Commitment is memory-with-obligation.
"""

import time


class CommitmentTracker:
    def __init__(self):
        self.active_commitment = None
        self.commitment_history = []

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Commitment pressure accumulates over time.
        """
        if self.active_commitment:
            self.active_commitment["duration"] += dt

    def commit(self, collapsed_choice):
        """
        Register a new commitment.
        """
        if collapsed_choice is None:
            return None

        commitment = {
            "choice": collapsed_choice,
            "committed_at": time.time(),
            "duration": 0.0,
            "released": False,
        }

        self.active_commitment = commitment
        self.commitment_history.append(commitment)
        return commitment

    def release(self, reason="unspecified"):
        """
        Release the current commitment.
        """
        if self.active_commitment:
            self.active_commitment["released"] = True
            self.active_commitment["release_reason"] = reason
            self.active_commitment["released_at"] = time.time()
            self.active_commitment = None

    def snapshot(self):
        """
        Return a read-only snapshot of commitment state.
        """
        return {
            "active_commitment": self.active_commitment,
            "commitment_history": self.commitment_history,
        }
#
