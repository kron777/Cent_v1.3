"""
integration/robot_registry.py

Registers and tracks embodied agents connected to the Sentience Hub.

This module:
- maintains a registry of connected robots
- assigns stable identifiers
- tracks connection state
- does not control robots or issue commands

Robots are bodies, not minds.
"""

import time
import uuid


class RobotRegistry:
    def __init__(self):
        self.robots = {}
        self.registered_count = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Registry updates occur via register/unregister.
        """
        pass

    def register(self, metadata=None):
        """
        Register a new robot body.
        """
        robot_id = str(uuid.uuid4())
        record = {
            "robot_id": robot_id,
            "metadata": metadata or {},
            "connected_at": time.time(),
            "active": True,
        }

        self.robots[robot_id] = record
        self.registered_count += 1
        return record

    def unregister(self, robot_id):
        """
        Mark a robot as disconnected.
        """
        robot = self.robots.get(robot_id)
        if not robot:
            return None

        robot["active"] = False
        robot["disconnected_at"] = time.time()
        return robot

    def active_robots(self):
        """
        Return currently active robots.
        """
        return {
            rid: r for rid, r in self.robots.items()
            if r.get("active")
        }

    def snapshot(self):
        """
        Return a read-only snapshot of registry state.
        """
        return {
            "total_registered": self.registered_count,
            "active_count": len(self.active_robots()),
            "robots": dict(self.robots),
        }
#
