"""
integration/embodiment_mapper.py

Maps perceptual input to embodied action capabilities.

This module:
- tracks capabilities of connected robots
- links perception to possible action channels
- constrains intent based on embodiment
- does not select or execute actions

Embodiment is capability, not will.
"""

import time


class EmbodimentMapper:
    def __init__(self):
        self.capabilities = {}
        self.last_mapping = None
        self.mapping_count = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Mapping occurs via map().
        """
        pass

    def register_capabilities(self, robot_id, capability_spec):
        """
        Register or update a robot's embodiment capabilities.
        """
        record = {
            "robot_id": robot_id,
            "capabilities": capability_spec,
            "registered_at": time.time(),
        }
        self.capabilities[robot_id] = record
        return record

    def map(self, fused_perception, intent):
        """
        Map perception and intent to feasible embodied channels.
        """
        if fused_perception is None or intent is None:
            return None

        mapping = {
            "timestamp": time.time(),
            "intent": intent,
            "available_bodies": list(self.capabilities.keys()),
            "constraints": self._derive_constraints(intent),
        }

        self.last_mapping = mapping
        self.mapping_count += 1
        return mapping

    def _derive_constraints(self, intent):
        """
        Derive embodiment constraints from intent.
        """
        constraints = {
            "requires_mobility": True,
            "requires_manipulation": False,
        }

        source = intent.get("source_choice", {})
        token = source.get("token", "")

        if "manipulate" in token:
            constraints["requires_manipulation"] = True

        return constraints

    def snapshot(self):
        """
        Return a read-only snapshot of embodiment mapping state.
        """
        return {
            "registered_bodies": len(self.capabilities),
            "mapping_count": self.mapping_count,
            "last_mapping": self.last_mapping,
        }
#
