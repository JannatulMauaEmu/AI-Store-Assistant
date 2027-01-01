from pathlib import Path

import pandas as pd

from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.recommender import recommend_products


# ==========================================
# 1. FASTAPI APPLICATION
# ==========================================

app = FastAPI(
    title="StorePro AI",
    description="AI-powered product recommendation system",
    version="1.0"
)


# ==========================================
# 2. CORS CONFIGURATION
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    # Allow local development servers on other ports too.
    allow_origin_regex=r"^https?://(localhost|127\.0\.0\.1)(:\d+)?$",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ==========================================
# 3. LOAD DATASETS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

try:
    products = pd.read_csv(DATA_DIR / "products-v2.csv")
    sales = pd.read_csv(DATA_DIR / "sales.csv")

except FileNotFoundError as error:
    raise RuntimeError(f"Dataset file not found: {error}")


# Check required columns
required_product_columns = ["product_id", "name", "category", "price"]
required_sales_columns = ["product_id", "units_sold", "date"]

missing_product_columns = [
    column for column in required_product_columns
    if column not in products.columns
]

missing_sales_columns = [
    column for column in required_sales_columns
    if column not in sales.columns
]

if missing_product_columns:
    raise RuntimeError(
        f"Missing columns in products-v2.csv: {missing_product_columns}"
    )

if missing_sales_columns:
    raise RuntimeError(
        f"Missing columns in sales.csv: {missing_sales_columns}"
    )


# Normalize IDs so product and sales IDs can be joined consistently.
products["product_id"] = products["product_id"].astype(str)
sales["product_id"] = sales["product_id"].astype(str)

# Explicitly parse sales dates.
sales["date"] = pd.to_datetime(
    sales["date"],
    errors="coerce"
)

# Convert units_sold to numeric values.
sales["units_sold"] = pd.to_numeric(
    sales["units_sold"],
    errors="coerce"
).fillna(0)


# ==========================================
# 4. REQUEST MODEL
# ==========================================

class SearchRequest(BaseModel):
    query: str = Field(
        min_length=1,
        max_length=500
    )

    limit: int = Field(
        default=5,
        ge=1,
        le=50
    )


# ==========================================
# 5. HOME ENDPOINT
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Welcome to StorePro AI API",
        "status": "running"
    }


# ==========================================
# 6. GET ALL PRODUCTS
# ==========================================

@app.get("/products")
def get_products():
    return products.fillna("").to_dict(orient="records")


# ==========================================
# 7. GET PRODUCT BY ID
# ==========================================

@app.get("/products/{product_id}")
def get_product(product_id: str):
    result = products[
        products["product_id"] == str(product_id)
    ]

    if result.empty:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return result.fillna("").to_dict(orient="records")[0]


# ==========================================
# 8. AI PRODUCT RECOMMENDATIONS
# ==========================================

@app.post("/recommend")
def get_recommendations(request: SearchRequest):

    query = request.query.strip()

    if not query:
        raise HTTPException(
            status_code=400,
            detail="Search query cannot be empty"
        )

    try:
        results = recommend_products(
            query,
            top_n=request.limit
        )

        if results is None or results.empty:
            return {
                "query": query,
                "total_results": 0,
                "recommendations": [],
                "message": "No matching products found."
            }

        results = results.fillna("")

        return {
            "query": query,
            "total_results": len(results),
            "recommendations": results.to_dict(orient="records")
        }

    except Exception as error:
        print("Recommendation error:", error)

        raise HTTPException(
            status_code=500,
            detail=f"Product recommendation failed: {str(error)}"
        )


# ==========================================
# 9. SALES SUMMARY
# ==========================================

@app.get("/sales/summary")
def sales_summary():

    valid_dates = sales["date"].dropna()

    start_date = (
        valid_dates.min().date().isoformat()
        if not valid_dates.empty else None
    )

    end_date = (
        valid_dates.max().date().isoformat()
        if not valid_dates.empty else None
    )

    return {
        "total_sales_records": len(sales),

        "total_units_sold": int(
            sales["units_sold"].sum()
        ),

        "total_products": int(
            products["product_id"].nunique()
        ),

        "start_date": start_date,
        "end_date": end_date
    }


# ==========================================
# 10. TOP-SELLING PRODUCTS
# ==========================================

@app.get("/sales/top-products")
def top_products(
    limit: int = Query(
        default=10,
        ge=1,
        le=50
    )
):

    sales_data = (
        sales.groupby("product_id")["units_sold"]
        .sum()
        .reset_index()
    )

    result = sales_data.merge(
        products,
        on="product_id",
        how="left"
    )

    result = result.sort_values(
        by="units_sold",
        ascending=False
    ).head(limit)

    return result.fillna("").to_dict(orient="records")