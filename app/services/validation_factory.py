from app.services.validation_service import ValidationService


class ValidationFactory:

    _validators = {

        "Invoice": ValidationService.validate_invoice,

        "Receipt": ValidationService.validate_receipt,

        "Bank Statement": ValidationService.validate_bank_statement,

        # "Payslip": ValidationService.validate_payslip,
        # "Utility Bill": ValidationService.validate_utility_bill,

    }

    @classmethod
    def validate(cls, document_type: str, parsed_data: dict):

        validator = cls._validators.get(document_type)

        if validator is None:
            return []

        return validator(parsed_data)