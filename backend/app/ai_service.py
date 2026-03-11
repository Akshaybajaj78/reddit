from __future__ import annotations

import os
from typing import Any

from dotenv import load_dotenv
from google import genai

load_dotenv()

GEMINI_MODEL = "models/gemini-2.5-flash"


def _mock_summary(metrics: dict[str, Any]) -> str:
    revenue_by_region = metrics.get("revenue_by_region", {}) or {"Unknown": 0}
    strongest_region = max(revenue_by_region, key=revenue_by_region.get)

    return (
        "Sales performance was led by "
        f"{metrics.get('top_product_category', 'Unknown')} in the {strongest_region} "
        "region, with total revenue of "
        f"{metrics.get('total_revenue', 0)} across "
        f"{metrics.get('total_units_sold', 0)} units. "
        f"Cancelled orders totaled {metrics.get('cancelled_orders', 0)}."
    )


def generate_sales_summary(metrics: dict[str, Any]) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    provider = os.getenv("AI_PROVIDER", "mock").lower()

    if provider == "gemini" and api_key:
        try:
            print("Using Gemini API")
            client = genai.Client(api_key=api_key)

            prompt = (
                "You are a sales analyst. Based on the following metrics, "
                "generate a short executive summary for leadership.\n\n"
                "Metrics:\n"
                f"- Total Revenue: {metrics.get('total_revenue', 0)}\n"
                f"- Total Units Sold: {metrics.get('total_units_sold', 0)}\n"
                f"- Revenue by Region: {metrics.get('revenue_by_region', {})}\n"
                f"- Top Product Category: {metrics.get('top_product_category', 'Unknown')}\n"
                f"- Cancelled Orders: {metrics.get('cancelled_orders', 0)}\n\n"
                "Return a concise business insight paragraph."
            )

            response = client.models.generate_content(
                model=GEMINI_MODEL,
                contents=prompt,
            )

            text = getattr(response, "text", None)
            if not text:
                raise ValueError("Empty response from Gemini")
            return text.strip()
        except Exception as exc:
            print(f"Gemini error: {exc}")

    print("Falling back to mock summary")
    return _mock_summary(metrics)
