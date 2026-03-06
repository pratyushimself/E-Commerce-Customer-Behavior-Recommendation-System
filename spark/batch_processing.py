from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as _sum, window

# Initialize Spark
spark = SparkSession.builder \
    .appName("EcommerceSparkProcessing") \
    .getOrCreate()

# -------------------------------
# Batch Processing
# -------------------------------

# Read order items data
orders_df = spark.read.csv(
    "../data/raw/olist_order_items_dataset.csv",
    header=True,
    inferSchema=True
)

# Basic transformation
revenue_df = orders_df.groupBy("order_id") \
    .agg(_sum("price").alias("order_revenue"))

# Write processed output (parquet)
revenue_df.write.mode("overwrite") \
    .parquet("../data/processed/order_revenue_parquet")

print("Batch processing completed.")

# -------------------------------
# Streaming Simulation
# -------------------------------

# Simulated streaming source
stream_df = spark.readStream \
    .schema(orders_df.schema) \
    .csv("../data/raw/")

# Example streaming aggregation
stream_revenue = stream_df.groupBy(
    window(col("order_item_id").cast("timestamp"), "1 minute")
).agg(
    _sum("price").alias("total_stream_revenue")
)

query = stream_revenue.writeStream \
    .outputMode("complete") \
    .format("console") \
    .start()

# Wait for short duration
query.awaitTermination(10)

spark.stop()