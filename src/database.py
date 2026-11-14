import sqlite3

def get_connection():
    return sqlite3.connect("expenses.db")

def initialize_database():
    connection = get_connection()

    try:
        connection.execute('''CREATE TABLE IF NOT EXISTS expenses
                        (amount INTEGER, category TEXT, date TEXT, description TEXT)''')

        connection.commit()
    finally:
        connection.close()