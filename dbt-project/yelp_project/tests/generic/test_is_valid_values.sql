{% test is_valid_values(model, column_name, range) %}
    SELECT
        {{ column_name }} as invalid_value,
        COUNT(*) as n_invalid
    FROM {{ model }}
    WHERE NOT {{ column_name }} IN {{ range }}
    GROUP BY invalid_value

{% endtest %}