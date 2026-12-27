import pandas as pd

# Load product dataset
df = pd.read_csv("data/products.csv")

# Display all products
print("SMARTSHOP AI PRODUCT DATA")

print(df)

# Display first 5 rows
print("\nFirst 5 products:")
print(df.head())

# Display dataset information
print("\nDataset Information:")
print(df.info())

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())
