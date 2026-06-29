from app.services.validation_service import ValidationService

invoice = {
    "subtotal": "6000",
    "tax": "1080",
    "grand_total": "7000"
}

print(
    ValidationService.validate_invoice(invoice)
)