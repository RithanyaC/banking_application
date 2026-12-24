import sqlite3
from pathlib import Path
from contextlib import contextmanager
from config import MAX_BALANCE

DB_PATH = Path(__file__).parent / "bank.db"


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS customers (
                account_number TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                username TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL,
                balance INTEGER NOT NULL CHECK(balance >= 0)
            )
        """)

        conn.execute("""
            CREATE TABLE IF NOT EXISTS admins (
                username TEXT PRIMARY KEY,
                password_hash TEXT NOT NULL
            )
        """)


def create_admin(username, password_hash):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO admins VALUES (?, ?)",
            (username, password_hash)
        )


def get_admin_hash(username):
    with get_connection() as conn:
        row = conn.execute(
            "SELECT password_hash FROM admins WHERE username = ?",
            (username,)
        ).fetchone()

        return row["password_hash"] if row else None


def create_customer(account_number, name, username,
                    password_hash, balance):
    try:
        with get_connection() as conn:
            conn.execute("""
                INSERT INTO customers
                (account_number, name, username, password_hash, balance)
                VALUES (?, ?, ?, ?, ?)
            """, (
                account_number, name, username,
                password_hash, balance
            ))

        return True

    except sqlite3.IntegrityError:
        return False


def get_customer(account_number):
    with get_connection() as conn:
        row = conn.execute("""
            SELECT * FROM customers
            WHERE account_number = ?
        """, (account_number,)).fetchone()

        return dict(row) if row else None


def get_all_customers():
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT account_number, name, username, balance
            FROM customers
        """).fetchall()

        return [dict(row) for row in rows]


def change_balance(account_number, amount):
    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE customers
            SET balance = balance + ?
            WHERE account_number = ?
            AND balance + ? BETWEEN 0 AND ?
        """, (amount, account_number, amount, MAX_BALANCE))

        return cursor.rowcount == 1