SELECT id, name, price, rating, is_display_phone + is_location + is_restaurant_reservations AS contact_info_score,is_display_phone, is_location, is_restaurant_reservations
FROM {{ source('source', 'business') }}
ORDER BY price DESC, rating DESC