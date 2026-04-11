from pyspark.sql import SparkSession

print("⚡ Starting PySpark Processing...")

spark = SparkSession.builder \
    .appName("Ecommerce Processing") \
    .getOrCreate()

df = spark.read.csv("data/processed/cleaned_data.csv", header=True, inferSchema=True)

df.groupBy("city").sum("total_spend").show()

spark.stop()

print("✅ PySpark Processing Done!")