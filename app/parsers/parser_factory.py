from app.parsers.invoice_parser import InvoiceParser
from app.parsers.receipt_parser_v2 import ReceiptParser
from app.parsers.bank_statement_parser import BankStatementParser


class ParserFactory:

    @staticmethod
    def get_parser(document_type: str):

        parsers = {

            "Invoice": InvoiceParser,

            "Receipt": ReceiptParser,

            "Bank Statement": BankStatementParser,

            # "Payslip": PayslipParser,
            # "Utility Bill": UtilityBillParser,

        }

        parser = parsers.get(document_type)

        if parser is None:
            raise ValueError(
                f"No parser found for {document_type}"
            )

        return parser