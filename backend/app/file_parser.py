from __future__ import annotations

import io
from typing import Any

import pandas as pd
from fastapi import HTTPException, UploadFile

REQUIRED_COLUMNS = [
    "Product_Category",
    "Region",
    "Units_Sold",
    "Revenue",
    "Status",
]


def _normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df.columns = [str(col).strip().lower() for col in df.columns]
    return df


async def parse_sales_file(file: UploadFile) -> dict[str, Any]:
    contents = await file.read()

    if not file.filename:
        raise HTTPException(status_code=400, detail="File name is required")

    lower_name = file.filename.lower()
    if lower_name.endswith(".csv"):
        df = pd.read_csv(io.BytesIO(contents))
    elif lower_name.endswith(".xlsx"):
        df = pd.read_excel(io.BytesIO(contents))
    else:
        raise HTTPException(status_code=400, detail="Unsupported file type")

    df = _normalize_columns(df)

    required_normalized = [col.lower() for col in REQUIRED_COLUMNS]
    missing = set(required_normalized) - set(df.columns)
    if missing:
        raise HTTPException(
            status_code=400,
            detail=f"Missing required columns: {', '.join(sorted(missing))}",
        )

    df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce").fillna(0)
    df["units_sold"] = pd.to_numeric(df["units_sold"], errors="coerce").fillna(0)
    df["status"] = df["status"].astype(str).str.strip().str.lower()
    df["region"] = df["region"].astype(str).str.strip()
    df["product_category"] = df["product_category"].astype(str).str.strip()

    total_revenue = float(df["revenue"].sum())
    total_units = int(df["units_sold"].sum())
    revenue_by_region = (
        df.groupby("region")["revenue"].sum().sort_values(ascending=False).to_dict()
    )

    if df["product_category"].empty:
        top_category = "Unknown"
    else:
        top_category = (
            df.groupby("product_category")["revenue"].sum().idxmax()
        )

    cancelled_orders = int((df["status"] == "cancelled").sum())

    return {
        "total_revenue": round(total_revenue, 2),
        "total_units_sold": total_units,
        "revenue_by_region": {k: round(float(v), 2) for k, v in revenue_by_region.items()},
        "top_product_category": top_category,
        "cancelled_orders": cancelled_orders,
    }
