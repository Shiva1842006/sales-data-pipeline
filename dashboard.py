
import streamlit as st
import pandas as pd
import plotly.express as px
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

# Load environment variables
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Sales Analytics Dashboard")
st.caption("Superstore Sales Data Analysis")


@st.cache_data
def load_data():

    database_url = URL.create(
        "postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "5433")),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(database_url)

    df = pd.read_sql("SELECT * FROM sales", engine)
    df["Order Date"] = pd.to_datetime(df["Order Date"])

    return df


try:
    df = load_data()

    st.sidebar.header("Filters")

    regions = ["All"] + sorted(
        df["Region"].dropna().unique().tolist()
    )

    categories = ["All"] + sorted(
        df["Category"].dropna().unique().tolist()
    )

    selected_region = st.sidebar.selectbox(
        "Select Region", regions
    )

    selected_category = st.sidebar.selectbox(
        "Select Category", categories
    )

    filtered = df.copy()

    if selected_region != "All":
        filtered = filtered[
            filtered["Region"] == selected_region
        ]

    if selected_category != "All":
        filtered = filtered[
            filtered["Category"] == selected_category
        ]

    sales = filtered["Sales"].sum()
    profit = filtered["Profit"].sum()
    orders = filtered["Order ID"].nunique()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Sales", f"${sales:,.2f}")
    col2.metric("Total Profit", f"${profit:,.2f}")
    col3.metric("Total Orders", f"{orders:,}")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Sales by Category")

        category_data = (
            filtered.groupby("Category")["Sales"]
            .sum()
            .reset_index()
        )

        fig1 = px.bar(
            category_data,
            x="Category",
            y="Sales",
            color="Category"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

    with right:
        st.subheader("Sales by Region")

        region_data = (
            filtered.groupby("Region")["Sales"]
            .sum()
            .reset_index()
        )

        fig2 = px.pie(
            region_data,
            names="Region",
            values="Sales",
            hole=0.4
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    st.subheader("Monthly Sales Trend")

    filtered["Month"] = (
        filtered["Order Date"]
        .dt.to_period("M")
        .astype(str)
    )

    monthly = (
        filtered.groupby("Month")["Sales"]
        .sum()
        .reset_index()
    )

    fig3 = px.line(
        monthly,
        x="Month",
        y="Sales",
        markers=True
    )

    st.plotly_chart(
        fig3,
        use_container_width=True
    )

    st.subheader("Sales Data")

    st.dataframe(
        filtered,
        use_container_width=True
    )

except Exception as e:
    st.error(f"Dashboard Error: {e}")
