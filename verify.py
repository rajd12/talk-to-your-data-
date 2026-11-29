from db import run_query

print(run_query("SELECT COUNT(*), COUNT(DISTINCT customer_id) FROM fact_sales"))
print(run_query("SELECT payment_status, COUNT(*) FROM fact_sales GROUP BY payment_status"))