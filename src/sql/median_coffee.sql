SELECT 
    s.fio,
    PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY c.price) AS median_coffee
FROM student s
LEFT JOIN coffee_spent c ON s.id = c.student_id
GROUP BY s.id, s.fio
ORDER BY median_coffee DESC NULLS LAST;