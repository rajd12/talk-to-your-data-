from fastapi import FastAPI
from pydantic import BaseModel

from router import handle
api = FastAPI(title="UrbanNest AI Analyst")


class Question(BaseModel):
    question: str


@api.post("/ask")
def ask_endpoint(q: Question):
    answer, sql = handle(q.question)
    return {"answer": answer, "sql": sql}