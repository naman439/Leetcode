# Write your MySQL query statement below
select
    query_name,
    round(sum(rating / position)/ count(*), 2) as quality,
    round(
        SUM(CASE WHEN rating < 3 THEN 1 ELSE 0 END) * 100 / count(*)
        ,2
    ) as poor_query_percentage
from Queries as q
group by query_name
