import sqlite3

conn = sqlite3.connect("urbannest.db")
tables = conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()
for (t,) in tables:
    cols = [c[1] for c in conn.execute("PRAGMA table_info(" + t + ")").fetchall()]
    print(t, cols)
    print()