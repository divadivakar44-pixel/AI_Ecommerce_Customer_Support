
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "support.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():
    conn = get_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS returns (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id TEXT NOT NULL,
            reason TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def create_return(order_id, reason):
    conn = get_connection()

    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO returns (order_id, reason, status)
        VALUES (?, ?, ?)
        """,
        (order_id, reason, "Return Requested")
    )

    conn.commit()
    request_id = cursor.lastrowid
    conn.close()

    return f"Return request #{request_id} created for {order_id}. Status: Return Requested."


def get_return_requests():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM returns")
    records = cursor.fetchall()

    conn.close()
    return records
