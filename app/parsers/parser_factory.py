from app.parsers.invoice_parser import InvoiceParser


class ParserFactory:

    @staticmethod
    def get_parser(document_type: str):

        parsers = {

            "Invoice": InvoiceParser,

            # "Receipt": ReceiptParser,
            # "Bank Statement": BankStatementParser,
            # "Payslip": PayslipParser,

        }

        parser = parsers.get(document_type)

        if parser is None:
            raise ValueError(f"No parser found for {document_type}")

        return parser