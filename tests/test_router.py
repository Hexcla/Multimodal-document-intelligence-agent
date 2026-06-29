from app.services.document_router import DocumentRouter

# Test Image
image_path = "uploads/receipt.jpg"

# Test Digital PDF
pdf_path = "uploads/sample_invoice.pdf"

print("=" * 50)

print("IMAGE TEST")
print(DocumentRouter.route(image_path))

print("=" * 50)

print("PDF TEST")
print(DocumentRouter.route(pdf_path))

print("=" * 50)