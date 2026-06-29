import re


class ReceiptParser:

    PATTERNS = {
        "merchant": [
            r"merchant[:\s]*(.+)",
            r"store[:\s]*(.+)"
        ],

        "receipt_number": [
            r"receipt\s*(?:no|number)?[:\s]*([A-Za-z0-9\-]+)"
        ],

        "date": [
            r"date[:\s]*([0-9\-\/]+)"
        ],

        "subtotal": [
            r"subtotal[:\s]*[₹Rs.\s]*([0-9,\.]+)"
        ],

        "tax": [
            r"tax[:\s]*[₹Rs.\s]*([0-9,\.]+)"
        ],

        "grand_total": [
            r"grand\s*total[:\s]*[₹Rs.\s]*([0-9,\.]+)",
            r"total[:\s]*[₹Rs.\s]*([0-9,\.]+)"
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