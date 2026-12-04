<?php
$conn = new mysqli("localhost", "root", "", "sales_db");

$total = $conn->query("SELECT SUM(revenue) AS t FROM sales")->fetch_assoc()["t"];
$orders = $conn->query("SELECT COUNT(*) AS c FROM sales")->fetch_assoc()["c"];
$top = $conn->query("SELECT product, SUM(revenue) AS r FROM sales GROUP BY product ORDER BY r DESC LIMIT 1")->fetch_assoc();
$avg = $conn->query("SELECT AVG(revenue) AS a FROM sales")->fetch_assoc()["a"];
?>
<!DOCTYPE html>
<html>
<head>
    <title>Sales Dashboard</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>
    <h1>Sales Analytics Dashboard</h1>

    <div class="cards">
        <div class="card"><h3>Total Revenue</h3><p>₹<?= number_format($total) ?></p></div>
        <div class="card"><h3>Total Orders</h3><p><?= $orders ?></p></div>
        <div class="card"><h3>Top Product</h3><p><?= $top["product"] ?></p></div>
        <div class="card"><h3>Avg Order Value</h3><p>₹<?= number_format($avg) ?></p></div>
    </div>

    <div class="charts">
        <img src="monthly_revenue.png">
        <img src="product_revenue.png">
        <img src="region_revenue.png">
        <img src="top_customers.png">
    </div>
</body>
</html>