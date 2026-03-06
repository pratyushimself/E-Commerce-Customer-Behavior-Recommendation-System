import pandas as pd
import snowflake.connector
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

conn = snowflake.connector.connect(
    user='PRATYUSHIMSELF',
    password='Iampratyus23and',
    account='axhymeq-zy50572',
    warehouse='ECOMMERCE_WH',
    database='ECOMMERCE_DB',
    schema='ANALYTICS'
)

query = """
SELECT CUSTOMER_ID, PRODUCT_ID, PURCHASE_COUNT
FROM USER_PRODUCT_INTERACTIONS
WHERE CUSTOMER_ID IN (
    SELECT CUSTOMER_ID
    FROM USER_PRODUCT_INTERACTIONS
    GROUP BY CUSTOMER_ID
    HAVING COUNT(*) >= 5
)
"""

df = pd.read_sql(query, conn)

print("Filtered rows:", len(df))

# pivot
matrix = df.pivot_table(
    index='CUSTOMER_ID',
    columns='PRODUCT_ID',
    values='PURCHASE_COUNT',
    fill_value=0
)

print("Matrix shape:", matrix.shape)

# similarity
similarity = cosine_similarity(matrix)

print("Similarity shape:", similarity.shape)

# recommendation
target_user = matrix.index[0]

user_index = list(matrix.index).index(target_user)
similar_users = similarity[user_index]

similar_user_index = np.argsort(similar_users)[-2]
similar_user = matrix.index[similar_user_index]

target_products = set(matrix.loc[target_user][matrix.loc[target_user] > 0].index)
similar_products = set(matrix.loc[similar_user][matrix.loc[similar_user] > 0].index)

recommended = list(similar_products - target_products)[:5]

print("Target user:", target_user)
print("Recommended products:", recommended)

# insert into snowflake
cursor = conn.cursor()

for product in recommended:
    cursor.execute(
        "INSERT INTO PRODUCT_RECOMMENDATIONS (customer_id, recommended_product_id) VALUES (%s, %s)",
        (target_user, product)
    )

conn.commit()
cursor.close()
conn.close()