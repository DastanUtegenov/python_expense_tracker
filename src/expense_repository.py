from database import get_connection
from expense import Expense

def add_expense(expense: Expense):
    connection = get_connection()

    try:
        connection.execute(
            '''
            INSERT INTO expenses
            (amount, category, date, description)
            VALUES (?, ?, ?, ?)
            ''',
            (
                expense.amount,
                expense.category,
                expense.date,
                expense.description
            )
        )

        connection.commit()
    finally:
        connection.close()

def view_expenses():
    connection = get_connection()

    try:
        cursor = connection.execute(
            '''
                SELECT id, amount, category, date, description
                FROM expenses
            '''
        )

        expenses = cursor.fetchall()

        return expenses
    finally:
        connection.close()


def search_by_date(from_date, to_date):
    connection = get_connection()

    try:
        cursor = connection.execute(
            ''' 
                SELECT id, amount, category, date, description
                FROM expenses
                WHERE date BETWEEN ? AND ?
            ''',
            (
                from_date,
                to_date
            )
        )

        expenses = cursor.fetchall()
        
        return expenses
    finally:
        connection.close()

def get_expenses_by_year(year):
    connection = get_connection()

    try:
        cursor = connection.execute(
            '''
                SELECT
                    strftime('%m', date) AS month,
                    SUM(amount) AS total
                FROM expenses
                WHERE strftime('%Y', date) = ?
                GROUP BY month
                ORDER BY month
            ''',
            (str(year),)
        )

        return cursor.fetchall()

    finally:
        connection.close()

def get_expense(expense_id):
    connection = get_connection()

    try:
        cursor = connection.execute(
            '''
                SELECT id, amount, category, date, description
                FROM expenses
                WHERE id = ?
            ''',
            (expense_id,)
        )
        expenses = cursor.fetchall()
        
        return expenses
    finally:
        connection.close()

def delete_expense(expense_id):
    connection = get_connection()

    try:
        connection.execute(
            '''
                DELETE FROM expenses
                WHERE id = ?
            ''',
            (expense_id,)
        )

        connection.commit()
    finally:
        connection.close()

def update_expense(expense: Expense):
    connection = get_connection()

    try:
        connection.execute(
            '''
                UPDATE expenses
                SET amount = ?, category = ?, date = ?, description = ?
                WHERE id = ?
            ''',
            (
                expense.amount,
                expense.category,
                expense.date,
                expense.description,
                expense.id
            )
        )

        connection.commit()
    finally:
        connection.close()