import pandas as pd

print("⚙️ Starting Feature Engineering...")

# Load cleaned data
df = pd.read_csv("data/processed/cleaned_data.csv")

# ================= BASIC FEATURES =================

# 1️⃣ Customer Category based on spending
def customer_category(spend):
    if spend > 1000:
        return "High Value"
    elif spend > 500:
        return "Medium Value"
    else:
        return "Low Value"

df["customer_category"] = df["total_spend"].apply(customer_category)

# 2️⃣ Purchase Frequency Category
def purchase_frequency(days):
    if days < 20:
        return "Frequent"
    elif days < 40:
        return "Occasional"
    else:
        return "Rare"

df["purchase_frequency"] = df["days_since_last_purchase"].apply(purchase_frequency)

# 3️⃣ Rating Category
def rating_category(rating):
    if rating >= 4:
        return "Good"
    elif rating >= 3:
        return "Average"
    else:
        return "Poor"

df["rating_category"] = df["average_rating"].apply(rating_category)

# ================= ADVANCED FEATURES =================

# 4️⃣ Customer Recommendation System
def recommendation(row):
    if row["customer_category"] == "High Value":
        return "Give Loyalty Rewards"
    elif row["satisfaction_level"] == "Unsatisfied":
        return "Offer Discount"
    else:
        return "Send Promotion Email"

df["recommendation"] = df.apply(recommendation, axis=1)

# 5️⃣ Churn Risk Analysis
def churn_risk(days):
    if days > 40:
        return "High Risk"
    elif days > 20:
        return "Medium Risk"
    else:
        return "Low Risk"

df["churn_risk"] = df["days_since_last_purchase"].apply(churn_risk)

# ================= SAVE =================

df.to_csv("data/processed/transformed_data.csv", index=False)

print("✅ Feature Engineering Completed & Advanced Features Added!")



# ================= SAVE TRANSFORMED DATA =================
import os
import sqlite3

# Ensure folder exists
os.makedirs("data/processed", exist_ok=True)

# Save CSV (already doing probably)
df.to_csv("data/processed/transformed_data.csv", index=False)

print("💾 Transformed data saved to CSV!")

# ================= SAVE TO SQLITE DATABASE =================
conn = sqlite3.connect("data/ecommerce.db")

# Save data into table 'customers'
df.to_sql("customers", conn, if_exists="replace", index=False)

conn.close()

print("💾 Data saved to SQLite database!")