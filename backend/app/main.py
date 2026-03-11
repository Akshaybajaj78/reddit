from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from .ai_service import generate_sales_summary
from .file_parser import parse_sales_file
from .security import validate_upload
from app.email_service import send_sales_summary_email

app = FastAPI(title="Sales Insight Automator", version="0.2.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health_check():
    return {"status": "ok"}


@app.post("/upload")
async def upload_sales_file(
    file: UploadFile = File(...),
    email: str = Form(...),
):
    try:
        validate_upload(file, email)
        metrics = await parse_sales_file(file)
        summary = generate_sales_summary(metrics)
        send_sales_summary_email(email, summary, metrics)
        return {"status": "success", "summary": summary, "metrics": metrics}
    except HTTPException:
        raise
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Internal server error") from exc
