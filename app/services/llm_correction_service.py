import json
import re

from app.prompts.prompt_builder import PromptBuilder
from app.services.llm_service import LLMService


class LLMCorrectionService:

    @staticmethod
    def correct(
        original_text: str,
        parsed_data: dict,
        validation: list
    ):

        prompt = PromptBuilder.build_correction_prompt(
            original_text,
            parsed_data,
            validation
        )

        response = LLMService.generate(prompt)

        try:

            # Extract the first JSON object from the response
            match = re.search(
                r"\{[\s\S]*\}",
                response
            )

            if match:

                corrected = json.loads(
                    match.group(0)
                )

                return corrected

            return parsed_data

        except Exception as e:

            print(f"LLM Parsing Error: {e}")

            return parsed_data