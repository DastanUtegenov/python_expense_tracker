import csv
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
                view_expenses(connection, cursor)
            case 3:
                print("\n")
                search_by_date(filename)
            case 4:
                print("\n")
                total_expenses_by_month(filename)
            case 5:
                print("\nExiting the program")
                exit()

def add_expense(connection, cursor):
    amount = get_amount()
    category = input("Enter Category: ")
    date = get_date()
    description = input("Enter Description: ")
    query = ''' 
        INSERT INTO expenses (amount, category, date, description) 
        VALUES (?, ?, ?, ?)
    '''
    cursor.execute(query, (str(amount), category, date, description))
    connection.commit()

def view_expenses(connection, cursor):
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
            
def search_by_date(filename):
    with open(filename, mode='r', encoding='utf-8', newline='') as file:
        reader = csv.reader(file)
        headers = next(reader)
        table = PrettyTable()
        table.field_names = headers

        while True:
            from_date = input("From Date: ")
            try:
                from_date = datetime.strptime(from_date, "%m/%d/%Y")
                break
            except ValueError:
                print("Invalid From Date! Try Again.")
        while True:
            to_date = input("To Date: ")
            try:
                to_date = datetime.strptime(to_date, "%m/%d/%Y")
                break
            except ValueError:
                print("Invalid To Date! Try Again.")

        if from_date > to_date:
            print("\nFrom Date cannot be after To Date!")
            return

        for row in reader:
            row[2] = datetime.strptime(row[2], "%m/%d/%Y")
            if row[2] < from_date or row[2] > to_date:
                continue
            else:
                table.add_row(row)

        table.custom_format['Date'] = lambda field, value: value.strftime("%m/%d/%Y")
        print(table)


def total_expenses_by_month(filename):
    with open(filename, mode='r', encoding='utf-8', newline='') as file:
        total = Decimal("0.00")
        reader = csv.reader(file)
        headers = next(reader)
        table = PrettyTable()
        table.field_names = headers

        while True:
            month = input("Which Month's Expenses Would You Like to See: ").strip().title()
            try:
                month_index = list(calendar.month_name).index(month)
                break
            except ValueError:
                print("Invalid input! Try again.")

        for row in reader:
            row_month = row[2].split("/")[0]
            if int(row_month) == month_index:
                table.add_row(row)
                total += Decimal(row[0].replace("$", ""))
            else:
                continue

        print(f"\nYour total for the month of {month} is ${total}\n")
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
            datetime.strptime(date, "%m-%d-%Y")
            return date
        except ValueError:
            print("Invalid date format! Try again.")


if __name__ == '__main__':
    main()