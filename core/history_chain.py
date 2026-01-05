"""
history_chain.py

Maintains an irreversible hash chain of system snapshots.

Purpose:
- Enforce path-dependent history
- Prevent silent state rewriting
- Provide structural continuity without narrative memory

This version is backward-compatible with earlier chain schemas.
"""

import os
import json
import hashlib
import time


CHAIN_FILE = "history_chain.json"


class HistoryChain:
    def __init__(self, base_path="."):
        self.base_path = base_path
        self.chain_path = os.path.join(self.base_path, CHAIN_FILE)
        self._chain = []
        self._load_or_init()

    # ------------------------
    # Initialization
    # ------------------------

    def _load_or_init(self):
        if os.path.exists(self.chain_path):
            self._load()
        else:
            self._init_chain()

    def _init_chain(self):
        genesis = {
            "timestamp": time.time(),
            "prev_hash": None,
            "snapshot_hash": None,
            "entry_hash": None,
        }
        self._chain = [genesis]
        self._persist()

    def _load(self):
        with open(self.chain_path, "r") as f:
            self._chain = json.load(f)

    def _persist(self):
        with open(self.chain_path, "w") as f:
            json.dump(self._chain, f, indent=2)

    # ------------------------
    # Hash utilities
    # ------------------------

    def _hash(self, data: str) -> str:
        return hashlib.sha256(data.encode()).hexdigest()

    def _hash_snapshot(self, snapshot: dict) -> str:
        canonical = json.dumps(snapshot, sort_keys=True)
        return self._hash(canonical)

    # ------------------------
    # Public interface
    # ------------------------

    def append_snapshot(self, snapshot: dict):
        prev_entry = self._chain[-1]

        snapshot_hash = self._hash_snapshot(snapshot)

        payload = {
            "timestamp": time.time(),
            "prev_hash": prev_entry.get("entry_hash"),
            "snapshot_hash": snapshot_hash,
        }

        entry_hash = self._hash(json.dumps(payload, sort_keys=True))
        payload["entry_hash"] = entry_hash

        self._chain.append(payload)
        self._persist()

        return payload

    def last_entry(self):
        return self._chain[-1]

    def length(self):
        return len(self._chain)

    def is_intact(self):
        """
        Verifies chain integrity across all entries.
        """
        for i in range(1, len(self._chain)):
            current = self._chain[i]
            prev = self._chain[i - 1]
            if current.get("prev_hash") != prev.get("entry_hash"):
                return False
        return True

    def snapshot(self):
        """
        Minimal reportable chain state.

        Backward-compatible:
        - Derives index positionally if not stored
        """
        last = self.last_entry()

        return {
            "chain_length": len(self._chain),
            "last_index": len(self._chain) - 1,
            "integrity_intact": self.is_intact(),
            "last_timestamp": last.get("timestamp"),
        }
