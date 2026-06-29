from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Request
)

from fastapi.responses import HTMLResponse

from fastapi.templating import Jinja2Templates

from app.services.document_pipeline import (
    DocumentPipeline
)

from app.utils.file_utils import (
    save_uploaded_file,
    validate_extension,
    validate_file_size
)

from app.utils.logger import logger

router = APIRouter()

templates = Jinja2Templates(
    directory="templates"
)


@router.get(
    "/",
    response_class=HTMLResponse
)
def home(request: Request):

    logger.info("Home Page Accessed")

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@router.post("/upload")
async def upload_document(

    mode: str = Form(...),

    file: UploadFile = File(...)

):

    logger.info(
        f"Upload Started | "
        f"Mode={mode} | "
        f"File={file.filename}"
    )

    if not validate_extension(file.filename):
        return {
            "error": "Invalid file type"
        }

    if not validate_file_size(file):
        return {
            "error": "File size exceeded"
        }

    file_path = save_uploaded_file(file)

    result = DocumentPipeline.process_document(
        file_path
    )

    logger.info(
        "Document Processing Completed"
    )

    return result