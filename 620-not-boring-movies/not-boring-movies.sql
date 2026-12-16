# Write your MySQL query statement below
select
    *
    from Cinema as c
    where id % 2 != 0 AND description != 'boring' 
    order by rating DESC