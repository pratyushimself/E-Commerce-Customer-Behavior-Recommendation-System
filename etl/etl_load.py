import pandas as pd
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas

conn = snowflake.connector.connect(
    user='PRATYUSHIMSELF',
    password='Iampratyus23and',
    account='axhymeq-zy50572',
    warehouse='ECOMMERCE_WH',
    database='ECOMMERCE_DB',
    schema='RAW',
    authenticator='snowflake'
)

# orders
orders_df = pd.read_csv(r"C:\Users\praty\OneDrive\Desktop\WIPRO\ecommerce-data-platform\data\raw\olist_orders_dataset.csv")
orders_df.columns = [col.upper() for col in orders_df.columns]

success, nchunks, nrows, _ = write_pandas(
    conn,
    orders_df,
    table_name="ORDERS_RAW"
)

print("Orders loaded:", success, "Rows:", nrows)

# customers
customers_df = pd.read_csv(r"C:\Users\praty\OneDrive\Desktop\WIPRO\ecommerce-data-platform\data\raw\olist_customers_dataset.csv")
customers_df.columns = [col.upper() for col in customers_df.columns]

success, nchunks, nrows, _ = write_pandas(
    conn,
    customers_df,
    table_name="CUSTOMERS_RAW"
)

print("Customers loaded:", success, "Rows:", nrows)

conn.close()

print("ETL Completed.")