from ml_models.sentiment_analysis import analyze_sentiment
from fastapi import FastAPI
from ml_models.product_search import search_products
from ml_models.recommendation import recommend_products
from ml_models.budget_filter import filter_products

app = FastAPI(
    title="SmartShop AI API",
    description="AI-Based E-Commerce Assistant",
    version="1.0"
)

@app.get("/")
def home():
    return {"message": "Welcome to SmartShop AI API!"}


@app.get("/search")
def search(query: str):
    results = search_products(query)

    if results.empty:
        return {"message": "No matching products found."}

    return results[
        ["product_name", "category", "brand", "price", "rating", "similarity"]
    ].to_dict(orient="records")


@app.get("/recommend")
def recommend(product_name: str):
    from ml_models.recommendation import df, similarity_matrix

    matches = df[
        df["product_name"].str.lower() == product_name.lower()
    ]

    if matches.empty:
        return {"message": "Product not found."}

    product_index = matches.index[0]
    scores = list(enumerate(similarity_matrix[product_index]))
    scores = sorted(scores, key=lambda x: x[1], reverse=True)
    scores = [item for item in scores if item[0] != product_index][:3]

    recommendations = []

    for index, score in scores:
        product = df.iloc[index]
        recommendations.append({
            "product_name": product["product_name"],
            "category": product["category"],
            "price": float(product["price"]),
            "similarity": round(float(score), 3)
        })

    return recommendations


@app.get("/filter")
def budget_filter(max_budget: float, category: str = None):
    results = filter_products(max_budget, category)

    if results.empty:
        return {"message": "No products found within your budget."}

    return results[
        ["product_name", "category", "price", "rating"]
    ].to_dict(orient="records")
@app.get("/sentiment")
def sentiment(review: str):
    result = analyze_sentiment(review)

    return {
        "review": review,
        "sentiment": result
    }
    
        
