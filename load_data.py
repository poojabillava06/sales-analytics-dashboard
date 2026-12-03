import pandas as pd
import mysql.connector
df=pd.read_csv("sales.csv")
print(len(df))
conn=mysql.connector.connect(host="localhost",user="root",password="",database="sales_db")
cur=conn.cursor()
for _, r in df.iterrows():
    cur.execute(
        "INSERT INTO sales (order_date, customer_name, product, region, quantity, revenue) VALUES (%s, %s, %s, %s, %s, %s)",
        (r["order_date"], r["customer_name"], r["product"], r["region"], int(r["quantity"]), int(r["revenue"]))
    )
conn.commit()
conn.close()
print("Done")