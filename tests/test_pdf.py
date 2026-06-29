from app.services.pdf_service import PDFService

pdf_path = "uploads/sample_invoice.pdf"

text = PDFService.extract_text_from_pdf(pdf_path)

print(text)