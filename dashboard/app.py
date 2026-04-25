import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

theme = st.toggle("🌙 Dark Mode")

if theme:
    bg_color = "#0E1117"
    text_color = "white"
else:
    bg_color = "white"
    text_color = "black"

st.markdown(f"""
    <style>
    .stApp {{
        background-color: {bg_color};
        color: {text_color};
    }}
    </style>
""", unsafe_allow_html=True)


# ================= PAGE CONFIG =================
st.set_page_config(page_title="E-commerce Dashboard", layout="wide")

# ================= TITLE =================
st.title("🛒 E-commerce Analytics Dashboard")
st.markdown("Analyze customer behavior, spending trends, and business insights")

# ================= DATA UPLOAD =================
st.sidebar.header("📂 Upload Data")

uploaded_file = st.sidebar.file_uploader("Upload CSV Dataset", type=["csv"])

transactions = None  # 🔥 important

if uploaded_file is not None:
    df_uploaded = pd.read_csv(uploaded_file)

    # 🔥 Detect dataset type
    if "transaction_id" in df_uploaded.columns:
        transactions = df_uploaded
        st.success("Transaction dataset uploaded successfully!")

        # Load default customer dataset
        df = pd.read_csv("data/raw/ecommerce_data.csv")

    else:
        df = df_uploaded
        st.success("Customer dataset uploaded successfully!")

else:
    df = pd.read_csv("data/raw/ecommerce_data.csv")
    st.info("Using default dataset")
# Preview
st.subheader("📄 Dataset Preview")
st.dataframe(df.head())
st.write("Total rows in dataset:", len(df))

# ================= REAL-TIME INPUT =================
st.markdown("### ➕ Add New Customer (Real-Time Ingestion)")

with st.form("add_data_form"):
    col1, col2 = st.columns(2)

    with col1:
        customer_id = st.number_input("Customer ID", step=1)
        age = st.number_input("Age", step=1)
        city_input = st.text_input("City")
        total_spend = st.number_input("Total Spend")

    with col2:
        gender = st.selectbox("Gender", ["Male", "Female"])
        membership_type = st.selectbox("Membership", ["Gold", "Silver", "Bronze"])
        items_purchased = st.number_input("Items Purchased", step=1)
        rating = st.slider("Rating", 1.0, 5.0)

    submitted = st.form_submit_button("Add Customer")

    if submitted:
        new_row = {
            "customer_id": customer_id,
            "gender": gender,
            "age": age,
            "city": city_input,
            "membership_type": membership_type,
            "total_spend": total_spend,
            "items_purchased": items_purchased,
            "average_rating": rating,
            "discount_applied": False,
            "days_since_last_purchase": 1,
            "satisfaction_level": "Satisfied"
        }

        new_df = pd.DataFrame([new_row])

          # 👉 Merge with main dataset
        df = pd.concat([df, new_df], ignore_index=True)

        st.success("New customer added successfully!")
        if st.checkbox("Show Full Dataset"):
            st.dataframe(df)
        else:
            st.dataframe(df.tail())

        # ================= FEATURE ENGINEERING =================
        def customer_category(spend):
            if spend > 1000:
                return "High Value"
            elif spend > 500:
                return "Medium Value"
            else:
                return "Low Value"

        def churn_risk(days):
            if days > 40:
                return "High Risk"
            elif days > 20:
                return "Medium Risk"
            else:
                return "Low Risk"

        def recommendation(row):
            if row["customer_category"] == "High Value":
                return "Give Loyalty Rewards"
            elif row["satisfaction_level"] == "Unsatisfied":
                return "Offer Discount"
            else:
                return "Send Promotion Email"

        new_df["customer_category"] = new_df["total_spend"].apply(customer_category)
        new_df["churn_risk"] = new_df["days_since_last_purchase"].apply(churn_risk)
        new_df["recommendation"] = new_df.apply(recommendation, axis=1)

        # ================= STORE IN SESSION =================
        if "live_data" not in st.session_state:
            st.session_state.live_data = pd.DataFrame()

        st.session_state.live_data = pd.concat(
            [st.session_state.live_data, new_df],
            ignore_index=True
        )

        st.success("✅ New data added & updated instantly!")

# ================= LOAD DATA =================
df = pd.read_csv("data/processed/transformed_data.csv")

# ================= NAVIGATION =================
page = st.sidebar.radio("📊 Select View", [
    "Overview",
    "Customer Analysis",
    "Transaction Analysis",
    "Product Analysis"
])

# 🔥 Merge real-time data
if "live_data" in st.session_state:
    df = pd.concat([df, st.session_state.live_data], ignore_index=True)

# ================= SIDEBAR =================
st.sidebar.markdown("## 📊 Filters")

# 🌆 City Filter (Collapsible)
with st.sidebar.expander("🏙️ Select City", expanded=True):
    city = st.multiselect(
        "City",
        df["city"].unique(),
        default=df["city"].unique()[:2]  # show only 2 by default
    )

# 💳 Membership Filter
with st.sidebar.expander("💳 Membership Type"):
    membership = st.multiselect(
        "Membership",
        df["membership_type"].unique(),
        default=df["membership_type"].unique()
    )

# 👥 Category Filter
with st.sidebar.expander("👥 Customer Category"):
    category = st.multiselect(
        "Category",
        df["customer_category"].unique(),
        default=df["customer_category"].unique()
    )

# 🔄 Reset Button
st.sidebar.markdown("---")
if st.sidebar.button("🔄 Reset Filters"):
    st.rerun()

# 👩‍💻 Footer
st.sidebar.markdown("---")
st.sidebar.write("👩‍💻 Developed by Swati")
# ================= FILTER =================
filtered_df = df[
    (df["city"].isin(city)) &
    (df["membership_type"].isin(membership)) &
    (df["customer_category"].isin(category))
]

if filtered_df.empty:
    st.warning("No data available for selected filters")
    st.stop()

if page == "Customer Analysis":

    st.subheader("📊 Key Metrics")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("👥 Customers", len(filtered_df))
    col2.metric("💰 Revenue", f"{filtered_df['total_spend'].sum():,.0f}")
    col3.metric("⭐ Avg Rating", f"{filtered_df['average_rating'].mean():.2f}")
    col4.metric("🛍 Avg Items", f"{filtered_df['items_purchased'].mean():.1f}")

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

    # 🎯 Pie Chart
    with col1:
        fig, ax = plt.subplots(figsize=(5,4))
        filtered_df["satisfaction_level"].value_counts().plot(
            kind="pie",
            autopct="%1.1f%%",
            colors=["#4CAF50", "#FFC107", "#F44336", "#9E9E9E"],
            ax=ax
        )
        ax.set_title("Customer Satisfaction")
        st.pyplot(fig)

    # 💰 Membership Spend
    with col2:
        fig, ax = plt.subplots(figsize=(6,4))
        filtered_df.groupby("membership_type")["total_spend"].mean().plot(
            kind="bar",
            color=["#CD7F32", "#C0C0C0", "#FFD700"],
            ax=ax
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

elif page == "Transaction Analysis":
    
    import plotly.express as px
    import plotly.graph_objects as go

    st.title("💳 Transaction Analysis")

    try:
        txn_df = pd.read_csv("data/raw/transactions.csv")
        txn_df["date"] = pd.to_datetime(txn_df["date"])

                # 📥 DOWNLOAD BUTTON
        

        csv = txn_df.to_csv(index=False).encode('utf-8')

        col1, col2 = st.columns([7,3])

        with col2:
            st.markdown("""
            <style>
            .download-btn {
                background-color: #6C63FF;
                color: white;
                padding: 10px 18px;
                border-radius: 8px;
                text-align: center;
                font-weight: bold;
             }
        
            </style>
          """, unsafe_allow_html=True)

            st.download_button(
            label="⬇️ Download Report",
            data=csv,
            file_name="transaction_report.csv",
            mime="text/csv"
         )
            
        # ================= KPIs (COLORFUL CARDS) =================
        st.markdown("### 📊 Key Metrics")

        col1, col2, col3 = st.columns(3)

        col1.markdown(f"""
        <div style='background-color:#E3F2FD;padding:15px;border-radius:10px'>
        <h4>Total Transactions</h4>
        <h2>{len(txn_df)}</h2>
        </div>
        """, unsafe_allow_html=True)

        col2.markdown(f"""
        <div style='background-color:#E8F5E9;padding:15px;border-radius:10px'>
        <h4>Total Revenue</h4>
        <h2>₹{txn_df['amount'].sum():,.0f}</h2>
        </div>
        """, unsafe_allow_html=True)

        col3.markdown(f"""
        <div style='background-color:#FFF3E0;padding:15px;border-radius:10px'>
        <h4>Avg Transaction</h4>
        <h2>₹{txn_df['amount'].mean():.2f}</h2>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")
        

        # ================= MONTHLY TREND (PREMIUM UI) =================
        st.subheader("📈 Revenue Over Time")

        import plotly.graph_objects as go

        txn_df["month"] = txn_df["date"].dt.strftime("%b %Y")
        monthly = txn_df.groupby("month")["amount"].sum().reset_index()

        fig = go.Figure()

        fig.add_trace(go.Scatter(
        x=monthly["month"],
        y=monthly["amount"],
        mode='lines+markers',
        line=dict(color='#6C63FF', width=3),
        marker=dict(size=8, color='#6C63FF'),
        fill='tozeroy',
        fillcolor='rgba(108, 99, 255, 0.2)'
    ))

        fig.update_layout(
        title="Revenue Trend",
        xaxis_title="Month",
        yaxis_title="Revenue",
        template="plotly_white"
     )

        st.plotly_chart(fig, use_container_width=True)


        # ================= PAYMENT METHOD / DISTRIBUTION =================
        st.subheader("💳 Transactions Distribution")

        txn_df["day"] = txn_df["date"].dt.day_name()

        dist = txn_df["day"].value_counts().reset_index()
        dist.columns = ["day", "count"]

        import plotly.express as px

        fig_pie = px.pie(
        dist,
        names="day",
        values="count",
        hole=0.4,
        color_discrete_sequence=px.colors.qualitative.Set3
     )

        st.plotly_chart(fig_pie, use_container_width=True)

     # ================= TOP CUSTOMERS =================
        st.subheader("🏆 Top Customers by Revenue")

        top_customers = txn_df.groupby("customer_id")["amount"].sum().sort_values(ascending=False).head(5).reset_index()

        import plotly.express as px

        fig_top = px.bar(
        top_customers,
        x="amount",
        y="customer_id",
        orientation='h',
        color="amount",
        color_continuous_scale="plasma"
     )

        st.plotly_chart(fig_top, use_container_width=True)

        # ================= DAY OF WEEK =================
        st.subheader("📅 Transactions by Day of Week")

        txn_df["day"] = txn_df["date"].dt.day_name()

        day_data = txn_df["day"].value_counts().reset_index()
        day_data.columns = ["day", "count"]

        fig_day = px.bar(
        day_data,
        x="day",
        y="count",
        color="count",
        color_continuous_scale="blues"
     )

        st.plotly_chart(fig_day, use_container_width=True)

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("🏆 Top Customers")

            if transactions is not None:
                top_customers = (
                transactions.groupby("customer_id")["amount"]
                .sum()
                .sort_values(ascending=False)
                .head(5)
              )

                st.dataframe(top_customers)

            else:
                 st.info("Upload transaction dataset to view top customers")

        # ================= HIGH VALUE =================
        st.subheader("⚠️ High Value Transactions")

        if transactions is not None:
            high_txn = transactions[transactions["amount"] > 400]

            if not high_txn.empty:
                st.dataframe(high_txn)
            else:
                st.info("No high value transactions")

        else:
            st.info("Upload transaction dataset to view high value transactions")
        # ================= INSIGHTS =================
        st.markdown("### 🧠 Key Insights")

        peak_month = monthly.loc[monthly["amount"].idxmax()]["month"]

        st.success(f"📈 Highest revenue in {peak_month}")

    except:
        st.info("Upload transaction dataset to view top customers")

elif page == "Product Analysis":

    import plotly.express as px
    import plotly.graph_objects as go

    st.title("📦 Product Analysis")

    try:
        product_df = pd.read_csv("data/raw/products.csv")

        # ================= DOWNLOAD BUTTON =================
        csv = product_df.to_csv(index=False).encode('utf-8')

        col1, col2 = st.columns([8,2])
        with col2:
            st.download_button(
                label="⬇️ Download Report",
                data=csv,
                file_name="product_report.csv",
                mime="text/csv"
            )

        # ================= KPI CARDS =================
        st.markdown("### 📊 Key Metrics")

        avg_price = product_df["price"].mean()
        max_price = product_df["price"].max()
        min_price = product_df["price"].min()

        c1, c2, c3 = st.columns(3)

        c1.markdown(f"""
        <div style='background-color:#E3F2FD;padding:15px;border-radius:10px'>
        <h4>Avg Price</h4>
        <h2>₹{avg_price:.2f}</h2>
        </div>
        """, unsafe_allow_html=True)

        c2.markdown(f"""
        <div style='background-color:#E8F5E9;padding:15px;border-radius:10px'>
        <h4>Max Price</h4>
        <h2>₹{max_price:.0f}</h2>
        </div>
        """, unsafe_allow_html=True)

        c3.markdown(f"""
        <div style='background-color:#FFF3E0;padding:15px;border-radius:10px'>
        <h4>Min Price</h4>
        <h2>₹{min_price:.0f}</h2>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("---")

        # ================= CATEGORY DISTRIBUTION =================
        st.subheader("📦 Category Distribution")

        cat_dist = product_df["category"].value_counts().reset_index()
        cat_dist.columns = ["category", "count"]

        fig_pie = px.pie(
            cat_dist,
            names="category",
            values="count",
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Set3
        )

        st.plotly_chart(fig_pie, use_container_width=True)

        # ================= CATEGORY PRICE =================
        st.subheader("💰 Category-wise Revenue")

        cat_price = product_df.groupby("category")["price"].sum().reset_index()

        fig_bar = px.bar(
            cat_price,
            x="category",
            y="price",
            color="price",
            color_continuous_scale="viridis"
        )

        st.plotly_chart(fig_bar, use_container_width=True)

        # ================= TOP PRODUCTS =================
        st.subheader("🏆 Top Products")

        top_products = product_df.sort_values(by="price", ascending=False).head(5)

        fig_top = px.bar(
            top_products,
            x="price",
            y="product_id",
            orientation='h',
            color="price",
            color_continuous_scale="plasma"
        )

        st.plotly_chart(fig_top, use_container_width=True)

        # ================= PRICE DISTRIBUTION =================
        st.subheader("📈 Price Distribution")

        fig_hist = px.histogram(
          product_df,
          x="price",
          nbins=10,
          color_discrete_sequence=["#6C63FF"]  # purple theme
         )

        st.plotly_chart(fig_hist, use_container_width=True)

        # ================= HIGH VALUE PRODUCTS =================
        st.subheader("⚠️ High Price Products")

        high_price = product_df[product_df["price"] > product_df["price"].mean()]

        st.dataframe(high_price.head(10))

        # ================= INSIGHTS =================
        st.subheader("🧠 Key Insights")

        top_category = cat_price.sort_values(by="price", ascending=False).iloc[0]["category"]

        st.success(f"💰 {top_category} category generates highest revenue")
        st.info(f"📊 Average product price is ₹{avg_price:.2f}")
        st.warning(f"⚠️ {len(high_price)} products are priced above average")

    except:
        st.error("❌ Product data not found")

# ================= AI CHATBOT =================
st.markdown("### 🤖 AI Assistant")

question = st.text_input("Ask something about your data")

if question:
    q = question.lower()

    # 📈 Month Revenue (PUT FIRST - IMPORTANT)
    if "month" in q and "revenue" in q:
        txn_df["month"] = txn_df["date"].dt.strftime("%b %Y")
        monthly = txn_df.groupby("month")["amount"].sum()
        max_month = monthly.idxmax()
        st.write(f"📈 Highest revenue is in {max_month}")

    # 💰 Total Revenue
    elif "total revenue" in q:
        st.write(f"💰 Total revenue is ₹{txn_df['amount'].sum():,.0f}")

    # 🏆 Top Customer
    elif "top customer" in q:
        top = txn_df.groupby("customer_id")["amount"].sum().idxmax()
        st.write(f"🏆 Top customer is ID {top}")

    # 📅 Day-wise
    elif "day" in q:
        day = txn_df["date"].dt.day_name().value_counts().idxmax()
        st.write(f"📅 Most transactions happen on {day}")

    # 💰 City Revenue
    elif "revenue" in q or "spend" in q or "spending" in q:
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
        st.write("🤖 Try asking about revenue, month, customer, churn, or transactions")
# ================= FOOTER =================
st.markdown("---")
st.markdown("🚀 Developed by Swati Prajapati | Big Data Orchestration Project")