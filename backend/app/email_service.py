from __future__ import annotations

import os
import smtplib
from email.message import EmailMessage
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).resolve().parents[2] / ".env")


def _is_email_disabled() -> bool:
    return os.getenv("EMAIL_DISABLED", "false").lower() == "true"


def send_sales_summary_email(
    recipient_email: str, summary: str, metrics: dict[str, Any]
) -> None:
    if _is_email_disabled():
        print("Email sending disabled")
        return

    smtp_host = os.getenv("SMTP_HOST")
    smtp_port = os.getenv("SMTP_PORT")
    smtp_user = os.getenv("SMTP_USER")
    smtp_password = os.getenv("SMTP_PASSWORD")

    if not smtp_host or not smtp_port or not smtp_user or not smtp_password:
        raise ValueError("SMTP configuration is incomplete")

    msg = EmailMessage()
    msg["Subject"] = "Sales Insight Report"
    msg["From"] = smtp_user
    msg["To"] = recipient_email

    body = (
        "Executive Sales Summary\n\n"
        f"{summary}\n\n"
        "Key Metrics:\n"
        f"Total Revenue: {metrics.get('total_revenue', 0)}\n"
        f"Total Units Sold: {metrics.get('total_units_sold', 0)}\n"
        f"Top Product Category: {metrics.get('top_product_category', 'Unknown')}\n"
        f"Cancelled Orders: {metrics.get('cancelled_orders', 0)}\n"
        "------------------------------------"
    )
    msg.set_content(body)

    print(f"Sending email to {recipient_email}")
    with smtplib.SMTP(smtp_host, int(smtp_port)) as smtp:
        smtp.starttls()
        smtp.login(smtp_user, smtp_password)
        smtp.send_message(msg)

    print("Email sent successfully")
