class ConfidenceService:

    @staticmethod
    def calculate(
        classification: dict,
        parsed_data: dict,
        validation: list,
        llm_used: bool
    ):

        score = 100.0

        # Missing fields
        missing = sum(
            1
            for value in parsed_data.values()
            if value is None or value == ""
        )

        score -= missing * 5

        # Validation errors
        score -= len(validation) * 10

        # LLM correction used
        if llm_used:
            score -= 5

        score = max(0, round(score, 2))

        return {

            "overall": score,

            "classification": classification.get(
                "confidence",
                0
            ),

            "missing_fields": missing,

            "validation_errors": len(validation),

            "llm_used": llm_used

        }