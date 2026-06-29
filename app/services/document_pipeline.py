from app.services.document_router import DocumentRouter
from app.services.extractor_factory import ExtractorFactory
from app.services.classifier_service import DocumentClassifier
from app.services.validation_factory import ValidationFactory
from app.services.decision_engine import DecisionEngine
from app.services.llm_correction_service import LLMCorrectionService
from app.services.confidence_service import ConfidenceService

from app.parsers.parser_factory import ParserFactory


class DocumentPipeline:

    @staticmethod
    def process_document(file_path: str):

        # --------------------------------------------------
        # Step 1 : Route Document
        # --------------------------------------------------

        route = DocumentRouter.route(file_path)

        extractor = ExtractorFactory.get_extractor(route)

        if route == "PDF_TEXT":

            text = extractor.extract_text_from_pdf(file_path)

        elif route == "OCR":

            text = extractor.extract_text(file_path)

        else:

            raise ValueError(
                f"Unsupported route: {route}"
            )

        # --------------------------------------------------
        # Step 2 : Document Classification
        # --------------------------------------------------

        classification = DocumentClassifier.classify_document(text)

        document_type = classification["document_type"]

        # --------------------------------------------------
        # Step 3 : Parsing
        # --------------------------------------------------

        parser = ParserFactory.get_parser(document_type)

        parsed = parser.parse(text)

        # --------------------------------------------------
        # Step 4 : Validation
        # --------------------------------------------------

        validation = ValidationFactory.validate(
            document_type,
            parsed
        )

        # --------------------------------------------------
        # Step 5 : Intelligent Decision
        # --------------------------------------------------

        llm_used = False

        if DecisionEngine.should_use_llm(
            parsed,
            validation
        ):

            parsed = LLMCorrectionService.correct(

                original_text=text,

                parsed_data=parsed,

                validation=validation

            )
            llm_used = True

        # --------------------------------------------------
        # Step 6 : Confidence Calculation
        # --------------------------------------------------

        confidence = ConfidenceService.calculate(

            classification,

            parsed,

            validation,

            llm_used

        )

        # --------------------------------------------------
        # Step 7 : Final Response
        # --------------------------------------------------

        return {

            "classification": classification,

            "parsed_data": parsed,

            "validation": validation,

            "confidence": confidence

        }