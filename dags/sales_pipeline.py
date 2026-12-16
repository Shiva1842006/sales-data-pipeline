
from datetime import datetime
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

from airflow.sdk import DAG
from airflow.providers.standard.operators.bash import BashOperator


PROJECT = "/home/Shiva/sales-data-pipeline"
PYTHON = f"{PROJECT}/airflow-env/bin/python"

# Load environment variables from project .env
load_dotenv(Path(PROJECT) / ".env")


def load_sales_data():
    database_url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "5433")),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(database_url)

    df = pd.read_csv(f"{PROJECT}/data/cleaned_sales.csv")
    df.to_sql("sales", engine, if_exists="replace", index=False)

    print("Loaded", len(df), "records")


with DAG(
    dag_id="sales_data_pipeline",
    start_date=datetime(2026, 12, 16),
    schedule=None,
    catchup=False,
) as dag:

    extract = BashOperator(
        task_id="extract",
        bash_command=f"cd {PROJECT} && {PYTHON} src/extract.py"
    )

    transform = BashOperator(
        task_id="transform",
        bash_command=f"cd {PROJECT} && {PYTHON} src/transform.py"
    )

    load = BashOperator(
        task_id="load",
        python_callable=load_sales_data
    )

    extract >> transform >> load
