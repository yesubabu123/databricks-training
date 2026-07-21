from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql.window import Window

# Initialize Spark Session
spark = SparkSession.builder \
    .appName("PySpark Practice Sheet Solutions") \
    .getOrCreate()

# ==========================================
# Part A – DataFrame Creation (Questions 1-5)
# ==========================================

employee_data = [
    (101, "Alice", 25, "HR", 45000, "Chennai", "2022-01-15", 201),
    (102, "Bob", 30, "IT", 70000, "Bangalore", "2021-06-20", 202),
    (103, "Charlie", None, "IT", None, "Chennai", "2023-03-12", 202),
    (104, "David", 28, "Finance", 65000, "Mumbai", "2020-09-18", 203),
    (105, "Eva", 35, "HR", 80000, None, "2019-05-25", 201),
    (106, "Frank", 29, "Marketing", 55000, "Hyderabad", None, 204),
    (107, "Grace", 31, "Finance", None, "Pune", "2022-12-01", 203),
    (108, "Henry", 26, "IT", 60000, "Bangalore", "2024-01-10", None)
]

employee_columns = ["emp_id", "name", "age", "department", "salary", "city", "joining_date", "manager_id"]
employee_df = spark.createDataFrame(employee_data, employee_columns)

department_data = [("HR", "Chennai"), ("IT", "Bangalore"), ("Finance", "Mumbai"), ("Marketing", "Hyderabad"), ("Sales", "Delhi")]
department_columns = ["dept_name", "location"]
department_df = spark.createDataFrame(department_data, department_columns)

manager_data = [(201, "Robert"), (202, "Jennifer"), (203, "Michael"), (204, "Sophia")]
manager_columns = ["manager_id", "manager_name"]
manager_df = spark.createDataFrame(manager_data, manager_columns)

# Display schema & top 5 rows
print("=== Schemas ===")
employee_df.printSchema()
department_df.printSchema()
manager_df.printSchema()

print("=== Employee Top 5 Rows ===")
employee_df.show(5)

# ==========================================
# Part B – Select Operations (Questions 6-10)
# ==========================================
# 6. Select emp_id, name, salary
employee_df.select("emp_id", "name", "salary")

# 7. Employees from IT department
employee_df.filter(F.col("department") == "IT")

# 8. Alias name as Employee_Name
employee_df.select(F.col("name").alias("Employee_Name"))

# 9. Salary increased by 10%
employee_df.select("name", (F.col("salary") * 1.10).alias("increased_salary"))

# 10. City is Chennai or Bangalore
employee_df.filter(F.col("city").isin("Chennai", "Bangalore"))

# ==========================================
# Part C – withColumn() (Questions 11-15)
# ==========================================
# 11. Bonus equal to 20% of salary
df_bonus = employee_df.withColumn("bonus", F.col("salary") * 0.20)

# 12. Annual salary
df_annual = employee_df.withColumn("annual_salary", F.col("salary") * 12)

# 13. Experience bonus conditional logic
df_exp = employee_df.withColumn(
    "experience_bonus",
    F.when(F.col("salary") > 70000, 10000)
     .when((F.col("salary") >= 50000) & (F.col("salary") <= 70000), 5000)
     .otherwise(2000)
)

# 14. Names to uppercase
df_upper = employee_df.withColumn("name", F.upper(F.col("name")))

# 15. Add country column
df_country = employee_df.withColumn("country", F.lit("India"))

# ==========================================
# Part D – withColumnRenamed() (Questions 16-18)
# ==========================================
# 16. Rename department to dept
employee_df.withColumnRenamed("department", "dept")

# 17. Rename salary to monthly_salary
employee_df.withColumnRenamed("salary", "monthly_salary")

# 18. Rename multiple columns
employee_df.withColumnRenamed("department", "dept").withColumnRenamed("salary", "monthly_salary")

# ==========================================
# Part E – Filter (Questions 19-25)
# ==========================================
# 19. Salary > 60000
employee_df.filter(F.col("salary") > 60000)

# 20. Age > 30
employee_df.filter(F.col("age") > 30)

# 21. HR employees in Chennai
employee_df.filter((F.col("department") == "HR") & (F.col("city") == "Chennai"))

# 22. NULL salary
employee_df.filter(F.col("salary").isNull())

# 23. Salary between 50000 and 70000
employee_df.filter(F.col("salary").between(50000, 70000))

# 24. Name starts with "A"
employee_df.filter(F.col("name").startswith("A"))

# 25. City is not NULL
employee_df.filter(F.col("city").isNotNull())

# ==========================================
# Part F – Sort (Questions 26-30)
# ==========================================
# 26. Salary ascending
employee_df.orderBy(F.col("salary").asc())

# 27. Salary descending
employee_df.orderBy(F.col("salary").desc())

# 28. Department and Salary
employee_df.orderBy("department", "salary")

# 29. Age descending
employee_df.orderBy(F.col("age").desc())

# 30. Top 3 highest-paid
employee_df.orderBy(F.col("salary").desc()).limit(3)

# ==========================================
# Part G – FillNA and DropNA (Questions 31-37)
# ==========================================
# 31. Fill NULL salary with 30000
employee_df.fillna({"salary": 30000})

# 32. Fill NULL city with "Unknown"
employee_df.fillna({"city": "Unknown"})

# 33. Replace NULL age with average age
avg_age = employee_df.select(F.avg("age")).collect()[0][0]
employee_df.fillna({"age": avg_age})

# 34. Fill multiple NULL columns
employee_df.fillna({"salary": 30000, "city": "Unknown"})

# 35. Drop rows with ANY NULL values
employee_df.dropna(how="any")

# 36. Drop rows where salary is NULL
employee_df.dropna(subset=["salary"])

# 37. Drop rows if ALL values are NULL
employee_df.dropna(how="all")

# ==========================================
# Part H – Date Functions (Questions 38-48)
# ==========================================
# 38. Convert joining_date to DateType
df_date = employee_df.withColumn("joining_date", F.to_date("joining_date", "yyyy-MM-dd"))

# 39-41. Extract Year, Month, Day
df_date_parts = df_date \
    .withColumn("year", F.year("joining_date")) \
    .withColumn("month", F.month("joining_date")) \
    .withColumn("day", F.dayofmonth("joining_date"))

# 42. Joined after 2022
df_date.filter(F.year("joining_date") > 2022)

# 43. Calculate years worked
df_date.withColumn("years_worked", F.round(F.datediff(F.current_date(), F.col("joining_date")) / 365, 2))

# 44. Joined this year
df_date.filter(F.year("joining_date") == F.year(F.current_date()))

# 45. Display current date
spark.range(1).select(F.current_date().alias("current_date"))

# 46. Display current timestamp
spark.range(1).select(F.current_timestamp().alias("current_timestamp"))

# 47. Add 30 days
df_date.withColumn("plus_30_days", F.date_add("joining_date", 30))

# 48. Date difference
df_date.withColumn("days_since_joining", F.datediff(F.current_date(), F.col("joining_date")))

# ==========================================
# Part I – Joins (Questions 49-56)
# ==========================================
# 49. Inner join
employee_df.join(department_df, employee_df.department == department_df.dept_name, "inner")

# 50. Left join
employee_df.join(department_df, employee_df.department == department_df.dept_name, "left")

# 51. Right join
employee_df.join(department_df, employee_df.department == department_df.dept_name, "right")

# 52. Full outer join
employee_df.join(department_df, employee_df.department == department_df.dept_name, "full_outer")

# 53 & 54. Join Manager with employee & manager names
emp_mgr_df = employee_df.join(manager_df, "manager_id", "left") \
    .select("emp_id", "name", "manager_name")

# 55. City matches location
emp_dept = employee_df.join(department_df, employee_df.department == department_df.dept_name)
emp_dept.filter(F.col("city") == F.col("location"))

# 56. Departments with no employees
department_df.join(employee_df, department_df.dept_name == employee_df.department, "left_anti")

# ==========================================
# Part J – Union (Questions 57-60)
# ==========================================
new_employee_data = [
    (109, "Irene", 27, "HR", 52000, "Chennai", "2024-03-11", 201),
    (110, "Jack", 34, "Sales", 72000, "Delhi", "2021-11-20", 205)
]
new_employee_df = spark.createDataFrame(new_employee_data, employee_columns)

# 57. Union DataFrames
union_df = employee_df.union(new_employee_df)

# 58. Total employees after union
union_df.count()

# 59. Distinct employees
union_df.distinct()

# 60. Union by column names
employee_df.unionByName(new_employee_df)

# ==========================================
# Part K & L – Aggregations & String Functions (Questions 61-75)
# ==========================================
# 61. Distinct departments
employee_df.select("department").distinct()

# 62-66. Department aggregations
employee_df.groupBy("department").agg(
    F.count("*").alias("emp_count"),
    F.avg("salary").alias("avg_salary"),
    F.max("salary").alias("max_salary"),
    F.min("salary").alias("min_salary"),
    F.sum("salary").alias("total_salary")
)

# 71-75. String ops
employee_df.select(
    F.lower("name").alias("lower_name"),
    F.length("name").alias("name_len"),
    F.substring("name", 1, 3).alias("first_3"),
    F.concat_ws("-", "name", "city").alias("name_city"),
    F.replace("name", F.lit("a"), F.lit("@")).alias("modified_name")
)

# ==========================================
# Part N & Challenges (Questions 81-100)
# ==========================================

# 86. Salary Grade
df_graded = employee_df.withColumn(
    "salary_grade",
    F.when(F.col("salary") >= 80000, "A")
     .when(F.col("salary") >= 60000, "B")
     .when(F.col("salary") >= 40000, "C")
     .otherwise("D")
)

# 91 & 92. Window function: Rank salary within department
dept_window = Window.partitionBy("department").orderBy(F.col("salary").desc())
df_ranked = employee_df.withColumn("rank", F.rank().over(dept_window))
top_2_per_dept = df_ranked.filter(F.col("rank") <= 2)

# 100. Comprehensive Final Report
final_report = employee_df \
    .join(department_df, employee_df.department == department_df.dept_name, "left") \
    .join(manager_df, "manager_id", "left") \
    .withColumn("joining_date", F.to_date("joining_date")) \
    .withColumn("bonus", F.col("salary") * 0.20) \
    .withColumn("annual_salary", F.col("salary") * 12) \
    .withColumn("years_worked", F.round(F.datediff(F.current_date(), F.col("joining_date")) / 365, 1)) \
    .withColumn("salary_grade", 
        F.when(F.col("salary") >= 80000, "A")
         .when(F.col("salary") >= 60000, "B")
         .when(F.col("salary") >= 40000, "C")
         .otherwise("D")
    ) \
    .select(
        F.col("name").alias("Employee_Name"),
        F.col("department").alias("Department"),
        F.col("manager_name").alias("Manager_Name"),
        F.col("location").alias("Department_Location"),
        F.col("salary").alias("Salary"),
        F.col("bonus").alias("Bonus"),
        F.col("annual_salary").alias("Annual_Salary"),
        F.col("years_worked").alias("Years_Worked"),
        F.col("salary_grade").alias("Salary_Grade")
    )

print("=== Final Consolidated Report ===")
final_report.show(10, truncate=False)