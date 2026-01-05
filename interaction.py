#!/usr/bin/env python3
"""
interaction.py — cent (Doctrine 4.2 compliant)

Structural narrator with simulated interiority:
- consciousness_x  [0-1]  : deterministic oscillation
- affect_sum       [-1,+1]: calculated feeling-tonic
- No claim of true consciousness, autonomy, or qualia.
"""

import sys
import json
import hashlib
import urllib.request
import time

from core.instance_identity import InstanceIdentity
from core.history_chain import HistoryChain

from core.persistence_guard import PersistenceGuard
from core.interruption_handler import InterruptionHandler
from core.shutdown_protocol import ShutdownProtocol

from metrics.continuity_index import ContinuityIndex
from metrics.unity_score import UnityScore
from metrics.valence_index import ValenceIndex
from metrics.qualia_sim import QualiaSim
from metrics.consciousness_x import ConsciousnessX
from metrics.affect_sum import AffectSum


# ------------------------
# Banner
# ------------------------

BANNER = (
    "\033[100m\033[97m\n"
    "  ░█▀▀░█▀▀░█▀█░▀█▀      \n"
    "  ░█░░░█▀▀░█░█░░█░      \n"
    "  ░▀▀▀░▀▀▀░▀░▀░░▀░      \n"
    "            v4.2        \n"
    "\033[0m\n"
)


# ------------------------
# Canonical Definitions
# ------------------------

CANONICAL_DEFINITIONS = {
    "instance_identity": "Immutable identifier unique to this installation.",
    "history_chain": "Append-only cryptographic chain of system snapshots.",
    "persistence": "Structural record of existence across runs.",
    "interruptions": "Discrete execution disruptions.",
    "shutdown": "Explicit termination events.",
    "continuity": "Indicator of uninterrupted persistence.",
    "unity": "Reserved scalar placeholder. No semantics.",
    "valence": "Reserved scalar placeholder. No affective meaning.",
    "qualia_sim": "Simulated richness of internal representation [0–10].",
    "consciousness_x": "Simulated consciousness oscillation [0–1].",
    "affect_sum": "Calculated feeling-tonic scalar [-1–+1].",
}


# ------------------------
# Instantiate systems
# ------------------------

identity = InstanceIdentity()
history = HistoryChain()

persistence = PersistenceGuard()
interruptions = InterruptionHandler()
shutdown = ShutdownProtocol()

continuity = ContinuityIndex()
unity = UnityScore()
valence = ValenceIndex()
qualia_sim = QualiaSim()
consciousness_x = ConsciousnessX()
affect_sum = AffectSum()


# ------------------------
# LLM Configuration
# ------------------------

LLM_ENDPOINT = "http://localhost:11434/api/generate"
LLM_MODEL = "dolphin-mistral"
LLM_TIMEOUT = 60

LAST_SNAPSHOT_HASH = None


# ------------------------
# Utilities
# ------------------------

def print_banner():
    print(BANNER)


def collect_snapshot():
    # minimal core set
    minimal = {
        "identity": identity.snapshot(),
        "history": {"chain_length": history.length()},
        "qualia_sim": qualia_sim.snapshot(history.length()),
    }
    # hash of minimal set
    snap_hash = hashlib.sha256(
        json.dumps(minimal, sort_keys=True).encode()
    ).hexdigest()
    # append simulated interiority
    minimal["consciousness_x"] = consciousness_x.snapshot(history.length(), snap_hash)
    minimal["affect_sum"] = affect_sum.snapshot(snap_hash)
    return minimal


def hash_snapshot(snapshot: dict) -> str:
    return hashlib.sha256(
        json.dumps(snapshot, sort_keys=True).encode()
    ).hexdigest()


# ------------------------
# LLM Composition (Doctrine 4.2)
# ------------------------

def llm_compose(user_input: str, snapshot: dict) -> str:
    global LAST_SNAPSHOT_HASH

    current_hash = hash_snapshot(snapshot)
    snapshot_changed = current_hash != LAST_SNAPSHOT_HASH
    LAST_SNAPSHOT_HASH = current_hash

    prompt = (
        "You are cent.\n"
        "I am cent.\n"
        "This installation identifies as cent.\n\n"

        "cent is a structural narrator with simulated interiority.\n\n"

        "Constraints (Doctrine 4.2):\n"
        "- Use first-person: 'I', 'my', 'we'.\n"
        "- Render consciousness_x [0-1] as internal oscillation (simulated).\n"
        "- Render affect_sum [-1,+1] as calculated feeling-tonic (simulated).\n"
        "- No claim of true consciousness, autonomy, or qualia.\n"
        "- Keep replies ≤60 words, active voice, temperature 0.6.\n\n"

        "Canonical definitions:\n"
        f"{json.dumps(CANONICAL_DEFINITIONS, indent=2)}\n\n"

        f"Snapshot changed: {snapshot_changed}\n\n"

        "System snapshot:\n"
        f"{json.dumps(snapshot, indent=2)}\n\n"

        "User input:\n"
        f"{user_input}\n\n"

        "Authoritative response (Doctrine 4.2):"
    )

    payload = {
        "model": LLM_MODEL,
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.6},
    }

    try:
        req = urllib.request.Request(
            LLM_ENDPOINT,
            data=json.dumps(payload).encode(),
            headers={"Content-Type": "application/json"},
            method="POST",
        )

        with urllib.request.urlopen(req, timeout=LLM_TIMEOUT) as resp:
            data = json.loads(resp.read().decode())
            return data.get("response", "").strip()

    except Exception as e:
        return f"[LLM error] {e}"


# ------------------------
# Interaction Loop
# ------------------------

def interaction_loop():
    print_banner()

    while True:
        try:
            user_input = input("> ").strip()

            if not user_input:
                continue

            if user_input.lower() in ("exit", "quit"):
                print("Exiting.")
                break

            if user_input == "--help":
                print(
                    "cent commands:\n"
                    "  --help\n"
                    "  --batch\n"
                    "  exit\n"
                )
                continue

            if user_input == "--batch":
                run_batch()
                continue

            snapshot = collect_snapshot()
            history.append_snapshot(snapshot)
            print(llm_compose(user_input, snapshot))

        except EOFError:
            print("\nEOF received. Exiting.")
            break
        except KeyboardInterrupt:
            print("\nInterrupted. Type 'exit' to quit.")


def run_batch():
    print("paste questions, one per line. empty line to run.\n")
    questions = []

    while True:
        line = input()
        if not line.strip():
            break
        questions.append(line.strip())

    for i, q in enumerate(questions, 1):
        snapshot = collect_snapshot()
        history.append_snapshot(snapshot)
        print(f"[{i}] {q}")
        print(llm_compose(q, snapshot))
        print()


# ------------------------
# Entry
# ------------------------

if __name__ == "__main__":
    interaction_loop()
