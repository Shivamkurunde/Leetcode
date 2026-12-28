select e.name  as Employee
from Employee e
where e.salary > (
    select d.salary 
    from Employee as d
    where e.managerId = d.id
)