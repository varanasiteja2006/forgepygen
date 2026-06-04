import json
import re


def extract_json(text: str):
    """
    Extracts JSON safely from LLM output.
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON found in LLM response")

    return json.loads(match.group())
