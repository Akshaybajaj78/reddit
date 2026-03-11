from fastapi import HTTPException, UploadFile
from email_validator import EmailNotValidError, validate_email

MAX_UPLOAD_SIZE_MB = 5
ALLOWED_EXTENSIONS = {".csv", ".xlsx"}


def validate_upload(file: UploadFile, email: str) -> None:
    if not file.filename:
        raise HTTPException(status_code=400, detail="File name is required")

    lower_name = file.filename.lower()
    if not any(lower_name.endswith(ext) for ext in ALLOWED_EXTENSIONS):
        raise HTTPException(
            status_code=400, detail="Only .csv or .xlsx files are allowed"
        )

    if file.size is not None and file.size > MAX_UPLOAD_SIZE_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail="File too large")

    try:
        validate_email(email)
    except EmailNotValidError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
