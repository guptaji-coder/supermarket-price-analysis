import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("supermarket_sales.csv",skiprows=3)

# Display first rows
print("Dataset Preview:")
print(df.head())

# Create Total Sales column
df["Total_Sales"] = df["Price"] * df["Quantity"]

# Total sales by category
category_sales = df.groupby("Category")["Total_Sales"].sum()
print("\nTotal Sales by Category:")
print(category_sales)

# Plot
category_sales.plot(kind="bar", figsize=(8,5))
plt.title("Total Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()
