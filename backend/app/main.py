from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import pandas as pd

from app.recommender import recommend_products


# Create FastAPI application
app = FastAPI(
    title="StorePro AI",
    description="AI-powered product recommendation system",
    version="1.0"
)


# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Load datasets
products = pd.read_csv("data/products-v2.csv")
sales = pd.read_csv("data/sales.csv")


# Search request model
class SearchRequest(BaseModel):
    query: str
    limit: int = 5


# 1. Home endpoint
@app.get("/")
def home():
    return {
        "message": "Welcome to StorePro AI API",
        "status": "running"
    }


# 2. Get all products
@app.get("/products")
def get_products():
    return products.to_dict(orient="records")


# 3. Get product by ID
@app.get("/products/{product_id}")
def get_product(product_id: str):

    result = products[
        products["product_id"] == product_id
    ]

    if result.empty:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return result.to_dict(orient="records")[0]


# 4. AI product recommendations
@app.post("/recommend")
def get_recommendations(request: SearchRequest):

    if not request.query.strip():
        raise HTTPException(
            status_code=400,
            detail="Search query cannot be empty"
        )

    if not 1 <= request.limit <= 50:
        raise HTTPException(
            status_code=400,
            detail="Limit must be between 1 and 50"
        )

    results = recommend_products(
        request.query,
        top_n=request.limit
    )

    return {
        "query": request.query,
        "total_results": len(results),
        "recommendations": results.to_dict(
            orient="records"
        )
    }


# 5. Sales summary
@app.get("/sales/summary")
def sales_summary():

    return {
        "total_sales_records": len(sales),
        "total_units_sold": int(
            sales["units_sold"].sum()
        ),
        "total_products": int(
            products["product_id"].nunique()
        ),
        "start_date": str(sales["date"].min()),
        "end_date": str(sales["date"].max())
    }


# 6. Top-selling products
@app.get("/sales/top-products")
def top_products(
    limit: int = Query(default=10, ge=1, le=50)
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

    return result.to_dict(orient="records")
