import streamlit as st

# Page configuration
st.set_page_config(
    page_title="SmartShop AI",
    page_icon="🛍️",
    layout="wide"
)

# Application title
st.title("🛍️ SmartShop AI")
st.subheader("Your Intelligent Shopping Assistant")

st.write(
    "Welcome to SmartShop AI! "
    "Find products, discover recommendations, "
    "compare prices and analyze customer reviews."
)

st.divider()

# Sidebar
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Choose a feature",
    [
        "Home",
        "Product Search",
        "Recommendations",
        "Budget Filter",
        "Product Comparison",
        "Review Sentiment"
    ]
)

# Home page
if menu == "Home":
    st.header("Welcome to SmartShop AI")

    st.write("Explore our intelligent shopping features.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.info("🔍 Product Search")

    with col2:
        st.info("🤖 AI Recommendations")

    with col3:
        st.info("💰 Budget Filtering")
elif menu == "Product Search":

    st.header("🔍 AI Product Search")

    query = st.text_input(
        "What product are you looking for?",
        placeholder="Example: laptop for programming"
    )

    if st.button("Search Products"):
        if query:
            import requests

            try:
                response = requests.get(
                    "http://127.0.0.1:8000/search",
                    params={"query": query}
                )

                if response.status_code == 200:
                    results = response.json()

                    if isinstance(results, list) and results:
                        st.success("Products found!")

                        for product in results:
                            st.subheader(product["product_name"])
                            st.write("Category:", product["category"])
                            st.write("Brand:", product["brand"])
                            st.write("Price: ₹", product["price"])
                            st.write("Rating:", product["rating"])
                            st.write("Relevance:", round(product["similarity"], 3))
                            st.divider()
                    else:
                        st.warning("No matching products found.")
                else:
                    st.error("Could not search products.")

            except requests.exceptions.RequestException:
                st.error("Backend is not running. Please start FastAPI.")

        else:
            st.warning("Please enter a product name.")
elif menu == "Recommendations":

    st.header("🤖 AI Product Recommendations")

    product_name = st.selectbox(
        "Select a product",
        [
            "HP Pavilion Laptop",
            "Dell Inspiron Laptop",
            "Lenovo IdeaPad Laptop",
            "Samsung Galaxy S24",
            "OnePlus Nord",
            "Sony Wireless Headphones"
        ]
    )

    if st.button("Get Recommendations"):

        import requests

        try:
            response = requests.get(
                "http://127.0.0.1:8000/recommend",
                params={"product_name": product_name}
            )

            if response.status_code == 200:
                results = response.json()

                if isinstance(results, list) and results:
                    st.success("Recommended products for you!")

                    for product in results:
                        st.subheader(product["product_name"])
                        st.write("Category:", product["category"])
                        st.write("Price: ₹", product["price"])
                        st.write("Similarity:", product["similarity"])
                        st.divider()
                else:
                    st.warning("No recommendations found.")

            else:
                st.error("Unable to get recommendations.")

        except requests.exceptions.RequestException:
            st.error("Backend is not running.")
elif menu == "Budget Filter":

    st.header("💰 Find Products Within Your Budget")

    budget = st.number_input(
        "Enter your maximum budget (₹)",
        min_value=0,
        value=50000,
        step=1000
    )

    category = st.selectbox(
        "Select product category",
        ["All", "Laptop", "Smartphone", "Headphones"]
    )

    if st.button("Find Products"):

        import requests

        params = {"max_budget": budget}

        if category != "All":
            params["category"] = category

        try:
            response = requests.get(
                "http://127.0.0.1:8000/filter",
                params=params
            )

            if response.status_code == 200:
                results = response.json()

                if isinstance(results, list) and results:
                    st.success("Products found within your budget!")

                    for product in results:
                        st.subheader(product["product_name"])
                        st.write("Category:", product["category"])
                        st.write("Price: ₹", product["price"])
                        st.write("Rating:", product["rating"])
                        st.divider()
                else:
                    st.warning("No products found within this budget.")

            else:
                st.error("Unable to filter products.")

        except requests.exceptions.RequestException:
            st.error("Backend is not running.")
elif menu == "Product Comparison":

    st.header("⚖️ Compare Products")

    products = [
        "HP Pavilion Laptop",
        "Dell Inspiron Laptop",
        "Lenovo IdeaPad Laptop",
        "Samsung Galaxy S24",
        "OnePlus Nord",
        "Sony Wireless Headphones"
    ]

    col1, col2 = st.columns(2)

    with col1:
        product1 = st.selectbox(
            "Select first product",
            products,
            key="product1"
        )

    with col2:
        product2 = st.selectbox(
            "Select second product",
            products,
            index=1,
            key="product2"
        )

    if st.button("Compare Products"):

        if product1 == product2:
            st.warning("Please select two different products.")

        else:
            import pandas as pd

            from ml_models.product_comparison import df

            p1 = df[df["product_name"] == product1].iloc[0]
            p2 = df[df["product_name"] == product2].iloc[0]

            comparison = pd.DataFrame({
                "Feature": ["Brand", "Category", "Price", "Rating"],
                product1: [
                    p1["brand"],
                    p1["category"],
                    f"₹{p1['price']:,.2f}",
                    p1["rating"]
                ],
                product2: [
                    p2["brand"],
                    p2["category"],
                    f"₹{p2['price']:,.2f}",
                    p2["rating"]
                ]
            })

            st.success("Product comparison completed!")
            st.table(comparison.astype(str))
elif menu == "Review Sentiment":

    st.header("💬 Customer Review Sentiment Analysis")

    review = st.text_area(
        "Enter a customer review",
        placeholder="Example: This product is amazing and works perfectly."
    )

    if st.button("Analyze Sentiment"):

        if review.strip():

            import requests

            try:
                response = requests.get(
                    "http://127.0.0.1:8000/sentiment",
                    params={"review": review}
                )

                if response.status_code == 200:
                    result = response.json()
                    sentiment = result["sentiment"]

                    st.success("Sentiment Analysis Completed!")

                    if sentiment == "positive":
                        st.success("😊 Positive Review")
                    elif sentiment == "negative":
                        st.error("😞 Negative Review")
                    else:
                        st.info("😐 Neutral Review")

                else:
                    st.error("Unable to analyze the review.")

            except requests.exceptions.RequestException:
                st.error("Backend is not running.")

        else:
            st.warning("Please enter a review.")