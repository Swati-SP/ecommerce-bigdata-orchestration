import pandas as pd
import random

print("🚀 Generating Synthetic Big Data...")


# ================= PRODUCTS =================
products = []

categories = ["Electronics", "Clothing", "Home", "Sports"]

for i in range(1, 101):
    products.append({
        "product_id": i,
        "category": random.choice(categories),
        "price": random.randint(100, 5000)
    })

products_df = pd.DataFrame(products)
products_df.to_csv("data/raw/products.csv", index=False)

# ================= TRANSACTIONS (BIG DATA 🔥) =================
transactions = []

for i in range(5000):  # 🔥 Increase this to simulate big data
    transactions.append({
        "transaction_id": i,
        "customer_id": random.randint(100, 499),
        "product_id": random.randint(1, 100),
        "amount": round(random.uniform(50, 5000), 2),
        "date": f"2024-{random.randint(1,12)}-{random.randint(1,28)}"
    })

transactions_df = pd.DataFrame(transactions)
transactions_df.to_csv("data/raw/transactions.csv", index=False)

print("✅ Synthetic datasets created successfully!")
print("📊 Customers:", len(customers_df))
print("📦 Products:", len(products_df))
print("💳 Transactions:", len(transactions_df))