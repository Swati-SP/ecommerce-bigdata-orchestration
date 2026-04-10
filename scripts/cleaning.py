import pandas as pd
import os

print("🧹 Starting Data Cleaning...")

# Load data
df = pd.read_csv("data/processed/ingested_data.csv")

# Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# ================= CLEANING =================

# Fill missing satisfaction
df["satisfaction_level"] = df["satisfaction_level"].fillna("Unknown")

# Remove duplicates
df = df.drop_duplicates()

# Fix discount_applied column safely
df["discount_applied"] = df["discount_applied"].astype(str).str.upper()
df["discount_applied"] = df["discount_applied"].map({
    "TRUE": True,
    "FALSE": False
})

# Fill any remaining nulls
df["discount_applied"] = df["discount_applied"].fillna(False)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# ================= SAVE =================

# Ensure folder exists
os.makedirs("data/processed", exist_ok=True)

# Save cleaned data
df.to_csv("data/processed/cleaned_data.csv", index=False)

print("\n✅ Data Cleaning Completed & Saved!")