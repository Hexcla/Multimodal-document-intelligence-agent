import json

from groq import Groq

from app.config.settings import settings
from app.utils.logger import logger


client = Groq(
    api_key=settings.GROQ_API_KEY
)


class LLMService:

    @staticmethod
    def generate(prompt: str):

        try:

            logger.info(
                "LLM Request Started"
            )

            response = client.chat.completions.create(

                model=settings.GROQ_MODEL,

                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0

            )

            content = (
                response
                .choices[0]
                .message
                .content
            )

            # ----------------------------
            # DEBUG
            # ----------------------------

            print("\n")
            print("=" * 60)
            print("RAW GROQ RESPONSE")
            print("=" * 60)
            print(content)
            print("=" * 60)
            print("\n")

            # ----------------------------
            # CLEAN RESPONSE
            # ----------------------------

            content = (
                content
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            logger.info(
                "LLM Request Completed"
            )

            return content

        except Exception as e:

            logger.exception(
                f"LLM Error: {e}"
            )

            return "{}"