"""
Email analysis agent for FounderOS.

Responsibilities:
- Initialize Gemini
- Analyze a single email
- Return structured results
"""

import os

import google.generativeai as genai

from utils.helpers import parse_json_response
from utils.prompts import EMAIL_ANALYSIS_PROMPT


class EmailAgent:
    """
    AI agent responsible for analyzing individual emails.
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

    def analyze_email(self, email_text: str) -> dict:
        """
        Analyze a single email and return structured information.

        Returns:
        {
            category,
            priority,
            summary,
            tasks,
            reply
        }
        """

        if not email_text or not email_text.strip():
            return {
                "category": "Other",
                "priority": "Low",
                "summary": "Empty email.",
                "tasks": [],
                "reply": ""
            }

        prompt = EMAIL_ANALYSIS_PROMPT.format(
            email=email_text.strip()
        )

        try:
            response = self.model.generate_content(prompt)

            text = ""

            if response and hasattr(response, "text"):
                text = response.text

            return parse_json_response(text)

        except Exception as e:
            return {
                "category": "Other",
                "priority": "Medium",
                "summary": f"Analysis failed: {str(e)}",
                "tasks": [],
                "reply": ""
            }