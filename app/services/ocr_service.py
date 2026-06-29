from app.services.ocr_correction_service import OCRCorrectionService

import easyocr


class OCRService:

    reader = easyocr.Reader(
        ["en"],
        gpu=False
    )

    @staticmethod
    def extract_text(image_path: str):

        result = OCRService.reader.readtext(

            image_path,

            detail=0,

            paragraph=True

        )
        text = "\n".join(result)

        text = OCRCorrectionService.correct(
            text
        )

        return text