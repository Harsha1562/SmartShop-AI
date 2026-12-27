import pandas as pd

# Load product dataset
df = pd.read_csv("data/products.csv")


# Budget filtering function
def filter_products(max_budget, category=None):

    # Filter products within budget
    results = df[df["price"] <= max_budget]

    # Optional category filtering
    if category:
        results = results[
            results["category"].str.lower() == category.lower()
        ]

    # Sort by price
    results = results.sort_values(by="price")

    return results


# Test the function
if __name__ == "__main__":

    budget = float(input("Enter your maximum budget: "))

    category = input(
        "Enter category (Laptop/Smartphone/Headphones or press Enter for all): "
    )

    results = filter_products(
        budget,
        category if category else None
    )

    print("\nProducts within your budget:\n")

    if results.empty:
        print("No products found within your budget.")

    else:
        print(
            results[
                ["product_name", "category", "price", "rating"]
            ].to_string(index=False)
        )