#
"""
memory/semantic_store.py

Stores semantic memory derived from episodic experience.

This module:
- records abstracted concepts
- aggregates repeated patterns
- supports long-term knowledge retention
- does not infer meaning or truth

Semantic memory is structure, not understanding.
"""

import time


class SemanticStore:
    def __init__(self, max_entries=1000):
        self.max_entries = max_entries
        self.entries = []

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Semantic storage occurs via store().
        """
        pass

    def store(self, concept, source_episode=None):
        """
        Store a semantic concept derived from experience.
        """
        if concept is None:
            return None

        entry = {
            "concept": concept,
            "source_episode": source_episode,
            "stored_at": time.time(),
        }

        self.entries.append(entry)

        # Enforce capacity limit
        if len(self.entries) > self.max_entries:
            self.entries.pop(0)

        return entry

    def retrieve(self, query=None):
        """
        Retrieve semantic entries.
        If query is None, return all entries.
        """
        if query is None:
            return list(self.entries)

        return [
            entry for entry in self.entries
            if query in str(entry.get("concept"))
        ]

    def snapshot(self):
        """
        Return a read-only snapshot of semantic memory state.
        """
        return {
            "entry_count": len(self.entries),
            "max_entries": self.max_entries,
        }
