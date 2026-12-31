import pandas as pd

products = pd.read_csv("data/products-v2.csv")

products["combined_text"] = (products["name"] + " " + products["category"] + " " + products["color"] + " " + products["tags"] + " " + products["description"])

products["combined_text"] = products["combined_text"].str.lower()
print(products["combined_text"].head())
print("\nTotal products:", len(products))