--🟢 Section A: Basic Level (5 Questions)
--1️⃣ Display the first 5 rows of the dataset.
Select * 
From table_name
limit 5;


--2️⃣ Check the total number of rows and columns in the dataset.
Select 
    count(*) as total_rows,
    count(*) as total_columns
From table_name;


--3️⃣ Find the number of missing values in each column.
Select 
    column_name,
    count(*) as missing_values 
From table_name
where column_name is null
group by column_name;


--4️⃣ Replace missing values in the marks column with the average marks.
Update table_name
Set marks = (Select avg(marks)
            From table_name)
where marks is null;


--5️⃣ Display only the name and marks columns.
Select name,
        marks 
From table_name;



--🟡 Section B: Filtering & Sorting (5 Questions)
--6️⃣ Display students who scored more than 160 marks.
Select * 
From table_name
where marls >160;


--7️⃣ Display students from the "CS" department.
Select * 
From table_name
where department = 'CS';


--8️⃣ Show students who have attendance greater than 85 and marks greater than 150.
Select * 
From table_name
where attendance > 85 and marks > 150;


--9️⃣ Sort the dataset by marks in descending order.
Select *
From table_name
order by marks desc;


--🔟 Display the top 3 students based on marks.
Select name,
        sum(marks)
From table_name
order by marks desc
limit 3;


--🟠 Section C: Column Transformations (5 Questions)
--1️⃣1️⃣ Create a new column percentage assuming total marks are 200.
Alter table table_name
Add percentage Decimal(5,2);
Update table_name
Set percentage = (total_marks * 100.0 / 200);


/*--1️⃣2️⃣ Create a new column grade using:
•	A → percentage ≥ 85
•	B → percentage ≥ 70
•	C → percentage ≥ 50
•	Fail → otherwise
--*/
Alter table table_name
Add grade varchar(10)
Update table_name
Set grade = case 
                when percentage >= 85 then 'A'
                when percentage >= 70 then 'B'
                when percentage >= 50 then 'C'
                else 'Fail';



--1️⃣3️⃣ Add 5 bonus marks to every student.
Update table_name 
Set marks = marks + 5


/*--1️⃣4️⃣ Create a new column result where:
•	Pass → percentage ≥ 40
•	Fail → otherwise
*/
Alter table table_name 
Add Result varchar(10)
update table_name
Set Result = case 
                when percentage >= 40 then 'Pass'
                else 'Fail';



--1️⃣5️⃣ Convert all student names to uppercase.
Select name,
        Upper(name)
From table_name;

OR

Update table_name 
Set name = Upper(name);



--🔵 Section D: GroupBy & Aggregation (5 Questions)
--1️⃣6️⃣ Find the average marks of each department.
Select department,
        avg (marks) as average_marks
From table_name
group by department;


--1️⃣7️⃣ Find the maximum marks scored in each city.
Select city,
        max(marks) as maximum_marks
From table_name
group by city;



--1️⃣8️⃣ Count the number of students in each department.
Select department,
        count(*) as student_count
From table_name
group by department;



--1️⃣9️⃣ Find the department with the highest average marks.
Select department,
        avg(marks) as average_marks
From table_name
group by department
order by average_marks desc
limit 1;



--2️⃣0️⃣ Create a pivot table showing average marks by department and city.
Select department,
        Round(avg(case when city = "city1" then marks end),2) as city1,
        Round(avg(case when city = 'city2' then marks end),2) as city2,
        Round(avg(case when city = 'city3' then marks end),2) as city3
From table_name
group by department,
order by department;



--🔴 Section E: Advanced Level (For High Performers)
--2️⃣1️⃣ Rank students based on marks (highest marks = Rank 1).
Select name,
        marks,
        Rank() over (order by marks desc) as rank  //rank skips if same marks
From table_name;

Select name,
        marks,
        Dense_rank() over (order by marks desc) as rank  //dense rank does not skip if same marks
from table_name;

Select name,
        marks,
        Row_number() over (order by marks desc) as rank  //row number does not skip if same marks
From table_name;



--2️⃣2️⃣ Find students whose marks are above the overall average marks.
Select *
From table_name
where marks >(select avg(marks) from table_name);



--2️⃣3️⃣ Standardize the marks column using Min-Max Scaling.
Select name,
        (marks-min(marks) over())/(max(marks) over()-min(marks) over()) as standardized_marks
From table_name;




--2️⃣4️⃣ Categorize attendance into:
--•	Excellent (≥ 90)
--•	Good (≥ 75 and < 90)
--•	Average (≥ 50 and < 75)
Alter table table_name
Add attendance_category varchar(20);

Update table_name
Set attendance_category = case 
                            when attendance >= 90 then 'Excellent'
                            when attendance >= 75 and attendance < 90 then 'Good'
                            when attendance >= 50 and attendance < 75 then 'Average'
                            else 'Poor'
                            end;
