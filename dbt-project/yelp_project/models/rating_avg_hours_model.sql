SELECT id, name, price, rating, avg_open_minutes
FROM {{ source('source', 'business') }}
ORDER BY price DESC, avg_open_minutes DESC