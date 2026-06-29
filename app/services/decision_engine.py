class DecisionEngine:

    @staticmethod
    def should_use_llm(
        parsed_data: dict,
        validation: list
    ) -> bool:

        # Validation errors exist
        if validation:
            return True

        # Missing fields
        for value in parsed_data.values():

            if value is None:
                return True

            if isinstance(value, str) and value.strip() == "":
                return True

        return False