{% test is_numeric(model, column_name) %}
    SELECT
        {{ column_name }} as invalid_value,
        COUNT(*) as n_invalid
    FROM {{ model }}
    WHERE NOT REGEXP_CONTAINS(CAST({{ column_name }} AS STRING), '^-?[0-9]+(\\.[0-9]+)?$')
    GROUP BY invalid_value

{% endtest %}