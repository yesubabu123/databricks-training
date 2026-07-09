--Load Data
from pyspark.sql.functions import *

customers = spark.read.option("header", "true").csv("/samples/customers.csv")
orders = spark.read.option("header", "true").csv("/samples/orders.csv")

customers = customers.dropna(subset=["customer_id"])
orders = orders.dropna(subset=["customer_id"])

customers.show()
orders.show()

--1.Total order amount for each customer
orders.groupBy("customer_id") \
      .agg(sum(col("order_amount").cast("double")).alias("total_spend")) \
      .show()
      
--2. Top 3 customers by total spend
orders.groupBy("customer_id")\
        .agg(sum(col("order_amount").cast("double")).alias("total_spend"))\
        .orderBy(col("total_spend").desc())\
        .limit(3)\
        .show()

--3. Customers with no orders
customers.join(orders,
                "customer_id",
                "Left_anti"
                ).show() 


--4. City-wise total revenue
customers.join(orders, "customer_id").groupBy("city") \
      .agg(sum(col("order_amount").cast("double")).alias("total_revenue")) \
      .show()
      
--5. Average order amount per customer
orders.groupBy("customer_id") \
        .agg(avg(col("order_amount").cast("double")).alias("avg_order_amount"))\
        .show()
        
--6. Customers with more than one order
orders.groupBy("customer_id")\
    .agg(count("*").alias("order_count"))\
    .filter(col(order_count) > 1)\
    .show()
    
7. Sort customers by total spend descending
customers.join(orders,"customer_id")\
    .groupBy("customer_id")\
    .agg(sum(col("order_amount").cast("double")).alias("total_spend"))\
    .orderBy(col("total_spend").desc())\
    .show()
    
