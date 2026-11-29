# UrbanNest AI Analyst: Talk to Your Data

An AI agent that answers business questions about real estate data in plain English
by converting them to SQL, running the query, and explaining the result.

## Demo
<img width="947" height="862" alt="Screenshot 2026-11-29 145057" src="https://github.com/user-attachments/assets/bbf1ff7a-c2d2-41ce-8d6b-9d5653b16f94" />
<img width="932" height="842" alt="Screenshot 2026-11-29 145831" src="https://github.com/user-attachments/assets/c09435c3-d7d0-4152-bca2-5f2989d5b47a" />
<img width="947" height="836" alt="Screenshot 2026-11-29 145913" src="https://github.com/user-attachments/assets/6a424fa2-fef9-43a2-864d-188919fb654c" />




## How it works
Question → FastAPI (/ask) → Router → LangGraph agent → LLM writes SQL
→ SQLite (urbannest.db) → answer + SQL returned → Streamlit UI

## Tech stack
Python, FastAPI, LangGraph, Streamlit, SQLite, RAG (KPI definitions), LLM API

## Setup
1. git clone https://github.com/rajd12/urbannest-ai-analyst.git
2. python -m pip install -r requirements.txt
3. Copy .env.example to .env and add your API key
4. Backend: python -m uvicorn main:api --reload
5. UI: python -m streamlit run ui.py

## Example questions
- (Count of properties in Different cities?
- Average age of customer buying our properties?
- Lead Conversion Rate ?
- Basic questions related to our data)

