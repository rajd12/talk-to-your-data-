import os

import chromadb

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "..", "chroma_store")

client = chromadb.PersistentClient(path=STORE)
collection = client.get_or_create_collection("kpi_docs")


def build_index():
    path = os.path.join(HERE, "kpi_definitions.txt")
    with open(path, encoding="utf-8") as f:
        chunks = [line.strip() for line in f.read().splitlines() if line.strip()]
    collection.upsert(
        documents=chunks,
        ids=["chunk" + str(i) for i in range(len(chunks))],
    )


def search_docs(question, n=2):
    result = collection.query(query_texts=[question], n_results=n)
    return result["documents"][0]


if __name__ == "__main__":
    build_index()
    print(search_docs("how is conversion rate calculated?"))