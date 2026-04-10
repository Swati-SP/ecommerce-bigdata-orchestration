import time
import random
import pandas as pd
import os

print("🚀 Starting Live Data Generator...")

# Ensure folder exists
os.makedirs("data/raw", exist_ok=True)

file_path = "data/raw/live_data.csv"

# ✅ ALWAYS create file with header first time
columns = [
    "customer_id", "gender", "age", "city",
    "membership_type", "total_spend", "items_purchased",
    "average_rating", "discount_applied",
    "days_since_last_purchase", "satisfaction_level"
]

if not os.path.exists(file_path):
    pd.DataFrame(columns=columns).to_csv(file_path, index=False)

cities = ["New York", "Los Angeles", "Chicago", "Miami", "Houston"]
genders = ["Male", "Female"]
membership = ["Gold", "Silver", "Bronze"]
satisfaction = ["Satisfied", "Neutral", "Unsatisfied"]

while True:
    new_data = {
        "customer_id": random.randint(1000, 9999),
        "gender": random.choice(genders),
        "age": random.randint(18, 60),
        "city": random.choice(cities),
        "membership_type": random.choice(membership),
        "total_spend": round(random.uniform(100, 2000), 2),
        "items_purchased": random.randint(1, 20),
        "average_rating": round(random.uniform(1, 5), 1),
        "discount_applied": random.choice([True, False]),
        "days_since_last_purchase": random.randint(1, 60),
        "satisfaction_level": random.choice(satisfaction)
    }

    df = pd.DataFrame([new_data])[columns]

    # ✅ ALWAYS append WITHOUT header now
    df.to_csv(file_path, mode='a', header=False, index=False)

    print("📡 New Live Data Added:", new_data)

    time.sleep(5)