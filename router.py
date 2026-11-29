from agent import ask as ask_data
from llm import ask_llm
from rag import build_index, search_docs

build_index()


def classify(question):
    reply = ask_llm(
        "Question: " + question
        + "\nReply with exactly one word: 'data' if it needs numbers from the "
        "database, or 'definition' if it asks what a metric or term means."
    )
    return "definition" if "definition" in reply.lower() else "data"


def handle(question):
    if classify(question) == "definition":
        context = " ".join(search_docs(question))
        answer = ask_llm(
            "Using only this context: " + context
            + "\nAnswer this question: " + question
        )
        return answer, None
    return ask_data(question)