import pandas as pd
import os

print("🚀 Starting Data Ingestion...")

# Ensure processed folder exists
os.makedirs("data/processed", exist_ok=True)

# ================= LOAD MAIN CUSTOMER DATA =================
customers = pd.read_csv("data/raw/ecommerce_data.csv")

# ================= LOAD LIVE DATA =================
try:
    live_df = pd.read_csv("data/raw/live_data.csv")

    # Match columns
    live_df = live_df[customers.columns]

    # Merge
    customers = pd.concat([customers, live_df], ignore_index=True)

    print("📡 Live data merged successfully!")

except Exception as e:
    print("⚠️ No live data found or error:", e)

# ================= REMOVE DUPLICATES =================
customers = customers.drop_duplicates(subset=["customer_id"])

print(f"👥 Total customers after merge: {len(customers)}")

# ================= LOAD TRANSACTIONS =================
try:
    transactions = pd.read_csv("data/raw/transactions.csv")
    print(f"💳 Transactions loaded: {len(transactions)}")
except:
    print("⚠️ No transactions dataset found")
    transactions = pd.DataFrame()

# ================= LOAD PRODUCTS =================
try:
    products = pd.read_csv("data/raw/products.csv")
    print(f"📦 Products loaded: {len(products)}")
except:
    print("⚠️ No products dataset found")
    products = pd.DataFrame()

# ================= MERGE ALL DATA =================
if not transactions.empty:
    df = transactions.merge(customers, on="customer_id", how="left")

    if not products.empty:
        df = df.merge(products, on="product_id", how="left")

    print("🔗 Multi-dataset merge completed!")

else:
    df = customers  # fallback

# ================= SAVE =================
df.to_csv("data/processed/ingested_data.csv", index=False)

print("💾 Ingested data saved!")

# ================= DEBUG =================
print("\n📊 First 5 Rows:")
print(df.head())

print("\n📌 Dataset Info:")
print(df.info())

print("\n⚠️ Missing Values:")
print(df.isnull().sum())

print("\n📐 Dataset Shape:")
print(df.shape)

print(f"\n📈 Total rows after ingestion: {len(df)}")