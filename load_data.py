import glob
import os
import sqlite3

import pandas as pd


def clean_name(text):
    return str(text).strip().lower().replace(" ", "_")


conn = sqlite3.connect("urbannest.db")

for path in glob.glob("data/*.csv") + glob.glob("data/*.xlsx"):
    if path.endswith(".csv"):
        sheets = {os.path.splitext(os.path.basename(path))[0]: pd.read_csv(path)}
    else:
        sheets = pd.read_excel(path, sheet_name=None)  # None = all sheets

    for sheet_name, df in sheets.items():
        name = clean_name(sheet_name)

        # clean column names: "Total Revenue" -> "total_revenue"
        df.columns = [clean_name(c) for c in df.columns]

        # trim stray spaces in text columns (fixes the duplicate "Mumbai")
        for col in df.select_dtypes(include="object").columns:
            df[col] = df[col].str.strip()

        df.to_sql(name, conn, if_exists="replace", index=False)
        print("Loaded", name, len(df), "rows")

conn.close()