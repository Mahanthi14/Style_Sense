import sqlite3

DB_NAME = "style_sence.db"

def create_connection():
    conn = sqlite3.connect(DB_NAME)
    return conn

def create_users_table():
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
    )
    """)

    conn.commit()
    conn.close()