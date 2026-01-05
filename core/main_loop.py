#
"""
core/main_loop.py

The always-on spine of the Synthetic Sentience Hub.

This module:
- establishes continuous time
- enforces non-idle operation
- coordinates subsystem ticks
- prevents silent termination
- does NOT implement cognition itself

No claims of sentience are made here.
This is process orchestration only.
"""

import time
import threading
import signal
import sys


class MainLoop:
    def __init__(self, tick_interval=0.1):
        """
        tick_interval: seconds between loop iterations
        """
        self.tick_interval = tick_interval
        self.running = False
        self.start_time = None
        self.cycle_count = 0

        # Registry for subsystems that wish to be ticked
        self.subsystems = []

        # Guard against silent exit
        signal.signal(signal.SIGINT, self._handle_interrupt)
        signal.signal(signal.SIGTERM, self._handle_interrupt)

    def register_subsystem(self, subsystem):
        """
        Subsystems must expose a tick(dt) method.
        """
        if not hasattr(subsystem, "tick"):
            raise ValueError("Subsystem must implement tick(dt)")
        self.subsystems.append(subsystem)

    def start(self):
        """
        Begin the continuous main loop.
        """
        if self.running:
            return

        self.running = True
        self.start_time = time.time()
        self._run_loop()

    def _run_loop(self):
        """
        Core loop. Never idles. Never exits silently.
        """
        last_tick = time.time()

        while self.running:
            now = time.time()
            dt = now - last_tick
            last_tick = now

            self.cycle_count += 1

            # Tick all registered subsystems
            for subsystem in self.subsystems:
                try:
                    subsystem.tick(dt)
                except Exception as e:
                    # Subsystem failure is logged but does not halt the core
                    self._log_error(subsystem, e)

            # Enforce temporal continuity
            time.sleep(self.tick_interval)

        # If loop exits, it must be intentional
        self._shutdown()

    def stop(self):
        """
        Intentional stop request.
        """
        self.running = False

    def _handle_interrupt(self, signum, frame):
        """
        External interruption handler.
        """
        self.running = False

    def _shutdown(self):
        """
        Controlled shutdown path.
        """
        uptime = time.time() - self.start_time if self.start_time else 0
        print(f"[CORE] Shutdown after {uptime:.2f}s and {self.cycle_count} cycles.")
        sys.exit(0)

    def _log_error(self, subsystem, error):
        """
        Minimal error logging.
        """
        name = subsystem.__class__.__name__
        print(f"[CORE][ERROR] Subsystem '{name}': {error}")


# Optional convenience entrypoint
if __name__ == "__main__":
    core = MainLoop()
    core.start()
