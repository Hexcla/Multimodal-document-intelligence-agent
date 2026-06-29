class ValidationService:

    @staticmethod
    def validate_invoice(data: dict):

        errors = []

        subtotal = ValidationService.to_float(data.get("subtotal"))
        tax = ValidationService.to_float(data.get("tax"))
        total = ValidationService.to_float(data.get("grand_total"))

        if None not in (subtotal, tax, total):

            expected = round(subtotal + tax, 2)

            if round(total, 2) != expected:

                errors.append({
                    "field": "grand_total",
                    "message": f"Expected {expected}, found {total}"
                })

        return errors

    @staticmethod
    def validate_receipt(data: dict):

        return ValidationService.validate_invoice(data)

    @staticmethod
    def validate_bank_statement(data: dict):

        errors = []

        opening = ValidationService.to_float(data.get("opening_balance"))
        closing = ValidationService.to_float(data.get("closing_balance"))

        if opening is None or closing is None:
            return errors

        balance = opening

        for tx in data.get("transactions", []):

            amount = ValidationService.to_float(tx["amount"])

            if amount is None:
                continue

            balance = round(balance + amount, 2)

        if round(balance, 2) != round(closing, 2):

            errors.append({
                "field": "closing_balance",
                "message": f"Expected {balance}, found {closing}"
            })

        return errors

    @staticmethod
    def to_float(value):

        if value is None:
            return None

        try:
            return float(str(value).replace(",", ""))
        except:
            return None