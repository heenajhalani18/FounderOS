"""
Rule-based action agent for FounderOS.

This module intentionally does NOT call an LLM.

Its responsibility is to determine the next action
based on the analyzed email metadata.
"""

from utils.helpers import determine_next_action


class ActionAgent:
    """
    Determines the recommended next action for an email
    using deterministic business rules.
    """

    def __init__(self):
        pass

    def get_next_action(
        self,
        category: str,
        priority: str,
    ) -> str:
        """
        Returns the recommended next action.

        Parameters
        ----------
        category : str
            Email category produced by the EmailAgent.

        priority : str
            Priority produced by the EmailAgent.

        Returns
        -------
        str
            Recommended next action.
        """

        return determine_next_action(
            priority=priority,
            category=category,
        )