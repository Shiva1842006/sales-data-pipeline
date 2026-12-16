
import pandas as pd
from pathlib import Path

def clean_sales():

    base_dir = Path.home() / "sales-data-pipeline"

    input_file = base_dir / "data" / "sales.csv"
    output_file = base_dir / "data" / "cleaned_sales.csv"

    # Read CSV
    df = pd.read_csv(input_file, encoding="latin1")

    print("Original data:")
    print(df.head())

    # Remove duplicates
    df = df.drop_duplicates()

    # Remove rows with important missing values
    df = df.dropna(subset=["Order ID", "Sales", "Profit"])

    # Convert date columns
    df["Order Date"] = pd.to_datetime(df["Order Date"])
    df["Ship Date"] = pd.to_datetime(df["Ship Date"])

    # Save cleaned CSV
    df.to_csv(output_file, index=False)

    print("Sales data cleaned successfully!")
    print(f"Total records: {len(df)}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    clean_sales()
