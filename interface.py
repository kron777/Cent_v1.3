#!/usr/bin/env python3
"""
interaction.py

Terminal interaction shell for the Sentience project.

This script:
- Renders the terminal banner
- Provides a simple text-based command interface
- Allows read-only inspection of system state (placeholders for now)
- Maintains a clean, continuous interaction loop

This script does NOT:
- claim subjectivity or sentience
- execute actions
- modify sentience_hub state
- bypass safety or governance

It is an interface shell, not a mind.
"""

import sys


BANNER = r"""
+------------------------+
| ░█▀▀░█▀▀░█▀█░▀█▀       |
| ░█░░░█▀▀░█░█░░█░       |
| ░▀▀▀░▀▀▀░▀░▀░░▀░       |
|                  v1.0 |
+------------------------+
"""


def print_banner():
    print(BANNER)


def handle_input(user_text):
    """
    Handle user input and return a response string.

    This function is the single choke-point for:
    - command parsing
    - future snapshot wiring
    - future narration hooks

    It intentionally remains simple and explicit.
    """
    text = user_text.strip().lower()

    if not text:
        return ""

    if text in ("exit", "quit"):
        print("Exiting.")
        sys.exit(0)

    if text == "help":
        return (
            "Available commands:\n"
            "  help     - show this message\n"
            "  status   - system status summary\n"
            "  metrics  - show core metrics\n"
            "  exit     - quit\n"
        )

    if text == "status":
        # Placeholder until wired to sentience_hub snapshots
        return (
            "System status:\n"
            "  state: running\n"
            "  paused: false\n"
            "  interrupted: false\n"
        )

    if text == "metrics":
        # Placeholder values until wired to real metrics
        return (
            "Metrics:\n"
            "  continuity_index: 0.98\n"
            "  unity_score:      0.72\n"
            "  valence_index:    0.41\n"
        )

    return f"[unhandled] {user_text}"


def interaction_loop():
    """
    Main terminal interaction loop.
    """
    print_banner()

    while True:
        try:
            user_text = input("> ")
            response = handle_input(user_text)

            if response:
                print(response)

        except KeyboardInterrupt:
            print("\nInterrupted. Type 'exit' to quit.")
        except EOFError:
            print("\nEOF received. Exiting.")
            break


if __name__ == "__main__":
    interaction_loop()
