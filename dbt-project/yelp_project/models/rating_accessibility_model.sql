SELECT id, name, price, rating, is_wheelchair_accessible+is_gender_neutral_restrooms+is_open_to_all AS accessibility_score,is_wheelchair_accessible, is_gender_neutral_restrooms, is_open_to_all
FROM {{ source('source', 'business') }}
ORDER BY price DESC, rating DESC
