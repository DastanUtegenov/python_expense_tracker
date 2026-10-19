import csv
from decimal import Decimal
from prettytable import PrettyTable
from datetime import datetime
import calendar

def main():
    filename = "expenses.csv"
    while(True): 
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expenses by Date")
        print("4. Show Total Expenses")
        print("5. Exit")
        choice = int(input("Choose an option: "))

        if choice < 1 or choice > 5: 
            print("\nInvalid input! Try Again.\n")
            continue

        match(choice):
            case 1:
                print("\n")
                add_expense(filename)
            case 2:
                print("\n")
                view_expenses(filename)
            case 3:
                print("\n")
                search_by_date(filename)
            case 4:
                print("\n")
                total_expenses_by_month(filename)
            case 5:
                print("\nExiting the program")
                exit()

def add_expense(filename):
    amount = Decimal(input("Enter Amount: ")).quantize(Decimal("0.01"))
    category = input("Enter Category: ")
    while True:
        date = input("Enter Date (MM/DD/YYYY): ")

        try:
            datetime.strptime(date, "%m/%d/%Y")
            break
        except ValueError:
            print("Invalid Date! Try Again.")
    description = input("Enter Description: ")
    with open(filename, mode="a", encoding='utf-8', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([f"${amount}", category, date, description])

def view_expenses(filename):
    with open(filename, mode='r', encoding='utf-8', newline='') as file:
        reader = csv.reader(file)
        headers = next(reader)
        table = PrettyTable()
        table.field_names = headers

        sorting = input("Sort By (Amount, Category, Date): ").strip().title()

        for row in reader:
            row[0] = Decimal(row[0].replace("$", ""))
            row[2] = datetime.strptime(row[2], "%m/%d/%Y")
            table.add_row(row)

        if sorting in table.field_names:
            table.sortby = sorting
            table.reversesort = True
        else:
            print("Invalid sorting option")

        table.custom_format['Amount'] = lambda field, value: f"${value:.2f}"
        table.custom_format['Date'] = lambda field, value: value.strftime("%m/%d/%Y")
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

if __name__ == '__main__':
    main()