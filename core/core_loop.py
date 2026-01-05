"""
core/core_loop.py

Primary orchestration loop for the Synthetic Sentience Hub.

This module:
- advances all subsystems in time
- enforces pause and safety conditions
- wires cognition, decision, action, identity, memory, metrics, and safety
- does not add behavior or goals

The core loop is governance, not thought.
"""

import time


class CoreLoop:
    def __init__(self, subsystems, tick_rate=0.1):
        """
        subsystems: dict of named subsystem instances
        tick_rate: seconds per tick
        """
        self.subsystems = subsystems
        self.tick_rate = tick_rate
        self.running = False
        self.last_tick = None

    def start(self):
        """
        Start the core loop.
        """
        self.running = True
        self.last_tick = time.time()
        self._run()

    def stop(self):
        """
        Stop the core loop gracefully.
        """
        self.running = False

    def _run(self):
        """
        Internal loop execution.
        """
        while self.running:
            now = time.time()
            dt = now - self.last_tick if self.last_tick else self.tick_rate
            self.last_tick = now

            # --- Safety gate ---
            pause_conditions = self.subsystems.get("pause_conditions")
            if pause_conditions and pause_conditions.paused:
                time.sleep(self.tick_rate)
                continue

            # --- Tick all subsystems ---
            for name, system in self.subsystems.items():
                tick = getattr(system, "tick", None)
                if callable(tick):
                    try:
                        tick(dt)
                    except Exception as e:
                        # Core loop never crashes silently
                        print(f"[CORE LOOP] Tick error in {name}: {e}")

            time.sleep(self.tick_rate)

    def snapshot(self):
        """
        Snapshot the state of all subsystems.
        """
        snap = {}
        for name, system in self.subsystems.items():
            snapshot = getattr(system, "snapshot", None)
            if callable(snapshot):
                snap[name] = snapshot()
        return {
            "running": self.running,
            "tick_rate": self.tick_rate,
            "subsystems": snap,
            "timestamp": time.time(),
        }
