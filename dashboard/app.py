import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ================= PAGE CONFIG =================
st.set_page_config(page_title="E-commerce Dashboard", layout="wide")

# ================= TITLE =================
st.title("🛒 E-commerce Analytics Dashboard")
st.markdown("Analyze customer behavior, spending trends, and business insights")

# ================= LOAD DATA =================
df = pd.read_csv("data/processed/transformed_data.csv")

# ================= SIDEBAR =================
st.sidebar.header("🔍 Filter Data")

city = st.sidebar.multiselect(
    "Select City",
    df["city"].unique(),
    default=df["city"].unique()
)

membership = st.sidebar.multiselect(
    "Membership Type",
    df["membership_type"].unique(),
    default=df["membership_type"].unique()
)

category = st.sidebar.multiselect(
    "Customer Category",
    df["customer_category"].unique(),
    default=df["customer_category"].unique()
)

# ================= FILTER =================
filtered_df = df[
    (df["city"].isin(city)) &
    (df["membership_type"].isin(membership)) &
    (df["customer_category"].isin(category))
]

# ⚠️ Handle empty data
if filtered_df.empty:
    st.warning("No data available for selected filters")
    st.stop()

# ================= KPI SECTION =================
st.subheader("📊 Key Metrics")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("👥 Customers", len(filtered_df))
col2.metric("💰 Revenue", f"{filtered_df['total_spend'].sum():,.0f}")
col3.metric("⭐ Avg Rating", f"{filtered_df['average_rating'].mean():.2f}")
col4.metric("🛍 Avg Items", f"{filtered_df['items_purchased'].mean():.1f}")

# 🔥 NEW KPI
churn_rate = (len(filtered_df[filtered_df["churn_risk"] == "High Risk"]) / len(filtered_df)) * 100
col5.metric("⚠️ Churn Rate", f"{churn_rate:.2f}%")

st.markdown("---")

# ================= BUSINESS INSIGHTS =================
st.markdown("### 🧠 Business Insights")

top_city = filtered_df.groupby("city")["total_spend"].sum().idxmax()
high_value_count = len(filtered_df[filtered_df["customer_category"] == "High Value"])
high_risk = len(filtered_df[filtered_df["churn_risk"] == "High Risk"])

st.success(f"📍 Highest revenue comes from **{top_city}**. Focus marketing here.")
st.warning(f"⚠️ {high_risk} customers are at HIGH churn risk. Retention needed.")
st.info(f"💰 {high_value_count} high-value customers drive major revenue.")

# 🚨 ALERT SYSTEM
if churn_rate > 30:
    st.error("🚨 High churn risk detected! Immediate action required.")
elif churn_rate > 15:
    st.warning("⚠️ Moderate churn risk. Monitor closely.")
else:
    st.success("✅ Churn under control.")

st.markdown("---")

# ================= CHARTS =================
st.subheader("📈 Insights")

col1, col2 = st.columns(2)

# Spend by city
with col1:
    fig, ax = plt.subplots(figsize=(6,4))
    filtered_df.groupby("city")["total_spend"].sum().plot(
        kind="bar", color="skyblue", ax=ax
    )
    ax.set_title("Total Spend by City")
    ax.set_ylabel("Spend")
    st.pyplot(fig)

# Customer segmentation
with col2:
    fig, ax = plt.subplots(figsize=(6,4))
    sns.countplot(
        data=filtered_df,
        x="customer_category",
        palette="Set2",
        ax=ax
    )
    ax.set_title("Customer Segmentation")
    st.pyplot(fig)

# ================= SECOND ROW =================
col1, col2 = st.columns(2)

# Satisfaction pie
with col1:
    fig, ax = plt.subplots(figsize=(5,4))
    filtered_df["satisfaction_level"].value_counts().plot(
        kind="pie", autopct="%1.1f%%", ax=ax
    )
    ax.set_title("Customer Satisfaction")
    st.pyplot(fig)

# Membership spend
with col2:
    fig, ax = plt.subplots(figsize=(6,4))
    filtered_df.groupby("membership_type")["total_spend"].mean().plot(
        kind="bar", color="orange", ax=ax
    )
    ax.set_title("Avg Spend by Membership")
    st.pyplot(fig)

# ================= CHURN RISK =================
st.markdown("### ⚠️ Churn Risk Analysis")

fig, ax = plt.subplots(figsize=(5,3))
sns.countplot(
    data=filtered_df,
    x="churn_risk",
    palette="coolwarm",
    ax=ax
)
ax.set_title("Customer Churn Risk")
st.pyplot(fig)

# ================= RECOMMENDATIONS =================
st.markdown("### 🎯 Recommended Actions")

st.dataframe(filtered_df[[
    "customer_id",
    "customer_category",
    "churn_risk",
    "recommendation"
]])

# ================= DOWNLOAD =================
st.markdown("### 📥 Download Data")

csv = filtered_df.to_csv(index=False).encode('utf-8')

st.download_button(
    "Download Filtered Data",
    csv,
    "filtered_data.csv",
    "text/csv"
)

# ================= TABLE =================
st.subheader("📄 Data Preview")
st.dataframe(filtered_df)

# ================= AI CHATBOT =================
st.markdown("### 🤖 AI Assistant")

question = st.text_input("Ask something about your data")

if question:
    q = question.lower()

    # 💰 Revenue / Spending
    if "revenue" in q or "spend" in q or "spending" in q:
        top_city = filtered_df.groupby("city")["total_spend"].sum().idxmax()
        st.write(f"💰 Highest spending comes from {top_city}")

    # ⚠️ Churn
    elif "churn" in q or "risk" in q:
        high_risk = len(filtered_df[filtered_df["churn_risk"] == "High Risk"])
        st.write(f"⚠️ {high_risk} customers are at high churn risk")

    # 👥 Customers
    elif "customer" in q or "users" in q:
        st.write(f"👥 Total customers: {len(filtered_df)}")

    # ⭐ Rating
    elif "rating" in q or "review" in q:
        avg_rating = filtered_df["average_rating"].mean()
        st.write(f"⭐ Average rating is {avg_rating:.2f}")

    else:
        st.write("🤖 Try asking about revenue, spending, churn, customers, or rating")

# ================= FOOTER =================
st.markdown("---")
st.markdown("🚀 Developed by Swati Prajapati | Big Data Orchestration Project")