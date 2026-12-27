import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv("data/products.csv")

# 1. Total number of products
print("Total Products:", len(df))

# 2. Product categories
print("\nProducts by Category:")
print(df["category"].value_counts())

# 3. Average product price
print("\nAverage Product Price:")
print(df["price"].mean())

# 4. Most expensive product
print("\nMost Expensive Product:")
print(df.loc[df["price"].idxmax()])

# 5. Highest-rated product
print("\nHighest Rated Product:")
print(df.loc[df["rating"].idxmax()])

# 6. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 7. Product category chart
plt.figure(figsize=(8, 5))

sns.countplot(data=df, x="category")

plt.title("Number of Products by Category")
plt.xlabel("Product Category")
plt.ylabel("Number of Products")

plt.tight_layout()
plt.show()

# 8. Product price chart
plt.figure(figsize=(9, 5))

sns.barplot(data=df, x="product_name", y="price")

plt.title("Product Price Comparison")
plt.xlabel("Product")
plt.ylabel("Price (INR)")

plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.show()
