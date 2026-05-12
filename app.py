import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="E-Commerce Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
df = pd.read_csv("superstore.csv", encoding="latin1")

# ---------------- DATA CLEANING ----------------
df["Order Date"] = pd.to_datetime(df["Order Date"])

# ---------------- SIDEBAR THEME ----------------
st.sidebar.title("⚙️ Dashboard Settings")

theme = st.sidebar.radio(
    "Select Theme",
    ["Dark", "Light"]
)

# ---------------- THEME COLORS ----------------
if theme == "Dark":

    background_color = "#0E1117"
    card_color = "#161B22"
    text_color = "white"
    metric_color = "#00FFAA"
    plot_template = "plotly_dark"

else:

    background_color = "#FFFFFF"
    card_color = "#F3F4F6"
    text_color = "black"
    metric_color = "#0068C9"
    plot_template = "plotly_white"

# ---------------- CUSTOM CSS ----------------
st.markdown(f"""
<style>

/* Main App */
.main {{
    background-color: {background_color};
    color: {text_color};
}}

/* Sidebar */
section[data-testid="stSidebar"] {{
    background-color: {card_color};
    width: 380px !important;
}}

/* Dashboard Title */
h1 {{
    text-align: center;
    font-size: 55px !important;
    color: {text_color};
    font-weight: bold;
}}

/* Metric Cards */
[data-testid="metric-container"] {{
    background-color: {card_color};
    padding: 20px;
    border-radius: 15px;
    box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
}}

/* Metric Values */
[data-testid="stMetricValue"] {{
    color: {metric_color};
    font-size: 34px;
    font-weight: bold;
}}

/* Metric Labels */
[data-testid="stMetricLabel"] {{
    color: {text_color};
    font-size: 18px;
}}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR FILTERS ----------------
st.sidebar.markdown("## 📌 Filters")

region = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

# ---------------- FILTER DATA ----------------
filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

# ---------------- KPI CALCULATIONS ----------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_quantity = filtered_df["Quantity"].sum()
total_orders = filtered_df["Order ID"].nunique()

# ---------------- TITLE ----------------
st.markdown(
    f"""
    <h1>
        📊 E-Commerce Sales Analytics Dashboard
    </h1>
    """,
    unsafe_allow_html=True
)

# ---------------- KPI CARDS ----------------
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="💰 Total Sales",
        value=f"${total_sales/1000:.2f}K"
    )

with col2:
    st.metric(
        label="📈 Total Profit",
        value=f"${total_profit/1000:.2f}K"
    )

with col3:
    st.metric(
        label="📦 Total Quantity",
        value=f"{total_quantity:,}"
    )

with col4:
    st.metric(
        label="🧾 Total Orders",
        value=f"{total_orders:,}"
    )

st.markdown("---")

# ---------------- MONTHLY SALES TREND ----------------
monthly_sales = filtered_df.groupby(
   pd.Grouper(key="Order Date", freq="MS")
)["Sales"].sum().reset_index()

fig_line = px.line(
    monthly_sales,
    x="Order Date",
    y="Sales",
    title="📅 Monthly Sales Trend",
    markers=True,
    template=plot_template
)

fig_line.update_layout(
    xaxis_title="Order Date",
    yaxis_title="Sales",
    title_font_size=24
)

st.plotly_chart(fig_line, use_container_width=True)

# ---------------- CHARTS ----------------
col5, col6 = st.columns(2)

# SALES BY CATEGORY
with col5:

    sales_by_category = (
        filtered_df.groupby("Category")["Sales"]
        .sum()
        .reset_index()
    )

    fig_bar = px.bar(
        sales_by_category,
        x="Category",
        y="Sales",
        color="Category",
        title="🛒 Sales by Category",
        template=plot_template
    )

    fig_bar.update_layout(title_font_size=22)

    st.plotly_chart(fig_bar, use_container_width=True)

# PROFIT BY REGION
with col6:

    profit_by_region = (
        filtered_df.groupby("Region")["Profit"]
        .sum()
        .reset_index()
    )

    fig_region = px.bar(
        profit_by_region,
        x="Region",
        y="Profit",
        color="Region",
        title="🌍 Profit by Region",
        template=plot_template
    )

    fig_region.update_layout(title_font_size=22)

    st.plotly_chart(fig_region, use_container_width=True)

st.markdown("---")

# ---------------- TOP PRODUCTS ----------------
top_products = (
    filtered_df.groupby("Product Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

fig_top = px.bar(
    top_products,
    x="Sales",
    y="Product Name",
    orientation="h",
    title="🏆 Top 10 Products by Sales",
    template=plot_template
)

fig_top.update_layout(
    yaxis=dict(autorange="reversed"),
    title_font_size=24
)

st.plotly_chart(fig_top, use_container_width=True)

st.markdown("---")

# ---------------- DATA PREVIEW ----------------
st.subheader("📂 Dataset Preview")

st.dataframe(
    filtered_df.head(10),
    use_container_width=True
)

# ---------------- FOOTER ----------------
st.markdown("---")

st.caption(
    "Built using Python, Pandas, Plotly and Streamlit 🚀"
)