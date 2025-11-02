SELECT id, name, price, rating, review_count
FROM {{ source('source', 'business') }}
ORDER BY price DESC, rating DESC