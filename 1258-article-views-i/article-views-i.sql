# Write your MySQL query statement below
select
    author_id as id
    from Views
    where author_id = viewer_id
    Group By id
    Order By id ASC