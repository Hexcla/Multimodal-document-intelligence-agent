from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Request
)

from fastapi.responses import (
    HTMLResponse
)

from fastapi.templating import (
    Jinja2Templates
)

from PIL import Image

from app.services.receipt_service import (
    process_receipt
)

from app.utils.file_utils import (
    save_uploaded_file,
    validate_extension,
    validate_file_size
)

from app.utils.logger import (
    logger
)

router = APIRouter()

templates = Jinja2Templates(
    directory="templates"
)


@router.get(
    "/",
    response_class=HTMLResponse
)
def home(
    request: Request
):

    logger.info(
        "Home Page Accessed"
    )

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@router.post("/upload")
async def upload_receipt(

    mode: str = Form(...),

    file: UploadFile = File(...)

):

    logger.info(
        f"Upload Started | "
        f"Mode={mode} | "
        f"File={file.filename}"
    )

    if not validate_extension(
        file.filename
    ):

        return {
            "error":
            "Invalid file type"
        }

    if not validate_file_size(
        file
    ):

        return {
            "error":
            "File size exceeded"
        }

    file_path = save_uploaded_file(
        file
    )

    image = Image.open(
        file_path
    )

    result = process_receipt(
        image,
        mode
    )

    logger.info(
        "Receipt Processing Completed"
    )

    return {
        "llm_output": result
    }