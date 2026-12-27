
from ml_models.product_search import search_products
from ml_models.budget_filter import filter_products
from ml_models.sentiment_analysis import analyze_sentiment


def test_product_search():
    results = search_products("programming laptop")
    assert not results.empty


def test_budget_filter():
    results = filter_products(30000)
    assert not results.empty
    assert all(results["price"] <= 30000)


def test_sentiment_analysis():
    result = analyze_sentiment(
        "Excellent product and amazing quality"
    )
    assert result == "positive"
