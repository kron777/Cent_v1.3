#
"""
memory/episodic_store.py

Stores episodic memory for the Synthetic Sentience Hub.

This module:
- records discrete experiential episodes
- preserves temporal ordering
- supports later recall and reflection
- does not decide what is remembered (that comes earlier)

Episodic memory is lived sequence, not knowledge.
"""

import time


class EpisodicStore:
    def __init__(self, max_episodes=1000):
        self.max_episodes = max_episodes
        self.episodes = []

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Memory storage occurs via record().
        """
        pass

    def record(self, episode):
        """
        Record an episodic memory.
        """
        if episode is None:
            return None

        record = {
            "episode": episode,
            "recorded_at": time.time(),
        }

        self.episodes.append(record)

        # Enforce memory limit (oldest forgotten first)
        if len(self.episodes) > self.max_episodes:
            self.episodes.pop(0)

        return record

    def recall(self, count=1):
        """
        Recall the most recent episodic memories.
        """
        if count <= 0:
            return []

        return self.episodes[-count:]

    def snapshot(self):
        """
        Return a read-only snapshot of episodic memory state.
        """
        return {
            "episode_count": len(self.episodes),
            "max_episodes": self.max_episodes,
        }
