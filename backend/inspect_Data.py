import pandas as pd

products = pd.read_csv("data/products-v2.csv")
sales = pd.read_csv("data/sales.csv")

print("====Product Dataset===")

print("\nFirst five products:")
print(products.head())

print("\nProduct dataset shape:")
print(products.shape)

print("\nProduct columns:")
print(products.columns.tolist())

print("\nProduct data types:")
print(products.dtypes)

print("\nMissing values in products:")
print(products.isnull().sum())

print("\nDublicate product IDs:")
print(products["product_id"].duplicated().sum())

print("\nProduct categories:")
print(products["category"].value_counts())

print("====Sales Dataset===")

print("\nFirst five sales:")
print(sales.head())

print("\nSales dataset shape:")
print(sales.shape)

print("\nSales columns:")
print(sales.columns.tolist())

print("\nSales data types:")
print(sales.dtypes)

print("\nMissing values in sales:")
print(sales.isnull().sum())

print("\nDublicate sales IDs:")
print(sales.duplicated().sum())

sales["date"] = pd.to_datetime(sales["date"], errors="coerce")

print("\nSales date range:")
print(sales["date"].min(), "to", sales["date"].max())

print("\nTotal units sold:")
print(sales["units_sold"].sum())

print("===Dataset Connection===")

product_ids = set(products["product_id"])
sales_ids = set(sales["product_id"])

print("\nTotal unique products:", len(product_ids))
print("Products appearing in sales:", len(sales_ids))

missing_products = sales_ids - product_ids
print("\nMissing product IDs:", missing_products)

sales_summary = sales.groupby("product_id")["units_sold"].sum()

print("\nTop 10 selling products:")
print(sales_summary.sort_values(ascending=False).head(10))

print("\nDataset inspection completed!")