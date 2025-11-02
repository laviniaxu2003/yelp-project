{% test is_in_range(model, column_name, min, max) %}

SELECT * 
FROM {{ model }}
WHERE  {{ column_name }} > {{ max }} OR {{ column_name }} < {{ min }}

{% endtest %}