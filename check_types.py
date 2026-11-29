from db import run_query

print(run_query("SELECT property_type, COUNT(*) FROM dim_property GROUP BY property_type ORDER BY 2 DESC"))