--1: Read CSV
Select *
from customers;

--2: Inspect Schema
Describe customers;

--3: Identify Missing Values
Select *
from customers
where  age is null 
    or city is null
    or email is null;


--4: Remove Null Values
Select * 
from customers
where age is not null
    or city is not null
    or email is not null;


--5: Fill Missing Values
Select 
    customer_id,
    coalesce(age,0) as age,
    coalesce(city,'unknown') as city,
    coalesce(email,'unknown') as email
from customers;


--6: Filter Invalid Records
Select *
from customers
where age >= 0
    and city is not null
    and email is not null;


--Business Pipeline Exercises 
--1. Read sales data -> clean nulls -> calculate daily sales
Select 
    sale_date,
    sum(sale_amount) as daily_sales
from sales
where sale_date is not null
    and sale_amount is not null
group by sale_date
order by sale_date;


--2. Read customer data -> clean invalid rows -> city-wise revenue
Select 
    c.city,
    sum(s.sale_amount) as city_revenue
from customers c
join sales s on c.customer_id = s.customer_id
where c.city is not null
    and s.sale_amount is not null
group by c.city
order by city_revenue desc;


-- 3. Find repeat customers (>2 orders)
Select 
    c.customer_id,
    count(s.sale_id) as order_count
from customers c
join sales s on c.customer_id = s.customer_id
group by c.customer_id
having count(s.sale_id) > 2;


--4. Find highest spending customer in each city
Select 
    c.city,
    c.customer_id,
    sum(s.sale_amount) as total_spent
from customers c
join sales s on c.customer_id = s.customer_id
where c.city is not null
    and s.sale_amount is not null
group by c.city, c.customer_id
order by c.city, total_spent desc;

--5. Build final reporting table with customer, city, total spend, order count
Select 
    c.customer_id,
    c.city,
    sum(s.sale_amount) as total_spent,
    count(s.sale_id) as order_count
from customers c
join sales s on c.customer_id = s.customer_id
where c.city is not null
    and s.sale_amount is not null
group by c.customer_id, c.city
order by total_spent desc;




