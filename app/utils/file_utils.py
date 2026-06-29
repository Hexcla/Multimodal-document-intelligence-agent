import os
import uuid
import shutil

from app.config.settings import settings
from app.config.constants import (
    ALLOWED_DOCUMENT_TYPES,
    MAX_FILE_SIZE_MB
)


def create_upload_folder():
    """
    Creates upload directory
    if it does not exist.
    """

    os.makedirs(
        settings.UPLOAD_FOLDER,
        exist_ok=True
    )


def generate_file_name(
    filename: str
) -> str:
    """
    Generates unique filename.
    """

    extension = os.path.splitext(
        filename
    )[1]

    return (
        f"{uuid.uuid4()}"
        f"{extension}"
    )


def validate_extension(
    filename: str
) -> bool:
    """
    Validates image extension.
    """

    extension = (
        os.path.splitext(
            filename
        )[1]
        .lower()
    )

    return (
        extension
        in ALLOWED_DOCUMENT_TYPES
    )


def validate_file_size(
    uploaded_file
) -> bool:
    """
    Validate uploaded file size.
    """

    uploaded_file.file.seek(
        0,
        os.SEEK_END
    )

    size_mb = (
        uploaded_file.file.tell()
        /
        (1024 * 1024)
    )

    uploaded_file.file.seek(0)

    return (
        size_mb <= MAX_FILE_SIZE_MB
    )


def save_uploaded_file(
    uploaded_file
) -> str:
    """
    Saves uploaded file and
    returns file path.
    """

    create_upload_folder()

    unique_file_name = (
        generate_file_name(
            uploaded_file.filename
        )
    )

    file_path = os.path.join(
        settings.UPLOAD_FOLDER,
        unique_file_name
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            uploaded_file.file,
            buffer
        )

    return file_path


def delete_file(
    file_path: str
):
    """
    Deletes file if exists.
    """

    if os.path.exists(
        file_path
    ):

        os.remove(
            file_path
        )


def get_file_extension(
    filename: str
) -> str:
    """
    Returns file extension.
    """

    return (
        os.path.splitext(
            filename
        )[1]
        .lower()
    )


def file_exists(
    file_path: str
) -> bool:
    """
    Checks file existence.
    """

    return os.path.exists(
        file_path
    )