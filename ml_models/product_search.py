import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load product dataset
df = pd.read_csv("data/products.csv")


# Combine product information into one text column
df["combined_features"] = (
    df["product_name"] + " " +
    df["category"] + " " +
    df["brand"] + " " +
    df["description"]
)


# Convert text into numerical vectors
vectorizer = TfidfVectorizer(stop_words="english")

tfidf_matrix = vectorizer.fit_transform(
    df["combined_features"]
)


# Product search function
def search_products(query):

    query_vector = vectorizer.transform([query])

    similarity_scores = cosine_similarity(
        query_vector,
        tfidf_matrix
    ).flatten()

    df["similarity"] = similarity_scores

    results = df.sort_values(
        by="similarity",
        ascending=False
    )

    return results[results["similarity"] > 0]


# Test the search
if __name__ == "__main__":

    user_query = input("What product are you looking for? ")

    results = search_products(user_query)

    print("\nSearch Results:\n")

    if results.empty:
        print("No matching products found.")

    else:
        print(
            results[
                ["product_name", "category", "price", "similarity"]
            ].to_string(index=False)
        )