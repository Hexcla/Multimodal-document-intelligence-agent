from app.parsers.receipt_parser_v2 import ReceiptParser

receipt_text = """
Merchant : Reliance Fresh
Receipt No : RCPT-2026-001
Date : 29-06-2026
Subtotal : 1250
Tax : 225
Grand Total : 1475
"""

result = ReceiptParser.parse(receipt_text)

print(result)