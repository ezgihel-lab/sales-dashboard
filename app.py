import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("My First Sales Dashboard")

data = pd.read_csv("sales.csv")

# --- Sidebar filter ---
st.sidebar.header("Filters")
regions = ["All"] + sorted(data["Region"].unique().tolist())
choice = st.sidebar.selectbox("Region", regions)

if choice != "All":
    data = data[data["Region"] == choice]

# --- KPI row (three side by side) ---
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Total Revenue", f"${data['Revenue'].sum():,}")
with col2:
    st.metric("Total Units Sold", f"{data['Units'].sum():,}")
with col3:
    avg = data.groupby("Month")["Revenue"].sum().mean()
    st.metric("Avg Revenue / Month", f"${avg:,.0f}")

# --- Charts side by side ---
left, right = st.columns(2)
with left:
    st.subheader("Revenue by Month")
    st.bar_chart(data.groupby("Month", sort=False)["Revenue"].sum())
with right:
    st.subheader("Units by Month")
    st.bar_chart(data.groupby("Month", sort=False)["Units"].sum())

# --- Raw table ---
st.subheader("Raw Data")
st.dataframe(data)