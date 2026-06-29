from app.services.classifier_service import DocumentClassifier

invoice_text = """
Invoice Number : INV-1001
Invoice Date : 29-06-2026
Vendor : ABC Technologies Pvt Ltd
GSTIN : 29ABCDE1234F1Z5
Subtotal : 6000
Grand Total : 7080
"""

result = DocumentClassifier.classify_document(invoice_text)

print("=" * 50)
print("CLASSIFICATION RESULT")
print("=" * 50)

print(result)