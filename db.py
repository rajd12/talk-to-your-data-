import os
import re
import sqlite3

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "urbannest.db")

BANNED = {"insert", "update", "delete", "drop", "alter", "create",
          "attach", "pragma", "replace", "vacuum"}


def get_schema():
    """Return every table with its columns, as text for the AI."""
    conn = sqlite3.connect(DB_PATH)
    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()
    lines = []
    for (t,) in tables:
        cols = [c[1] for c in conn.execute("PRAGMA table_info(" + t + ")").fetchall()]
        lines.append(t + "(" + ", ".join(cols) + ")")
    conn.close()
    return "\n".join(lines)


def is_safe(sql):
    """Allow only one single SELECT query."""
    s = sql.strip().rstrip(";").lower()
    if not s.startswith("select"):
        return False
    if ";" in s:
        return False
    words = set(re.findall(r"[a-z_]+", s))
    return not (words & BANNED)


def run_query(sql):
    """Run a query on a read-only connection. Returns (columns, rows)."""
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA query_only = ON")
    try:
        cur = conn.execute(sql)
        cols = [c[0] for c in cur.description]
        return cols, cur.fetchall()
    finally:
        conn.close()
def get_value_hints(max_values=15):
    """List the exact values of text columns that have only a few distinct values."""
    conn = sqlite3.connect(DB_PATH)
    tables = conn.execute(
        "SELECT name FROM sqlite_master WHERE type='table'"
    ).fetchall()
    lines = []
    for (t,) in tables:
        for col in conn.execute("PRAGMA table_info(" + t + ")").fetchall():
            name, ctype = col[1], col[2].upper()
            if "TEXT" not in ctype:
                continue
            rows = conn.execute(
                "SELECT DISTINCT " + name + " FROM " + t
                + " WHERE " + name + " IS NOT NULL LIMIT " + str(max_values + 1)
            ).fetchall()
            if 0 < len(rows) <= max_values:
                values = ", ".join(str(r[0]) for r in rows)
                lines.append(t + "." + name + ": " + values)
    conn.close()
    return "\n".join(lines)