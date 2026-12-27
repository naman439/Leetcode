# Write your MySQL query statement below
select
    s.product_id,
    s.year as first_year,
    quantity,
    price
from Sales as s
join (
    SELECT
        product_id,
        MIN(year) AS first_year
    FROM Sales
    GROUP BY product_id
) sa
on s.product_id = sa.product_id
and s.year = sa.first_year