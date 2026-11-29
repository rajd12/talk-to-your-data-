from llm import client

for m in client.models.list():
    name = m.name.replace("models/", "")
    if "gemini" in name:
        print(name)