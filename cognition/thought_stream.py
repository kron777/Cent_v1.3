"""
cognition/thought_stream.py

Implements a continuous synthetic stream of thought.

This module:
- generates candidate internal thought tokens
- maintains continuity without storage
- supports drift and interruption
- does not decide, judge, or act

Thought here is motion, not meaning.
"""

import random
import time


class ThoughtStream:
    def __init__(self):
        self.active = True
        self.current_thought = None
        self.age = 0.0
        self.generated_count = 0

    def tick(self, dt):
        """
        Advance the stream of thought.
        """
        if not self.active:
            return None

        self.age += dt

        # Generate a new thought probabilistically
        if self._should_generate():
            self.current_thought = self._generate_thought()
            self.generated_count += 1
            self.age = 0.0

        return self.current_thought

    def _should_generate(self):
        """
        Decide whether to generate a new thought.
        This models drift and spontaneous emergence.
        """
        # Simple stochastic trigger scaled by time
        threshold = 0.5
        return random.random() < min(1.0, self.age * threshold)

    def _generate_thought(self):
        """
        Produce a raw thought token.
        This is intentionally abstract.
        """
        timestamp = time.time()
        return {
            "timestamp": timestamp,
            "token": f"thought_{self.generated_count}",
            "raw": True,
        }

    def suppress(self):
        """
        Suppress the stream temporarily.
        """
        self.active = False

    def resume(self):
        """
        Resume the stream of thought.
        """
        self.active = True

    def snapshot(self):
        """
        Return a read-only snapshot of stream state.
        """
        return {
            "active": self.active,
            "current_thought": self.current_thought,
            "generated_count": self.generated_count,
        }
#
