"""
integration/sensor_fusion.py

Fuses sensory input from multiple embodied agents.

This module:
- aggregates sensor data from connected robots
- normalizes heterogeneous inputs
- presents a unified perceptual feed
- does not interpret or evaluate perception

Perception is availability, not understanding.
"""

import time


class SensorFusion:
    def __init__(self):
        self.last_fusion = None
        self.fused_count = 0

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Fusion occurs via fuse().
        """
        pass

    def fuse(self, sensor_packets):
        """
        Fuse incoming sensor packets into a unified perceptual frame.

        sensor_packets: list of dicts from robots
        """
        if not sensor_packets:
            return None

        fused = {
            "timestamp": time.time(),
            "sources": len(sensor_packets),
            "data": [],
        }

        for packet in sensor_packets:
            fused["data"].append(packet)

        self.last_fusion = fused
        self.fused_count += 1
        return fused

    def snapshot(self):
        """
        Return a read-only snapshot of sensor fusion state.
        """
        return {
            "fused_count": self.fused_count,
            "last_fusion": self.last_fusion,
        }
#
