import re


class BankStatementParser:

    PATTERNS = {
        "account_holder": [
            r"account\s*holder[:\s]*(.+)",
            r"name[:\s]*(.+)"
        ],

        "account_number": [
            r"account\s*number[:\s]*([0-9Xx\-]+)"
        ],

        "statement_period": [
            r"statement\s*period[:\s]*(.+)"
        ],

        "opening_balance": [
            r"opening\s*balance[:\s₹Rs.]*([0-9,\.]+)"
        ],

        "closing_balance": [
            r"closing\s*balance[:\s₹Rs.]*([0-9,\.]+)"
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

        result["transactions"] = cls.extract_transactions(text)

        return result

    @staticmethod
    def extract_transactions(text: str):

        transactions = []

        pattern = (
            r"(\d{2}[/-]\d{2}[/-]\d{4})\s+"
            r"(.+?)\s+"
            r"([0-9,]+\.\d{2})\s+"
            r"([0-9,]+\.\d{2})"
        )

        matches = re.findall(pattern, text)

        for match in matches:

            transactions.append({
                "date": match[0],
                "description": match[1].strip(),
                "amount": match[2],
                "balance": match[3]
            })

        return transactions