
from pathlib import Path

import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================================
# 1. LOAD PRODUCT DATASET
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "products-v2.csv"

products = pd.read_csv(DATA_PATH)


# ==========================================
# 2. VALIDATE DATASET COLUMNS
# ==========================================

text_columns = [
    "name",
    "category",
    "color",
    "tags",
    "description"
]

required_columns = [
    "product_id",
    "name",
    "category",
    "price",
    "stock_qty"
]

missing_columns = [
    column for column in required_columns + text_columns
    if column not in products.columns
]

if missing_columns:
    raise ValueError(
        f"Missing dataset columns: {missing_columns}"
    )


# ==========================================
# 3. PREPARE PRODUCT TEXT
# ==========================================

for column in text_columns:

    products[column] = (
        products[column]
        .fillna("")
        .astype(str)
    )


products["combined_text"] = (
    products["name"] + " " +
    products["category"] + " " +
    products["color"] + " " +
    products["tags"] + " " +
    products["description"]
).str.strip()


# ==========================================
# 4. CREATE TF-IDF VECTORIZER
# ==========================================

vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    ngram_range=(1, 2)
)


# Convert product text into TF-IDF vectors

tfidf_matrix = vectorizer.fit_transform(
    products["combined_text"]
)


# ==========================================
# 5. PRODUCT RECOMMENDATION FUNCTION
# ==========================================

def recommend_products(user_query, top_n=5):

    # Validate query

    if not isinstance(user_query, str) or not user_query.strip():
        return pd.DataFrame(
            columns=[
                "product_id",
                "name",
                "category",
                "price",
                "stock_qty",
                "similarity_score"
            ]
        )

    if not 1 <= top_n <= 50:
        raise ValueError("top_n must be between 1 and 50")


    # Convert user query into TF-IDF vector

    query_vector = vectorizer.transform(
        [user_query.strip()]
    )


    # Calculate cosine similarity

    similarity_scores = cosine_similarity(
        query_vector,
        tfidf_matrix
    ).flatten()


    # Create recommendation dataframe

    products_copy = products.copy()

    products_copy["similarity_score"] = similarity_scores


    # Sort products by similarity score

    recommendations = products_copy.sort_values(
        by="similarity_score",
        ascending=False,
        kind="stable"
    )


    # Remove products with zero similarity

    recommendations = recommendations[
        recommendations["similarity_score"] > 0
    ]


    # Select required columns

    recommendations = recommendations[
        [
            "product_id",
            "name",
            "category",
            "price",
            "stock_qty",
            "similarity_score"
        ]
    ]


    return recommendations.head(top_n).reset_index(drop=True)


# ==========================================
# 6. TEST RECOMMENDATION ENGINE
# ==========================================

if __name__ == "__main__":

    query = "comfortable running shoes for sports"

    results = recommend_products(
        query,
        top_n=5
    )

    print("\nCustomer search:", query)

    print("\nRecommended products:")

    if results.empty:

        print("No matching products found.")

    else:

        print(
            results.to_string(index=False)
        )
