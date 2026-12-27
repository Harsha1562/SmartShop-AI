import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Load product dataset
df = pd.read_csv("data/products.csv")


# Combine product information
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


# Calculate similarity between all products
similarity_matrix = cosine_similarity(tfidf_matrix)


# Recommendation function
def recommend_products(product_name, top_n=3):

    # Find selected product
    matches = df[
        df["product_name"].str.lower() == product_name.lower()
    ]

    if matches.empty:
        print("Product not found!")
        return

    product_index = matches.index[0]

    # Get similarity scores
    scores = list(enumerate(similarity_matrix[product_index]))

    # Sort products by similarity
    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    # Exclude selected product itself
    scores = [
        item for item in scores
        if item[0] != product_index
    ]

    # Select top recommendations
    scores = scores[:top_n]

    print("\nRecommended Products:\n")

    for index, score in scores:

        print("Product:", df.iloc[index]["product_name"])
        print("Category:", df.iloc[index]["category"])
        print("Price:", df.iloc[index]["price"])
        print("Similarity:", round(score, 3))
        print("------------------------")


# Test recommendation system
if __name__ == "__main__":

    selected_product = input(
        "Enter a product name: "
    )

    recommend_products(selected_product)