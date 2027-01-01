from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

products = pd.read_csv(DATA_DIR / "products.csv")
sales = pd.read_csv(DATA_DIR / "sales.csv")

print("========== PRODUCT DATASET ==========")

print("\nFirst five products:")
print(products.head())

print("\nDataset shape:")
print(products.shape)

print("\nColumns:")
print(products.columns.tolist())

print("\nData types:")
print(products.dtypes)

print("\nMissing values:")
print(products.isnull().sum())

print("\nDuplicate product IDs:")
print(products["product_id"].duplicated().sum())

print("\nProduct categories:")
print(products["category"].value_counts())

print("\n========== SALES DATASET ==========")

print("\nFirst five sales:")
print(sales.head())

print("\nDataset shape:")
print(sales.shape)

print("\nColumns:")
print(sales.columns.tolist())

print("\nMissing values:")
print(sales.isnull().sum())

sales["date"] = pd.to_datetime(sales["date"], errors="coerce")

print("\nSales date range:")
print(sales["date"].min(), "to", sales["date"].max())

print("\nTotal units sold:")
print(sales["units_sold"].sum())

print("\n========== DATASET CONNECTION ==========")

product_ids = set(products["product_id"].astype(str))
sales_ids = set(sales["product_id"].astype(str))

print("\nTotal unique products:", len(product_ids))
print("Products appearing in sales:", len(sales_ids))

missing_products = sales_ids - product_ids
print("\nMissing product IDs:", missing_products)

sales_summary = sales.groupby("product_id")["units_sold"].sum()

print("\nTop 10 selling products:")
print(sales_summary.sort_values(ascending=False).head(10))

print("\nDataset inspection completed!")
