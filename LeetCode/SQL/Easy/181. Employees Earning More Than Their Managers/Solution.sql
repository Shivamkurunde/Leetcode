# Write your MySQL query statement below
select e.name as Employee 
from Employee e
where e.salary > (
    select d.salary 
    from Employee d
    where e.managerId = d.id
)
