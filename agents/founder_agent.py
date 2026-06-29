"""
Founder Daily Brief agent for FounderOS.

Responsibilities:
- Initialize Gemini
- Generate one Founder Daily Brief after all emails
  have been analyzed.
"""

import os
from typing import List, Dict

import google.generativeai as genai

from utils.prompts import FOUNDER_BRIEF_PROMPT


class FounderAgent:
    """
    AI agent responsible for generating a Founder Daily Brief
    from analyzed emails.
    """

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError(
                "GEMINI_API_KEY not found. "
                "Please set it before running the application."
            )

        genai.configure(api_key=api_key)

        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def _prepare_context(self, analyses: List[Dict]) -> str:
        """
        Convert analyzed emails into a concise text context
        for the Founder Daily Brief prompt.
        """

        sections = []

        for index, item in enumerate(analyses, start=1):
            sender = item.get("sender", "Unknown")
            category = item.get("category", "Other")
            priority = item.get("priority", "Medium")
            summary = item.get("summary", "")
            tasks = item.get("tasks", [])

            task_text = (
                ", ".join(tasks)
                if tasks
                else "No action items"
            )

            sections.append(
                f"""
Email {index}
Sender: {sender}
Category: {category}
Priority: {priority}
Summary: {summary}
Tasks: {task_text}
""".strip()
            )

        return "\n\n".join(sections)

    def generate_daily_brief(
        self,
        analyses: List[Dict],
    ) -> str:
        """
        Generate the Founder Daily Brief.

        Parameters
        ----------
        analyses : List[dict]
            List of analyzed email results.

        Returns
        -------
        str
            Founder Daily Brief.
        """

        if not analyses:
            return "No emails were analyzed."

        context = self._prepare_context(analyses)

        prompt = FOUNDER_BRIEF_PROMPT.format(
            emails=context
        )

        try:
            response = self.model.generate_content(prompt)

            if response and hasattr(response, "text"):
                return response.text.strip()

            return "Unable to generate Founder Daily Brief."

        except Exception as e:
            return (
                "Founder Daily Brief could not be generated.\n\n"
                f"Reason: {str(e)}"
            )