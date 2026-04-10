import dask.dataframe as dd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create folders
os.makedirs("output/charts", exist_ok=True)
os.makedirs("output/reports", exist_ok=True)

print("📊 Starting Data Analysis with Dask...")

# Load data using Dask
df = dd.read_csv("../data/processed/transformed_data.csv")
# ⚠️ Convert to Pandas for plotting
pdf = df.compute()

# 1️⃣ Total Spend by City
plt.figure()
pdf.groupby("city")["total_spend"].sum().plot(kind="bar")
plt.title("Total Spend by City")
plt.xlabel("City")
plt.ylabel("Total Spend")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("output/charts/spend_by_city.png")
plt.close()

# 2️⃣ Customer Category Count
plt.figure()
sns.countplot(x="customer_category", data=pdf)
plt.title("Customer Category Distribution")
plt.savefig("output/charts/customer_category.png")
plt.close()

# 3️⃣ Satisfaction Level Distribution
plt.figure()
sns.countplot(x="satisfaction_level", data=pdf)
plt.title("Satisfaction Level Distribution")
plt.savefig("output/charts/satisfaction.png")
plt.close()

# 4️⃣ Average Spend by Membership
plt.figure()
pdf.groupby("membership_type")["total_spend"].mean().plot(kind="bar")
plt.title("Average Spend by Membership Type")
plt.savefig("output/charts/membership_spend.png")
plt.close()

print("✅ Analysis Completed & Charts Saved!")

# 📊 Reports (use Pandas version for saving)

# 1️⃣ Total spend by city
city_report = pdf.groupby("city")["total_spend"].sum().reset_index()
city_report.to_csv("output/reports/city_spend_report.csv", index=False)

# 2️⃣ Customer category count
category_report = pdf["customer_category"].value_counts().reset_index()
category_report.columns = ["customer_category", "count"]
category_report.to_csv("output/reports/customer_category_report.csv", index=False)

# 3️⃣ Satisfaction level count
satisfaction_report = pdf["satisfaction_level"].value_counts().reset_index()
satisfaction_report.columns = ["satisfaction_level", "count"]
satisfaction_report.to_csv("output/reports/satisfaction_report.csv", index=False)

# 4️⃣ Average spend by membership
membership_report = pdf.groupby("membership_type")["total_spend"].mean().reset_index()
membership_report.to_csv("output/reports/membership_report.csv", index=False)

print("📄 Reports Generated Successfully!")