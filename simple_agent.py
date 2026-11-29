from llm import ask_llm
from db import get_schema, get_value_hints, is_safe, run_query
HINTS = """
- This is a SQLite database about a real estate company called UrbanNest.
- Tables starting with dim_ describe things (locations, agents, customers,
  properties, campaigns, dates). Tables starting with fact_ record events
  (leads, visits, sales, payments, marketing).
- Revenue means the sum of sale_amount in fact_sales.
- fact_sales already has city and property_type columns.
- Join tables using the shared id columns such as property_id, customer_id,
  agent_id, location_id and campaign_id.
- Return ONLY one SQL SELECT query. No explanation, no markdown.
"""
HINTS = (
    HINTS
    + "\nExact values stored in the database. Use these exact spellings in WHERE clauses:\n"
    + get_value_hints()
    + "\nNever guess a text value. If the question uses a word that is not listed "
    "(for example 'house'), map it to the closest listed values, using IN (...) "
    "when several fit.\n"
)
HINTS = HINTS + """
Business rules:
- There is no column called segment or Residential/Commercial. Residential
  means property_type IN ('Apartment', 'Villa', 'Row House') and Commercial
  means property_type IN ('Office', 'Shop', 'Commercial Plot').
- "House" means property_type IN ('Villa', 'Row House').
- The table to count properties from is dim_property.
"""

def clean_sql(text):
    fence = chr(96) * 3
    return text.replace(fence + "sql", "").replace(fence, "").strip()


def answer(question):
    system = "You write SQLite queries.\nSchema:\n" + get_schema() + "\n" + HINTS
    sql = clean_sql(ask_llm(question, system))
    print("\nSQL:", sql)

    if not is_safe(sql):
        return "Sorry, that query is not allowed."

    cols, rows = run_query(sql)
    prompt = (
        "Question: " + question
        + "\nColumns: " + str(cols)
        + "\nRows: " + str(rows[:50])
        + "\nAnswer in 2-3 simple sentences using only this data."
    )
    return ask_llm(prompt)


if __name__ == "__main__":
    print(answer("How many properties are there?"))