from app.services.pdf_service import PDFService
from app.services.ocr_service import OCRService


class ExtractorFactory:

    _extractors = {

        "PDF_TEXT": PDFService,

        "OCR": OCRService,

    }

    @classmethod
    def get_extractor(cls, route: str):

        extractor = cls._extractors.get(route)

        if extractor is None:

            raise ValueError(
                f"No extractor registered for '{route}'"
            )

        return extractor