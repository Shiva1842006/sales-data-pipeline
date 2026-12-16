# Sales Data Pipeline

## Project Overview
Sales Data Pipeline is a data engineering project that automates sales data extraction, transformation, and loading (ETL).

It processes raw sales data from CSV files, stores the cleaned data in PostgreSQL, and displays business insights through an interactive dashboard.

## Technologies Used
- Python
- Pandas
- Apache Airflow
- PostgreSQL
- SQLAlchemy
- Docker
- Streamlit
- Plotly

## Project Workflow
1. **Extract:** Read sales data from CSV files.
2. **Transform:** Clean and process the sales data using Python and Pandas.
3. **Load:** Store the processed data in PostgreSQL.
4. **Automation:** Use Apache Airflow to manage ETL tasks.
5. **Visualization:** Display sales insights using Streamlit and Plotly.

## Project Structure
```text
sales-data-pipeline/
│
├── dags/
│   ├── sales_dag.py
│   └── sales_pipeline.py
│
├── data/
│   ├── sales.csv
│   └── cleaned_sales.csv
│
├── scripts/
│   ├── extract_sales.py
│   ├── clean_sales.py
│   └── load_sales.py
│
├── src/
│   ├── extract.py
│   └── transform.py
│
├── dashboard.py
├── Dockerfile
├── requirements.txt
└── README.md
```

## Dashboard Features
- Total Sales
- Total Profit
- Total Orders
- Sales by Category
- Sales by Region
- Monthly Sales Trend
- Region and Category Filters

## How to Run

1. Clone the repository:
```bash
git clone https://github.com/Shiva1842006/sales-data-pipeline.git
```

2. Navigate to the project:
```bash
cd sales-data-pipeline
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure your PostgreSQL database and environment variables in a local `.env` file.

5. Run the Streamlit dashboard:
```bash
streamlit run dashboard.py
```

## Learning Outcomes
- Understanding ETL concepts.
- Working with Python and Pandas.
- Automating workflows using Apache Airflow.
- Connecting Python applications with PostgreSQL.
- Building interactive dashboards.

## Author
**Shiva K**

GitHub: https://github.com/Shiva1842006
