import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "expenses.db"


def get_connection():
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    connection = get_connection()

    try:
        connection.execute("BEGIN")
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY,
                amount INTEGER,
                category TEXT,
                date TEXT,
                description TEXT
            )
            """
        )

        columns = {
            row[1]
            for row in connection.execute("PRAGMA table_info(expenses)")
        }
        if "id" not in columns:
            connection.execute(
                """
                CREATE TABLE expenses_with_id (
                    id INTEGER PRIMARY KEY,
                    amount INTEGER,
                    category TEXT,
                    date TEXT,
                    description TEXT
                )
                """
            )
            connection.execute(
                """
                INSERT INTO expenses_with_id (amount, category, date, description)
                SELECT amount, category, date, description
                FROM expenses
                """
            )
            connection.execute("DROP TABLE expenses")
            connection.execute(
                "ALTER TABLE expenses_with_id RENAME TO expenses"
            )
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()
