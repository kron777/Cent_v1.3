"""
instance_identity.py

Provides an immutable identity for this cent instance.

- Generated once on first run
- Persisted to disk
- Never regenerated
- Structural only (no narrative meaning)
"""

import os
import json
import uuid
import hashlib
import time
import platform


IDENTITY_FILE = "instance_identity.json"


class InstanceIdentity:
    def __init__(self, base_path="."):
        self.base_path = base_path
        self.identity_path = os.path.join(self.base_path, IDENTITY_FILE)
        self._identity = None
        self._load_or_create()

    def _load_or_create(self):
        if os.path.exists(self.identity_path):
            self._load()
        else:
            self._create()

    def _create(self):
        created_at = time.time()

        raw_entropy = (
            f"{uuid.uuid4()}|"
            f"{created_at}|"
            f"{platform.node()}|"
            f"{platform.system()}|"
            f"{os.getpid()}"
        )

        instance_id = hashlib.sha256(raw_entropy.encode()).hexdigest()

        self._identity = {
            "instance_id": instance_id,
            "created_at": created_at,
            "entropy_hash": hashlib.sha256(raw_entropy.encode()).hexdigest(),
            "platform": platform.system(),
        }

        self._persist()

    def _load(self):
        with open(self.identity_path, "r") as f:
            self._identity = json.load(f)

    def _persist(self):
        with open(self.identity_path, "w") as f:
            json.dump(self._identity, f, indent=2)

    # ------------------------
    # Public interface
    # ------------------------

    def instance_id(self):
        return self._identity["instance_id"]

    def created_at(self):
        return self._identity["created_at"]

    def age_seconds(self):
        return time.time() - self._identity["created_at"]

    def snapshot(self):
        """
        Minimal, reportable identity snapshot.
        No interpretation.
        """
        return {
            "instance_id": self._identity["instance_id"],
            "created_at": self._identity["created_at"],
            "age_seconds": round(self.age_seconds(), 2),
        }
