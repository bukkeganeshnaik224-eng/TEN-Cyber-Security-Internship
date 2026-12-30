import sqlite3
from pathlib import Path

database = Path(__file__).with_name("users.db")
with sqlite3.connect(database) as conn:
    conn.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE
        )
    """)
    conn.executemany(
        "INSERT OR IGNORE INTO users (id, username) VALUES (?, ?)",
        [(1, "ganesh"), (2, "student"), (3, "admin")]
    )
print(f"Database initialized: {database}")
