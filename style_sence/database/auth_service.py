import sqlite3
import bcrypt
from database.db import create_connection

# ---------------- Register User ---------------- #
def register_user(username, password):
    conn = create_connection()
    cursor = conn.cursor()

    # Hash password before storing
    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


# ---------------- Login User ---------------- #
def login_user(username, password):
    conn = create_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE username=?",
        (username,)
    )

    result = cursor.fetchone()
    conn.close()

    if result:
        stored_password = result[0]

        # Compare hashed password
        if bcrypt.checkpw(password.encode("utf-8"), stored_password):
            return True

    return False