import re


class InvoiceParser:

    PATTERNS = {
        "invoice_number": [
            r"invoice\s*number[:\s]*([A-Za-z0-9\-\/]+)",
            r"invoice\s*no[:\s]*([A-Za-z0-9\-\/]+)"
        ],

        "invoice_date": [
            r"invoice\s*date[:\s]*([0-9\-\/]+)"
        ],

        "vendor": [
            r"vendor[:\s]*(.+)"
        ],

        "gstin": [
            r"gstin[:\s]*([A-Za-z0-9]+)"
        ],

        "subtotal": [
            r"subtotal[:\s]*[₹Rs.\s]*([0-9,\.]+)"
        ],

        "tax": [
            r"tax[:\s]*[₹Rs.\s]*([0-9,\.]+)"
        ],

        "grand_total": [
            r"grand\s*total[:\s]*[₹Rs.\s]*([0-9,\.]+)"
        ]
    }

    @classmethod
    def parse(cls, text: str):

        result = {}

        for field, patterns in cls.PATTERNS.items():

            result[field] = None

            for pattern in patterns:

                match = re.search(pattern, text, re.IGNORECASE)

                if match:
                    result[field] = match.group(1).strip()
                    break

        return result