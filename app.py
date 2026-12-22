
import streamlit as st
import pandas as pd
import plotly.express as px

# Page Configuration
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# Title
st.title("📊 Sales Data Analytics Dashboard")
st.write("Interactive Sales Performance Analysis")

# Load Dataset
df = pd.read_csv("data/sales.csv")
df["Date"] = pd.to_datetime(df["Date"])

# Sidebar Filters
st.sidebar.title("Dashboard Filters")

# Region Filter
st.sidebar.subheader("Region Filter")

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

# Product Filter
st.sidebar.subheader("Product Filter")

products = st.sidebar.multiselect(
    "Select Product",
    options=df["Product"].unique(),
    default=df["Product"].unique()
)

# Date Filter
st.sidebar.subheader("Date Filter")

start_date = st.sidebar.date_input(
    "Start Date",
    value=df["Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    value=df["Date"].max().date()
)

# Filter Dataset
filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Product"].isin(products)) &
    (df["Date"].dt.date >= start_date) &
    (df["Date"].dt.date <= end_date)
]

# Check Empty Dataset
if filtered_df.empty:
    st.warning("No sales records found for selected filters.")
    st.stop()

# KPI Metrics
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order_ID"].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"₹{total_sales:,.0f}")
col2.metric("Total Profit", f"₹{total_profit:,.0f}")
col3.metric("Total Orders", total_orders)

st.divider()

# Product-wise Sales
st.header("Product-wise Sales")

product_sales = filtered_df.groupby(
    "Product", as_index=False
)["Sales"].sum()

fig1 = px.bar(
    product_sales,
    x="Product",
    y="Sales",
    color="Product",
    title="Sales by Product",
    text="Sales"
)

st.plotly_chart(fig1, use_container_width=True)

# Monthly Sales Trend
st.header("Monthly Sales Trend")

monthly_sales = filtered_df.copy()
monthly_sales["Month"] = monthly_sales["Date"].dt.strftime("%b")

monthly_sales = monthly_sales.groupby(
    "Month", as_index=False
)["Sales"].sum()

fig2 = px.line(
    monthly_sales,
    x="Month",
    y="Sales",
    markers=True,
    title="Monthly Revenue"
)

st.plotly_chart(fig2, use_container_width=True)

# Region-wise Sales
st.header("Region-wise Sales")

region_sales = filtered_df.groupby(
    "Region", as_index=False
)["Sales"].sum()

fig3 = px.pie(
    region_sales,
    names="Region",
    values="Sales",
    title="Regional Sales Distribution"
)

st.plotly_chart(fig3, use_container_width=True)

# Category-wise Sales
st.header("Category-wise Sales")

category_sales = filtered_df.groupby(
    "Category", as_index=False
)["Sales"].sum()

fig4 = px.bar(
    category_sales,
    x="Category",
    y="Sales",
    color="Category",
    title="Category-wise Revenue"
)

st.plotly_chart(fig4, use_container_width=True)

# Sales Records
st.header("Sales Records")
st.dataframe(filtered_df, use_container_width=True)

# Success Message
st.success("Sales Analytics Dashboard Loaded Successfully!")
