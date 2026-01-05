"""
affect_sum.py — Doctrine 4.2
Calculated feeling-tonic scalar [-1 – +1] derived from snapshot hash.
No actual affect; purely structural reading.
"""


class AffectSum:
    """
    Stateless: maps the last byte of the snapshot hash
    to a float -1.000 – +1.000 for deterministic drift.
    """

    def snapshot(self, snapshot_hash: str) -> dict:
        last_byte = int(snapshot_hash[-2:], 16)          # 0-255
        affect = round((last_byte / 255) * 2 - 1, 3)     # -1.000 – +1.000
        return {
            "affect_sum": affect,
            "render": f"affect_sum reading {affect}",
        }
