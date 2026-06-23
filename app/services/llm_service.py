import json

from groq import Groq

from app.config.settings import settings
from app.utils.logger import logger


client = Groq(
    api_key=settings.GROQ_API_KEY
)


def extract_receipt_with_llm(
    ocr_text: str
):

    logger.info(
        "LLM Parsing Started"
    )

    prompt = f"""
You are an expert receipt extraction system.

Extract:

- menu items
- subtotal
- tax
- grand total

Return ONLY valid JSON.

Example:

{{
  "items": [
    {{
      "name": "Nasi Campur Bali",
      "price": 75000
    }}
  ],
  "subtotal": 401000,
  "tax": 52932,
  "grand_total": 534132
}}

OCR TEXT:

{ocr_text}
"""

    try:

        response = (
            client.chat.completions.create(
                model=settings.GROQ_MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0
            )
        )

        content = (
            response
            .choices[0]
            .message
            .content
        )

        content = (
            content
            .replace("```json", "")
            .replace("```", "")
            .strip()
        )

        logger.info(
            "LLM Parsing Completed"
        )

        return json.loads(
            content
        )

    except json.JSONDecodeError as e:

        logger.error(
            f"JSON Parsing Error: {e}"
        )

        return {
            "items": [],
            "subtotal": 0,
            "tax": 0,
            "grand_total": 0
        }

    except Exception as e:

        logger.exception(
            f"LLM Service Error: {e}"
        )

        return {
            "items": [],
            "subtotal": 0,
            "tax": 0,
            "grand_total": 0
        }