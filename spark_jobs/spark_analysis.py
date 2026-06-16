from pyspark.sql import SparkSession
from pyspark.sql.functions import avg, max, min

# -----------------------------
# Create Spark Session
# -----------------------------

spark = SparkSession.builder \
    .appName("Electricity Demand Analysis") \
    .getOrCreate()

# -----------------------------
# Load Dataset
# -----------------------------

df = spark.read.csv(
    "data/processed/cleaned_demand_data.csv",
    header=True,
    inferSchema=True
)

# -----------------------------
# Show Dataset
# -----------------------------

print("\nDataset Preview:\n")

df.show(5)

# -----------------------------
# Dataset Schema
# -----------------------------

print("\nDataset Schema:\n")

df.printSchema()

# -----------------------------
# Summary Statistics
# -----------------------------

print("\nSummary Statistics:\n")

df.describe().show()

# -----------------------------
# Average Demand
# -----------------------------

print("\nAverage All India Demand:\n")

df.select(
    avg("All_India_Demand")
).show()

# -----------------------------
# Maximum Demand
# -----------------------------

print("\nMaximum Demand:\n")

df.select(
    max("All_India_Demand")
).show()

# -----------------------------
# Minimum Demand
# -----------------------------

print("\nMinimum Demand:\n")

df.select(
    min("All_India_Demand")
).show()

# -----------------------------
# Regional Demand Analysis
# -----------------------------

print("\nAverage Regional Demand:\n")

df.select(
    avg("North_Region").alias("North Avg"),
    avg("West_Region").alias("West Avg"),
    avg("South_Region").alias("South Avg"),
    avg("East_Region").alias("East Avg")
).show()

print("\nAverage Demand by Hour:\n")

df.groupBy("Hour").agg(
    avg("All_India_Demand").alias("Avg_Demand")
).orderBy("Hour").show()

print("\nPeak Demand Hour:\n")

df.groupBy("Hour") \
    .agg(avg("All_India_Demand").alias("Avg_Demand")) \
    .orderBy("Avg_Demand", ascending=False) \
    .show(1)

# -----------------------------
# Stop Spark Session
# -----------------------------

spark.stop()