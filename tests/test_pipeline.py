from app.services.document_pipeline import DocumentPipeline

result = DocumentPipeline.process_document(
    "uploads/sample_invoice.pdf"
)

print(result)