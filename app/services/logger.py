import sqlite3
import json
from datetime import datetime

def log_decision(data: dict):
    conn = sqlite3.connect("decisions.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS decisions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            data TEXT
        )
    """)

    cursor.execute(
        "INSERT INTO decisions (timestamp, data) VALUES (?, ?)",
        (datetime.utcnow().isoformat(), json.dumps(data))
    )

    conn.commit()
    conn.close()