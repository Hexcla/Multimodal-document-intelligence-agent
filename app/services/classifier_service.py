from typing import Dict


class DocumentClassifier:
    """
    Classifies a document based on weighted keyword matching.
    """

    DOCUMENT_KEYWORDS = {

        "Receipt": {
            "receipt": 10,
            "merchant": 6,
            "cashier": 5,
            "subtotal": 3,
            "grand total": 4,
            "payment": 3,
            "change": 2,
            "tax": 2,
        },

        "Invoice": {
            "invoice": 10,
            "invoice number": 10,
            "invoice date": 8,
            "vendor": 6,
            "gst": 5,
            "gstin": 8,
            "subtotal": 3,
            "grand total": 4,
            "tax invoice": 10,
        },

        "Bank Statement": {
            "account statement": 10,
            "account number": 8,
            "transaction": 6,
            "debit": 5,
            "credit": 5,
            "opening balance": 8,
            "closing balance": 8,
            "balance": 4,
        },

        "Payslip": {
            "employee": 5,
            "salary": 8,
            "gross pay": 10,
            "net pay": 10,
            "basic pay": 8,
            "deductions": 6,
        },

        "Utility Bill": {
            "consumer number": 10,
            "meter reading": 8,
            "billing period": 8,
            "electricity": 6,
            "water": 6,
            "gas": 6,
            "amount due": 8,
        },
    }

    @classmethod
    def calculate_scores(cls, text: str) -> Dict[str, int]:
        """
        Calculate a weighted score for every supported document type.
        """

        text = text.lower()

        scores = {}

        for document_type, keywords in cls.DOCUMENT_KEYWORDS.items():

            score = 0

            for keyword, weight in keywords.items():

                if keyword.lower() in text:
                    score += weight

            scores[document_type] = score

        return scores

    @staticmethod
    def calculate_confidence(scores: Dict[str, int]) -> float:
        """
        Calculate confidence percentage.
        """

        total_score = sum(scores.values())

        if total_score == 0:
            return 0.0

        highest_score = max(scores.values())

        confidence = (highest_score / total_score) * 100

        return round(confidence, 2)

    @classmethod
    def classify_document(cls, text: str) -> dict:
        """
        Classify the document based on keyword scores.
        """

        scores = cls.calculate_scores(text)

        document_type = max(scores, key=scores.get)

        confidence = cls.calculate_confidence(scores)

        return {
            "document_type": document_type,
            "confidence": confidence,
            "scores": scores
        }