from app.parsers.invoice_parser import InvoiceParser

invoice_text = """
Invoice Number : INV-1001
Invoice Date : 29-06-2026
Vendor : ABC Technologies Pvt Ltd
GSTIN : 29ABCDE1234F1Z5
Subtotal : 6000
Tax : 1080
Grand Total : 7080
"""

result = InvoiceParser.parse(invoice_text)

print(result)