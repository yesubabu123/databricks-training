--1. Total order amount for each customer
Select 
     customer_id,
     sum(order_amount) as Total_order_amount
From Orders
Group by customer_id;


--2. Top 3 customers by total spend
Select 
    customer_id,
    sum(order_amount) as Total_spend
From Orders
Group by customer_id
Order by Total_spend desc
limit 3;


--3. Customers with no orders
Select 
    c.customer_id,
    c.customer_name
From Customers c
Left join Orders o
On c.customer_id = o.customer_id
Where o.customer_id is null;


--4. City-wise total revenue
Select 
    c.city,
    sum(o.order_amount) as Total_revenue
From Customers c
Join Orders o
On c.customer_id = o.customer_id
Group by c.city;


--5. Average order amount per customer
Select 
    customer_id,
    avg(order_amount) as Avg_order_amount  
From Orders
Group by customer_id;



--6. Customers with more than one order
Select 
    customer_id,
    count(order_id) as Order_count
From Orders
Group by customer_id
Having count(order_id) > 1;


--7. Sort customers by total spend descending
Select 
    customer_id,
    sum(order_amount) as Total_spend
From Orders
Group by customer_id
Order by Total_spend desc;

