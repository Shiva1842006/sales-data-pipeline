
import pandas as pd

# Read sales data
df = pd.read_csv("data/sales.csv")

# Calculate total amount
df["total_amount"] = df["quantity"] * df["price"]

# Display sales details
print("SALES REPORT")
print(df)

# Calculate total revenue
total_sales = df["total_amount"].sum()

print("\nTotal Orders:", len(df))
print("Total Revenue:", total_sales)
print("Total Quantity:", df["quantity"].sum())
