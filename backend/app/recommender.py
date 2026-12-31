
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load product dataset
products = pd.read_csv("data/products-v2.csv")


# Prepare product text
text_columns = [
    "name",
    "category",
    "color",
    "tags",
    "description"
]

products[text_columns] = products[text_columns].fillna("")

products["combined_text"] = (
    products["name"] + " " +
    products["category"] + " " +
    products["color"] + " " +
    products["tags"] + " " +
    products["description"]
)


# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer(
    lowercase=True,
    stop_words="english",
    ngram_range=(1, 2)
)


# Convert product descriptions into vectors
tfidf_matrix = vectorizer.fit_transform(
    products["combined_text"]
)


# Product recommendation function
def recommend_products(user_query, top_n=5):

    query_vector = vectorizer.transform([user_query])

    similarity_scores = cosine_similarity(
        query_vector,
        tfidf_matrix
    ).flatten()

    products_copy = products.copy()

    products_copy["similarity_score"] = similarity_scores

    recommendations = products_copy.sort_values(
        by="similarity_score",
        ascending=False
    )

    recommendations = recommendations[
        recommendations["similarity_score"] > 0
    ]

    return recommendations[
        [
            "product_id",
            "name",
            "category",
            "price",
            "stock_qty",
            "similarity_score"
        ]
    ].head(top_n)


# Test recommendation engine
if __name__ == "__main__":

    query = "comfortable running shoes for sports"

    results = recommend_products(query)

    print("Customer search:", query)
    print("\nRecommended products:")
    print(results.to_string(index=False))
