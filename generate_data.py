import pandas as pd 
import random
from datetime import datetime,timedelta
customer_name=["Pooja","Apoorva","Sanjana","Sinchana","Rashmitha",
            "Namitha","Tejaswini","Vaishnavi","Nikitha","Deepa"]
products={
    "Laptop":55000,"Phone":20000,"Headphones":2500,
    "Keyboard":1200,"Monitor":12000,"Mouse":600
}
regions=["North","South","East","West"]
rows=[]
start=datetime(2025,1,1)
for i in range(1000):
    product=random.choice(list(products))
    qty=random.randint(1,5)
    rows.append({
        "order_date":(start+timedelta(days=random.randint(0, 364))).date(),
        "customer_name":random.choice(customer_name),
        "product":product,
        "region":random.choice(regions),
        "quantity":qty,
        "revenue":products[product]*qty
    })
    df = pd.DataFrame(rows)
df.to_csv("sales.csv", index=False)
print(df.head())