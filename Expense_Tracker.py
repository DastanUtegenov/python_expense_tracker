from decimal import Decimal
from prettytable import PrettyTable
from datetime import datetime
import calendar
import sqlite3

def main():
    connection = sqlite3.connect("expenses.db")
    cursor = connection.cursor()

    # check to see if the table exists, if not create it
    cursor.execute('''CREATE TABLE IF NOT EXISTS expenses
                   (amount REAL, category TEXT, date TEXT, description TEXT)''')
    
    while(True): 
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expenses by Date")
        print("4. Show Total Expenses")
        print("5. Exit")
        choice = get_choice()

        match(choice):
            case 1:
                print("\n")
                add_expense(connection, cursor)
            case 2:
                print("\n")
                view_expenses(cursor)
            case 3:
                print("\n")
                search_by_date(cursor)
            case 4:
                print("\n")
                total_expenses_by_month(cursor)
            case 5:
                print("\nExiting the program")
                connection.close()
                exit()

def add_expense(connection, cursor):
    amount = get_amount()
    category = input("Enter Category: ").strip()
    date = get_date()
    description = input("Enter Description: ")
    query = ''' 
        INSERT INTO expenses (amount, category, date, description) 
        VALUES (?, ?, ?, ?)
    '''
    cursor.execute(query, (str(amount), category, date.strftime("%Y-%m-%d"), description))
    connection.commit()

def view_expenses(cursor):
    res = cursor.execute(''' SELECT * FROM expenses ''')
    rows = res.fetchall()
    headers = [column[0] for column in cursor.description]
    table = PrettyTable()
    table.field_names = headers

    for row in rows:
        amount, category, date, description = row
        f_amount = f"${amount:.2f}"
        table.add_row([f_amount, category, date, description])

    print(table)
            
def search_by_date(cursor):
    while True:
        print("From date")
        from_date = get_date()
        print("To date")
        to_date = get_date()
        if(from_date > to_date):
            print("From date cannot be later than the to date\n")
            continue
        break

    query = (f''' SELECT * from expenses WHERE date BETWEEN ? AND ? ''')
    res = cursor.execute(query, (from_date, to_date))
    rows = res.fetchall()
    headers = [column[0] for column in cursor.description]
    table = PrettyTable()
    table.field_names = headers

    for row in rows:
        amount, category, date, description = row
        f_amount = f"${amount:.2f}"
        table.add_row([f_amount, category, date, description])

    print(table)


def total_expenses_by_month(cursor):
    while True:
        try:
            year = input("Enter a year: ")
            datetime.strptime(year, "%Y")
            break
        except ValueError:
            print("Invalid year value. Try again.")
    year_start = f"{year}-01-01"
    year_end = f"{year}-12-31"
    query = (f''' SELECT * from expenses WHERE date between  ? AND ? ''')
    res = cursor.execute(query, (year_start, year_end))
    rows = res.fetchall()
    headers = [column[0] for column in cursor.description]
    table = PrettyTable()
    table.field_names = headers

    total = 0
    for row in rows:
        total += row[0]
        amount, category, date, description = row
        f_amount = f"${amount:.2f}"
        table.add_row([f_amount, category, date, description])

    print(f"\nYour {year}'s total is ${total}")
    print(table)

# getters and limit checkers
def get_choice():
    while True:
        try:
            choice = int(input("Choose an option: "))
            if choice < 1 or choice > 5: 
                print("Please choose a number between 1 and 5.")
                continue
            return choice
        except ValueError:
            print("Invalid value! Please try again")

def get_amount():
    while True:
        try:
            amount = Decimal(input("Enter Amount: "))
            if not amount.is_finite() or amount <= 0:
                print("The amount must be a number higher than $0.00")
                continue
            amount.quantize(Decimal("0.01"))
            return amount
        except ValueError:
            print("Invalid value! Please try again.")

def get_date():
    while True:
        try:
            date = input("Enter Date (MM-DD-YYYY): ")
            return datetime.strptime(date, "%m-%d-%Y")
        except ValueError:
            print("Invalid date format! Try again.")


if __name__ == '__main__':
    main()