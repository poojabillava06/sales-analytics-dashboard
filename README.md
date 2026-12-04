# Sales Analytics Dashboard

A dashboard that analyzes 1000 sales records and shows revenue trends by month, product, region and customer.

## Tech Stack
Python (pandas, matplotlib), MySQL, PHP, HTML, CSS

## How It Works
1. generate_data.py creates sales.csv with 1000 orders
2. load_data.py loads the CSV into a MySQL table
3. analyze.py reads the data with SQL and saves 4 charts
4. index.php shows summary cards and the charts in the browser

## Features
- Total revenue, total orders, top product, average order value
- Monthly revenue trend
- Revenue by product, region and top 5 customers

## How to Run
1. Install XAMPP and start Apache and MySQL
2. Create database sales_db and the sales table in phpMyAdmin
3. pip install pandas matplotlib mysql-connector-python
4. Run generate_data.py, load_data.py, analyze.py in order
5. Open http://localhost/sales_dashboard/

## What I Learned
This was my first project connecting Python, MySQL and PHP together. I learned how to load a CSV into MySQL using Python, run SQL queries with GROUP BY, and create charts with pandas and matplotlib. The hardest bug was the Top 5 Customers chart showing the pie chart on top of it. I fixed it by clearing the figure with plt.clf() between charts. I also learned that PHP files must run through Apache on localhost, not from the terminal. 

## Screenshot
![Dashboard](dashboard.png)