import pandas as pd

# Read sales data
df = pd.read_csv("data/sales.csv", encoding="latin1")

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df = df.dropna(subset=["Order ID", "Sales", "Profit"])

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Save cleaned data
df.to_csv("data/cleaned_sales.csv", index=False)

print("Data Cleaning Successful!")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Cleaned data saved successfully!")
