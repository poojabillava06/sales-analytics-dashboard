import pandas as pd
import matplotlib.pyplot as plt
import mysql.connector
conn = mysql.connector.connect(host="localhost", user="root", password="", database="sales_db")
df = pd.read_sql("SELECT * FROM sales", conn)
df["order_date"] = pd.to_datetime(df["order_date"])
print(df.head())
monthly = df.groupby(df["order_date"].dt.to_period("M"))["revenue"].sum()
monthly.plot(kind="line", marker="o", title="Monthly Revenue")
plt.savefig("monthly_revenue.png")
plt.clf()
df.groupby("product")["revenue"].sum().sort_values().plot(kind="barh", title="Revenue by Product")
plt.tight_layout()
plt.savefig("product_revenue.png")
plt.clf()
df.groupby("region")["revenue"].sum().plot(kind="pie", autopct="%1.1f%%", title="Revenue by Region")
plt.savefig("region_revenue.png")
plt.clf()

df.groupby("customer_name")["revenue"].sum().sort_values(ascending=False).head(5).plot(kind="bar", title="Top 5 Customers")
plt.tight_layout()
plt.savefig("top_customers.png")