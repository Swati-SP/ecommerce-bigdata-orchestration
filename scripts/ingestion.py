import pandas as pd
import os

print("🚀 Starting Data Ingestion...")

# Ensure processed folder exists
os.makedirs("data/processed", exist_ok=True)

# Load main batch data
file_path = "data/raw/ecommerce_data.csv"
df = pd.read_csv(file_path)

# ================= LOAD LIVE DATA =================
try:
    live_df = pd.read_csv("data/raw/live_data.csv")

    # Ensure same columns (VERY IMPORTANT)
    live_df = live_df[df.columns]

    # Merge both datasets
    df = pd.concat([df, live_df], ignore_index=True)

    print("📡 Live data merged successfully!")

except Exception as e:
    print("⚠️ No live data found or error:", e)

# ================= REMOVE DUPLICATES PROPERLY =================
# Use customer_id to avoid overwriting growth
df = df.drop_duplicates(subset=["customer_id"])

# ================= SAVE =================
df.to_csv("data/processed/ingested_data.csv", index=False)

print("💾 Ingested data saved to data/processed/ingested_data.csv")

# ================= DEBUG (VERY IMPORTANT) =================
print("\n📊 First 5 Rows:")
print(df.head())

print("\n📌 Dataset Info:")
print(df.info())

print("\n⚠️ Missing Values:")
print(df.isnull().sum())

print("\n📐 Dataset Shape:")
print(df.shape)

print(f"\n📈 Total rows after ingestion: {len(df)}")