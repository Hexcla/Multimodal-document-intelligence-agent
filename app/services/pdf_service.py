import fitz  # PyMuPDF


class PDFService:
    @staticmethod
    def extract_text_from_pdf(pdf_path: str) -> str:
        """
        Extract text from a digital PDF.

        Args:
            pdf_path: Path to the PDF file.

        Returns:
            Extracted text as a string.
        """
        text = ""

        with fitz.open(pdf_path) as pdf:
            for page in pdf:
                text += page.get_text()

        return text.strip()