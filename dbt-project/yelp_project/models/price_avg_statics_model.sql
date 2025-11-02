SELECT 
    price, AVG(rating) as average_rating, AVG(review_count) as average_review_count,
    AVG(avg_open_minutes) as average_open_minutes
FROM {{ source('source', 'business') }}
GROUP BY price
ORDER BY price DESC