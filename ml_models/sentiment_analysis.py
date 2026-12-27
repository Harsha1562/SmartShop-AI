import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load labelled review dataset
df = pd.read_csv("data/reviews.csv")

# Separate input text and output labels
X = df["review_text"]
y = df["sentiment"]

# Convert text into numerical features
vectorizer = TfidfVectorizer(ngram_range=(1, 2))
X_vectorized = vectorizer.fit_transform(X)

# Train the machine learning model
model = LogisticRegression(max_iter=1000)
model.fit(X_vectorized, y)

def analyze_sentiment(review):
    review_vector = vectorizer.transform([review])
    prediction = model.predict(review_vector)
    return prediction[0]


if __name__ == "__main__":
    print("SMARTSHOP AI - SENTIMENT ANALYSIS")

    user_review = input("\nEnter a customer review: ")

    result = analyze_sentiment(user_review)

    print("\nPredicted Sentiment:", result.upper())