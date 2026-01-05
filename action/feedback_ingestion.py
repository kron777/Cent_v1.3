"""
action/feedback_ingestion.py

Ingests feedback from executed actions or external systems.

This module:
- receives outcome data from the environment or robots
- records raw feedback without judgment
- forwards signals to learning and regret systems
- does not evaluate or respond

Feedback is information, not meaning.
"""

import time


class FeedbackIngestion:
    def __init__(self):
        self.feedback_count = 0
        self.last_feedback = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Feedback arrives asynchronously via ingest().
        """
        pass

    def ingest(self, feedback):
        """
        Ingest raw feedback from action execution.

        feedback: dict describing observed outcome
        """
        if feedback is None:
            return None

        record = {
            "feedback": feedback,
            "ingested_at": time.time(),
        }

        self.last_feedback = record
        self.feedback_count += 1
        return record

    def snapshot(self):
        """
        Return a read-only snapshot of feedback ingestion state.
        """
        return {
            "feedback_count": self.feedback_count,
            "last_feedback": self.last_feedback,
        }
#
