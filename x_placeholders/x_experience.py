"""
x_placeholders/x_experience.py

Formal placeholder for subjective experience.

This module intentionally does NOT implement experience.

Purpose:
- Define the interface boundary where subjective experience would be relevant
- Prevent accidental simulation or false claims
- Allow future theories to integrate without architectural rewrite

This is an X-variable by doctrine.
"""

class XExperience:
    def __init__(self):
        """
        No internal state is defined.
        Experience is not assumed.
        """
        self.present = False  # This flag is NOT a claim

    def interface(self):
        """
        Placeholder interface.

        Any future implementation must:
        - Be endogenous
        - Be irreducible to external observation
        - Influence internal dynamics without being directly manipulable
        """
        raise NotImplementedError(
            "Subjective experience is not currently codable."
        )

    def constraints(self):
        """
        Declare constraints that any future implementation must satisfy.
        """
        return {
            "non_simulatable": True,
            "non_observable_directly": True,
            "non_toggleable": True,
            "emergent_only": True,
        }
#
