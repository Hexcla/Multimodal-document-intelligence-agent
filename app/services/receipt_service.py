from app.services.ocr_service import (
    extract_text
)

from app.services.llm_service import (
    extract_receipt_with_llm
)

from app.parsers.text_builder import (
    build_ocr_text
)

from app.parsers.layout_parser import (
    split_columns
)

from app.parsers.receipt_parser import (
    build_name_rows,
    build_receipt_items
)

from app.utils.confidence import (
    calculate_confidence
)

from app.utils.logger import (
    logger
)

from app.config.constants import (
    SUPPORTED_MODES
)


def process_receipt(
    image,
    mode: str
):
    """
    Main Receipt Processing Service

    Modes:
    - baseline
    - llm
    - hybrid
    """

    logger.info(
        f"Receipt Processing Started | Mode={mode}"
    )

    if mode not in SUPPORTED_MODES:

        logger.error(
            f"Invalid Mode Received: {mode}"
        )

        return {
            "error": "Invalid mode selected"
        }

    try:

        # ==================================
        # OCR EXTRACTION
        # ==================================

        ocr_result = extract_text(
            image
        )

        if not ocr_result:

            logger.error(
                "OCR returned empty result"
            )

            return {
                "error":
                "OCR extraction failed"
            }

        logger.info(
            f"OCR Blocks Detected: {len(ocr_result)}"
        )

        # ==================================
        # BASELINE MODE
        # ==================================

        if mode == "baseline":

            logger.info(
                "Running Baseline Parser"
            )

            qtys, names, prices = split_columns(
                ocr_result
            )

            rows = build_name_rows(
                names
            )

            baseline_result = (
                build_receipt_items(
                    rows,
                    prices
                )
            )

            logger.info(
                f"Baseline Items Extracted: "
                f"{len(baseline_result)}"
            )

            return {
                "mode": "baseline",
                "items": baseline_result
            }

        # ==================================
        # LLM MODE
        # ==================================

        elif mode == "llm":

            logger.info(
                "Running LLM Extraction"
            )

            ocr_text = build_ocr_text(
                ocr_result
            )

            llm_result = (
                extract_receipt_with_llm(
                    ocr_text
                )
            )

            logger.info(
                f"LLM Items Extracted: "
                f"{len(llm_result.get('items', []))}"
            )

            return {
                "mode": "llm",
                "items": llm_result.get(
                    "items",
                    []
                ),
                "subtotal": llm_result.get(
                    "subtotal",
                    0
                ),
                "tax": llm_result.get(
                    "tax",
                    0
                ),
                "grand_total": llm_result.get(
                    "grand_total",
                    0
                )
            }

        # ==================================
        # HYBRID MODE
        # ==================================

        elif mode == "hybrid":

            logger.info(
                "Running Hybrid Validation"
            )

            # Baseline

            qtys, names, prices = split_columns(
                ocr_result
            )

            rows = build_name_rows(
                names
            )

            baseline_result = (
                build_receipt_items(
                    rows,
                    prices
                )
            )

            # LLM

            ocr_text = build_ocr_text(
                ocr_result
            )

            llm_result = (
                extract_receipt_with_llm(
                    ocr_text
                )
            )

            # Confidence

            confidence = (
                calculate_confidence(
                    baseline_count=len(
                        baseline_result
                    ),
                    llm_count=len(
                        llm_result.get(
                            "items",
                            []
                        )
                    ),
                    subtotal=llm_result.get(
                        "subtotal",
                        0
                    ),
                    tax=llm_result.get(
                        "tax",
                        0
                    ),
                    grand_total=llm_result.get(
                        "grand_total",
                        0
                    )
                )
            )

            logger.info(
                f"Confidence Score: "
                f"{confidence}%"
            )

            return {
                "mode": "hybrid",
                "baseline": baseline_result,
                "llm": llm_result,
                "confidence": confidence
            }

    except Exception as e:

        logger.exception(
            f"Receipt Processing Failed: {e}"
        )

        return {
            "error": str(e)
        }