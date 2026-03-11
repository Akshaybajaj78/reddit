# Sales Insight Automator

Upload sales CSV or XLSX files, generate AI summaries, and email results.

## Quick start

1. Copy `.env.example` to `.env` and update values.
2. Run `docker-compose up --build`.
3. Frontend: `http://localhost:3000`
4. Backend API: `http://localhost:8000/docs`

## Project layout

- `backend/` FastAPI app
- `frontend/` Next.js app
- `docker-compose.yml` Full stack setup

## Notes

- Uploads accept `.csv` and `.xlsx` files.
- Email and AI providers are stubbed; wire up in `backend/app/ai_service.py` and `backend/app/email_service.py`.
