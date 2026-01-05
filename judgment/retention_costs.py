"""
judgment/retention_costs.py

Imposes cost on retained candidates.

This module:
- assigns cost to keeping candidates active
- increases pressure to discard over time
- prevents unlimited accumulation
- does not decide or suppress directly

Retention is a burden, not a default.
"""

import time


class RetentionCosts:
    def __init__(self, base_cost=0.01):
        """
        base_cost: cost applied per tick to retained candidates
        """
        self.base_cost = base_cost
        self.total_cost = 0.0
        self.last_costs = None

    def tick(self, dt):
        """
        Tick exists for symmetry.
        Costs are applied via apply().
        """
        pass

    def apply(self, candidates):
        """
        Apply retention costs to active candidates.
        """
        costed = []
        costs = []

        for candidate in candidates:
            cost = self.base_cost
            self.total_cost += cost

            entry = {
                **candidate,
                "retention_cost": cost,
                "cost_applied_at": time.time(),
            }

            costed.append(entry)
            costs.append(cost)

        self.last_costs = costs
        return costed

    def snapshot(self):
        """
        Return a read-only snapshot of retention cost state.
        """
        return {
            "base_cost": self.base_cost,
            "total_cost": self.total_cost,
            "last_costs": self.last_costs,
        }
#
