import pandas as pd

file_path = "data/sales.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("Sales Data Extraction Successful!")
print("Total Rows:", len(df))
print("Total Columns:", len(df.columns))

print("\nFirst 5 Records:")
print(df.head())
