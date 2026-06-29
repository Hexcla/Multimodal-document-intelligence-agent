from pathlib import Path
import fitz


class DocumentRouter:
    """
    Routes uploaded documents to the appropriate processing pipeline.
    """

    @staticmethod
    def is_pdf(file_path: str) -> bool:
        return Path(file_path).suffix.lower() == ".pdf"

    @staticmethod
    def is_image(file_path: str) -> bool:
        return Path(file_path).suffix.lower() in [
            ".jpg",
            ".jpeg",
            ".png",
            ".bmp",
            ".tiff",
        ]

    @staticmethod
    def is_digital_pdf(file_path: str) -> bool:
        """
        Returns True if the PDF contains embedded selectable text.
        """
        if not DocumentRouter.is_pdf(file_path):
            return False

        try:
            with fitz.open(file_path) as pdf:
                for page in pdf:
                    if page.get_text().strip():
                        return True
            return False

        except Exception:
            return False

    @staticmethod
    def route(file_path: str) -> str:
        """
        Decide which processing pipeline to use.
        """

        if DocumentRouter.is_image(file_path):
            return "OCR"

        if DocumentRouter.is_pdf(file_path):

            if DocumentRouter.is_digital_pdf(file_path):
                return "PDF_TEXT"

            return "OCR"

        raise ValueError("Unsupported file type.")