from pyspark.sql import SparkSession
from pyspark.sql.functions import sum as _sum

# spark session
spark = SparkSession.builder \
    .appName("EcommerceBatchProcessing") \
    .config("spark.hadoop.io.native.lib.available", "false") \
    .config("spark.sql.warehouse.dir", "file:///C:/temp") \
    .getOrCreate()

# input paths
orders_path = "file:///C:/Users/praty/OneDrive/Desktop/WIPRO/ecommerce-data-platform/data/raw/olist_orders_dataset.csv"
items_path = "file:///C:/Users/praty/OneDrive/Desktop/WIPRO/ecommerce-data-platform/data/raw/olist_order_items_dataset.csv"

# read csv
orders_df = spark.read.csv(orders_path, header=True, inferSchema=True)
items_df = spark.read.csv(items_path, header=True, inferSchema=True)

# join data
joined_df = orders_df.join(
    items_df,
    orders_df.order_id == items_df.order_id,
    "inner"
)

# revenue per customer
revenue_df = joined_df.groupBy("customer_id") \
    .agg(_sum("price").alias("total_revenue"))

# output path
output_path = "file:///C:/Users/praty/OneDrive/Desktop/WIPRO/ecommerce-data-platform/data/processed/customer_revenue"

# write parquet
revenue_df.write.mode("overwrite").parquet(output_path)

print("Batch Processing Completed")

spark.stop()