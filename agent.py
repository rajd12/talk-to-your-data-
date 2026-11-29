from typing import Optional, TypedDict

from langgraph.graph import END, StateGraph

from db import get_schema, is_safe, run_query
from llm import ask_llm
from simple_agent import HINTS, clean_sql

MAX_TRIES = 3


class State(TypedDict):
    question: str
    sql: str
    cols: list
    rows: list
    error: Optional[str]
    attempts: int
    answer: str


def generate_sql(state: State):
    system = "You write SQLite queries.\nSchema:\n" + get_schema() + "\n" + HINTS
    prompt = state["question"]
    if state["error"]:
        prompt += (
            "\nYour previous query was: " + state["sql"]
            + "\nIt failed with this error: " + state["error"]
            + "\nWrite a corrected query."
        )
    sql = clean_sql(ask_llm(prompt, system))
    print("Try", state["attempts"] + 1, "SQL:", sql)
    return {"sql": sql, "attempts": state["attempts"] + 1}


def execute(state: State):
    if not is_safe(state["sql"]):
        return {"error": "Blocked: only a single SELECT query is allowed."}
    try:
        cols, rows = run_query(state["sql"])
        return {"cols": cols, "rows": rows, "error": None}
    except Exception as e:
        return {"error": str(e)}


def explain(state: State):
    prompt = (
        "Question: " + state["question"]
        + "\nColumns: " + str(state["cols"])
        + "\nRows: " + str(state["rows"][:50])
        + "\nAnswer in 2-3 simple sentences using only this data."
    )
    return {"answer": ask_llm(prompt)}


def give_up(state: State):
    return {"answer": "I could not produce a working query for that question."}


def route(state: State):
    if state["error"] is None:
        return "explain"
    if state["attempts"] >= MAX_TRIES:
        return "give_up"
    return "generate_sql"


graph = StateGraph(State)
graph.add_node("generate_sql", generate_sql)
graph.add_node("execute", execute)
graph.add_node("explain", explain)
graph.add_node("give_up", give_up)
graph.set_entry_point("generate_sql")
graph.add_edge("generate_sql", "execute")
graph.add_conditional_edges(
    "execute",
    route,
    {"explain": "explain", "generate_sql": "generate_sql", "give_up": "give_up"},
)
graph.add_edge("explain", END)
graph.add_edge("give_up", END)
app = graph.compile()


def ask(question):
    result = app.invoke({
        "question": question, "sql": "", "cols": [], "rows": [],
        "error": None, "attempts": 0, "answer": "",
    })
    return result["answer"], result["sql"]


if __name__ == "__main__":
    print("UrbanNest AI Analyst. Type exit to quit.")
    while True:
        q = input("\nYour question: ").strip()
        if q.lower() in ("exit", "quit", ""):
            break
        answer, sql = ask(q)
        print("\nAnswer:", answer)