"""
setup_database.py
─────────────────
Loads coded_excerpts.csv into a SQLite database so you can query it with SQL.

SQLite is built into Python — no installation required.

Run this first:
    python3 setup_database.py

It creates:  unt_nutrition.db   (in this same folder)
Then you can open that file with:
    sqlite3 unt_nutrition.db    ← interactive SQL shell
    OR just run queries.py
"""

import sqlite3
import csv
import os

# ── Paths ────────────────────────────────────────────────────────────────────
CSV_PATH = "../../data/coded_excerpts.csv"
DB_PATH  = "unt_nutrition.db"

# ── Connect (creates the file if it doesn't exist) ────────────────────────────
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# ── Drop table if re-running so we start fresh ────────────────────────────────
cursor.execute("DROP TABLE IF EXISTS excerpts")

# ── Create table — column names match the CSV headers exactly ─────────────────
cursor.execute("""
    CREATE TABLE excerpts (
        id             INTEGER PRIMARY KEY AUTOINCREMENT,
        participant_id TEXT,
        pseudonym      TEXT,
        year           TEXT,
        gender         TEXT,
        housing        TEXT,
        dietary_need   TEXT,
        section        TEXT,
        question_num   INTEGER,
        excerpt        TEXT,
        primary_code   TEXT,
        secondary_code TEXT,
        theme          TEXT
    )
""")

# ── Load CSV rows into the table ──────────────────────────────────────────────
with open(CSV_PATH, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = [
        (
            row["participant_id"],
            row["pseudonym"],
            row["year"],
            row["gender"],
            row["housing"],
            row["dietary_need"],
            row["section"],
            int(row["question_num"]),
            row["excerpt"],
            row["primary_code"],
            row["secondary_code"],
            row["theme"],
        )
        for row in reader
    ]

cursor.executemany("""
    INSERT INTO excerpts
        (participant_id, pseudonym, year, gender, housing, dietary_need,
         section, question_num, excerpt, primary_code, secondary_code, theme)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", rows)

conn.commit()

# ── Confirm ───────────────────────────────────────────────────────────────────
count = cursor.execute("SELECT COUNT(*) FROM excerpts").fetchone()[0]
print(f"✓ Database created: {DB_PATH}")
print(f"✓ Rows loaded: {count}")
print(f"✓ Table: excerpts")
print()
print("Columns available to query:")
for col in cursor.execute("PRAGMA table_info(excerpts)").fetchall():
    print(f"  {col[1]:20} ({col[2]})")

conn.close()
