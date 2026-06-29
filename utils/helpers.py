"""
Utility helper functions for FounderOS.
"""

import json
import re
from typing import Any, Dict, List

import pandas as pd


REQUIRED_COLUMNS = ["Sender", "Email"]


def validate_csv(df: pd.DataFrame) -> None:
    """
    Validates that the uploaded CSV contains
    the required columns.
    """

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing:
        raise ValueError(
            f"Missing required column(s): {', '.join(missing)}"
        )


def clean_json_response(text: str) -> str:
    """
    Removes markdown code fences and extracts
    the JSON object from Gemini responses.
    """

    if not text:
        return "{}"

    text = text.strip()

    # Remove ```json ... ```
    text = re.sub(r"^```json", "", text, flags=re.IGNORECASE)
    text = re.sub(r"^```", "", text)
    text = re.sub(r"```$", "", text)

    text = text.strip()

    # Extract the first JSON object if extra text exists.
    start = text.find("{")
    end = text.rfind("}")

    if start != -1 and end != -1:
        return text[start:end + 1]

    return text


def parse_json_response(text: str) -> Dict[str, Any]:
    """
    Safely parses Gemini JSON output.
    Returns a consistent dictionary even if parsing fails.
    """

    default = {
        "category": "Other",
        "priority": "Medium",
        "summary": "Unable to generate summary.",
        "tasks": [],
        "reply": "Unable to generate reply."
    }

    try:
        cleaned = clean_json_response(text)
        parsed = json.loads(cleaned)

        if not isinstance(parsed, dict):
            return default

        return {
            "category": parsed.get("category", "Other"),
            "priority": parsed.get("priority", "Medium"),
            "summary": parsed.get(
                "summary",
                "No summary generated."
            ),
            "tasks": parsed.get("tasks", []),
            "reply": parsed.get(
                "reply",
                "No reply generated."
            ),
        }

    except Exception:
        return default


def tasks_to_string(tasks: List[str]) -> str:
    """
    Converts a list of tasks into a readable string.
    """

    if not tasks:
        return "No action items."

    return "\n".join(f"• {task}" for task in tasks)


def determine_next_action(priority: str, category: str) -> str:
    """
    Rule-based next action.
    No LLM calls are used here.

    Priority rules take precedence over category rules.
    """

    priority = (priority or "").strip().lower()
    category = (category or "").strip().lower()

    if priority == "high":
        return "Respond immediately"

    if category == "investor":
        return "Schedule follow-up"

    if category == "customer":
        return "Reply within 24 hours"

    if category == "hiring":
        return "Review candidate"

    if category == "finance":
        return "Review financial details"

    if category == "legal":
        return "Forward to legal"

    if category == "internal":
        return "Delegate internally"

    if category == "operations":
        return "Assign owner"

    if category == "marketing":
        return "Review campaign"

    if category == "personal":
        return "Review later"

    return "Archive"


def dataframe_to_csv(df: pd.DataFrame) -> bytes:
    """
    Converts a dataframe into downloadable CSV bytes.
    """

    return df.to_csv(index=False).encode("utf-8")