import pandas as pd

# Load product dataset
df = pd.read_csv("data/products.csv")


# Product comparison function
def compare_products(product1, product2):

    # Find first product
    p1 = df[
        df["product_name"].str.lower() == product1.lower()
    ]

    # Find second product
    p2 = df[
        df["product_name"].str.lower() == product2.lower()
    ]

    if p1.empty or p2.empty:
        print("One or both products were not found.")
        return

    # Get product details
    p1 = p1.iloc[0]
    p2 = p2.iloc[0]

    # Create comparison table
    comparison = pd.DataFrame({
        "Feature": [
            "Brand",
            "Category",
            "Price",
            "Rating",
            "Description"
        ],
        p1["product_name"]: [
            p1["brand"],
            p1["category"],
            p1["price"],
            p1["rating"],
            p1["description"]
        ],
        p2["product_name"]: [
            p2["brand"],
            p2["category"],
            p2["price"],
            p2["rating"],
            p2["description"]
        ]
    })

    print("\nPRODUCT COMPARISON\n")
    print(comparison.to_string(index=False))


# Test the function
if __name__ == "__main__":

    product1 = input("Enter first product name: ")
    product2 = input("Enter second product name: ")

    compare_products(product1, product2)