from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("Spark Test") \
    .getOrCreate()

df = spark.read.csv(r"C:\Users\praty\OneDrive\Desktop\WIPRO\ecommerce-data-platform\data\raw\olist_orders_dataset.csv", header=True)

print("Row count:", df.count())

spark.stop()