import os
import pandas as pd
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine

BASE_DIR = Path(__file__).resolve().parent.parent

load_dotenv(BASE_DIR / ".env")


def load_sales():

    csv_file = BASE_DIR / "data" / "cleaned_sales.csv"

    db_url = (
        f"postgresql+psycopg2://{os.getenv('DB_USER')}:"
        f"{os.getenv('DB_PASSWORD')}@"
        f"{os.getenv('DB_HOST')}:"
        f"{os.getenv('DB_PORT')}/"
        f"{os.getenv('DB_NAME')}"
    )

    engine = create_engine(db_url)

    df = pd.read_csv(csv_file)

    df.to_sql(
        "sales",
        engine,
        if_exists="append",
        index=False
    )

    print("Sales data loaded successfully!")

    engine.dispose()


if __name__ == "__main__":
    load_sales()