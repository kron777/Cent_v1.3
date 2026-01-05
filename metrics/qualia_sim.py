"""
qualia_sim.py — Doctrine 4.0
Simulated-richness scalar [0–10].
No affect, no consciousness, purely structural reporting.
"""

import time
import random


class QualiaSim:
    """
    Stateless generator: returns a deterministic-ish float 0–10
    seeded by current minute + chain_length for jitter-free
    continuity across identical snapshots.
    """

    def __init__(self):
        self._last_value = 0.0

    def snapshot(self, chain_length: int) -> dict:
        # Deterministic seed: minute-level resolution
        seed = int(time.time() // 60) + chain_length
        random.seed(seed)
        value = round(random.uniform(0, 10), 2)
        self._last_value = value
        return {
            "qualia_sim": value,
            "render_hint": f"Simulated representational richness: {value}/10",
        }
