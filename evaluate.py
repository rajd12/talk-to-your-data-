import time

from agent import ask
from db import run_query

# (question, YOUR correct SQL). Add more until you have 15 to 20.
TESTS = [
    ("How many properties are there?",
     "SELECT COUNT(*) FROM dim_property"),
    ("How many leads are there in total?",
     "SELECT COUNT(*) FROM fact_leads"),
    ("How many agents are there?",
     "SELECT COUNT(*) FROM dim_agent"),
    ("What is the total sales amount by city?",
     "SELECT city, SUM(sale_amount) FROM fact_sales GROUP BY city"),
    ("How many customers are younger than 45?",
     "SELECT COUNT(*) FROM dim_customer WHERE age < 45"),
         ("Which city has the highest total sales amount?",
     "SELECT city FROM fact_sales GROUP BY city ORDER BY SUM(sale_amount) DESC LIMIT 1"),
    ("What is the average property list price?",
     "SELECT AVG(list_price) FROM dim_property"),
    ("How many properties are sold?",
     "SELECT COUNT(*) FROM dim_property WHERE property_status = 'Sold'"),
    ("How many properties are available?",
     "SELECT COUNT(*) FROM dim_property WHERE property_status = 'Available'"),
    ("How many residential properties are there?",
     "SELECT COUNT(*) FROM dim_property WHERE property_type IN ('Apartment', 'Villa', 'Row House')"),
    ("How many commercial properties are there?",
     "SELECT COUNT(*) FROM dim_property WHERE property_type IN ('Office', 'Shop', 'Commercial Plot')"),
    ("Which BHK type has the most properties?",
     "SELECT bhk FROM dim_property GROUP BY bhk ORDER BY COUNT(*) DESC LIMIT 1"),
    ("What is the total sales amount by property type?",
     "SELECT property_type, SUM(sale_amount) FROM fact_sales GROUP BY property_type"),
    ("Which lead source brings the most leads?",
     "SELECT lead_source FROM fact_leads GROUP BY lead_source ORDER BY COUNT(*) DESC LIMIT 1"),
    ("What is the lead conversion rate as a percentage?",
     "SELECT ROUND(100.0 * SUM(CASE WHEN lead_status = 'Converted' THEN 1 ELSE 0 END) / COUNT(*), 2) FROM fact_leads"),
    ("Which agent closed the most sales? Give the agent name.",
     "SELECT a.agent_name FROM fact_sales s JOIN dim_agent a ON s.agent_id = a.agent_id GROUP BY a.agent_name ORDER BY COUNT(*) DESC LIMIT 1"),
    ("What is the average age of customers who bought a property?",
     "SELECT AVG(c.age) FROM dim_customer c WHERE c.customer_id IN (SELECT customer_id FROM fact_sales)"),
    ("Which marketing channel generated the most revenue?",
     "SELECT channel FROM fact_marketing GROUP BY channel ORDER BY SUM(revenue_generated) DESC LIMIT 1"),
    ("How many leads has each lead status?",
     "SELECT lead_status, COUNT(*) FROM fact_leads GROUP BY lead_status"),
    ("What is the average discount percentage on sales?",
     "SELECT AVG(discount_pct) FROM fact_sales"),
]


def normalize(rows):
    cleaned = []
    for row in rows:
        cleaned.append(tuple(round(v, 2) if isinstance(v, float) else v for v in row))
    return sorted(cleaned, key=str)


passed = 0
for question, correct_sql in TESTS:
    try:
        _, agent_sql = ask(question)
        _, got = run_query(agent_sql)
        _, expected = run_query(correct_sql)
        ok = normalize(got) == normalize(expected)
    except Exception as e:
        ok = False
        print("   error:", str(e)[:100])
    passed += ok
    print("PASS" if ok else "FAIL", "-", question)
    time.sleep(5)  # small pause to be gentle with the free tier

print("\nScore:", passed, "of", len(TESTS))