import numpy as np
import easyocr

from app.utils.logger import logger


reader = easyocr.Reader(
    ["en"]
)


def extract_text(image):

    try:

        logger.info(
            "OCR Extraction Started"
        )

        image_np = np.array(
            image
        )

        results = reader.readtext(
            image_np
        )

        extracted_text = []

        for bbox, text, confidence in results:

            extracted_text.append(
                {
                    "text": text,
                    "confidence": float(
                        confidence
                    ),
                    "bbox": bbox
                }
            )

        logger.info(
            f"OCR completed. "
            f"Detected {len(extracted_text)} text blocks."
        )

        return extracted_text

    except Exception as e:

        logger.exception(
            f"OCR Service Error: {e}"
        )

        return []