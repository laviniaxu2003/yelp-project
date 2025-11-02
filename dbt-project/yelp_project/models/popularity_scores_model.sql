

SELECT id, (rating / 5.0 * 0.5 + 0.5 * review_count / (SELECT MAX(review_count) FROM {{ source('source', 'business') }})) AS popularity_score, price, avg_open_minutes, is_display_phone + is_location + is_restaurant_reservations AS contact_info_score, is_wheelchair_accessible+is_gender_neutral_restrooms+is_open_to_all AS accessibility_score
FROM {{ source('source', 'business') }}
ORDER BY price DESC, rating DESC