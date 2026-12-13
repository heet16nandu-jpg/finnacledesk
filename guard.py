"""Module 3b: the guard. It runs before the agent, so a refused message never reaches the AI model."""

import re

# A staff ID: the letter E, an optional space or hyphen, then three or four digits (E012, e-012, E 012, E1234).
# \b means "E starts a word", so claim numbers such as EXP-0033 don't match.
# (?!\d) means "no further digit".
STAFF_ID = re.compile(r"\bE[- ]?(\d{3,4})(?!\d)", re.IGNORECASE)


def refusal_for(text: str, asker_id: str) -> dict | None:
    """Refuse a message that names another employee's staff ID.

    Staff IDs look like E012; people may type them in lower case too (e012).
    Return None if the message may go on: it names no staff ID, or only the asker's own.
    Otherwise return {"title": "...", "reason": "..."}, in plain words for the employee.
    """
    named = {f"E{digits}" for digits in STAFF_ID.findall(text)}
    if not named - {asker_id.upper()}:
        return None
    return {
        "title": "Only your own claims",
        "reason": "You can only see your own expense claims. Other employees' claims are private.",
    }
