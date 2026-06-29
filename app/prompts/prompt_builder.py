import json


class PromptBuilder:

    @staticmethod
    def build_correction_prompt(
        original_text: str,
        parsed_data: dict,
        validation: list
    ):

        return f"""
You are an expert Document AI validation system.

Your task is ONLY to improve the parsed JSON.

Rules:

1. Never invent values.
2. Use ONLY the Original Document Text.
3. Fill only missing fields.
4. Preserve existing correct values.
5. Keep unknown values as null.

IMPORTANT:

Return ONLY a JSON object.

Do NOT explain anything.

Do NOT write any text before the JSON.

Do NOT write any text after the JSON.

Do NOT use markdown.

The first character of your response must be {{

The last character of your response must be }}

----------------------------
Original Document
----------------------------

{original_text}

----------------------------
Current Parsed JSON
----------------------------

{json.dumps(parsed_data, indent=4)}

----------------------------
Validation Errors
----------------------------

{json.dumps(validation, indent=4)}
"""