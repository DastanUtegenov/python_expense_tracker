import database
import expense_service


def main():
    database.initialize_database()
    while(True):
        print("\nExpense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Search Expenses by Date")
        print("4. Show Total Expenses For Year By Month")
        print("5. Exit")
        choice = get_choice(1,5)
        
        match(choice):
            case 1:
                print("\n")
                amount = input("Enter Amount: ")
                category = input("Enter Category: ").strip()
                expense_date = input("Enter Date(YYYY-MM-DD): ")
                description = input("Enter Description: ")
                expense_service.create_expense(amount, category, expense_date, description)
            case 2:
                print("\n")
                expenses = expense_service.view_expenses()

                for expense_id, amount, category, expense_date, description in expenses:
                    dollars = amount / 100

                    print(
                        f"#{expense_id} | ${dollars:.2f} | {category} | "
                        f"{expense_date} | {description}"
                    )
            case 3:
                print("\n")
                print("From date: ")
                from_date = input()
                print("To date: ")
                to_date = input()
                expenses = expense_service.search_by_date(from_date, to_date)
                
                for expense_id, amount, category, expense_date, description in expenses:
                    dollars = amount / 100

                    print(
                        f"#{expense_id} | ${dollars:.2f} | {category} | "
                        f"{expense_date} | {description}"
                    )
            case 4:
                print("\n")
                year = input("Year: ")
                expenses = expense_service.get_expenses_by_month(year)
                            
                for month, total in expenses:

                    total = total / 100
                    print(f"Month {month}: ${total:.2f}")
            case 5:
                print("\nExiting the program")
                exit()

def get_choice(min_choice, max_choice):
    while True:
        try:
            choice = int(input("Choose an option: "))

            if choice < min_choice or choice > max_choice:
                print(f"Please choose a number between {min_choice} and {max_choice}.")
                continue

            return choice

        except ValueError:
            print("Invalid value! Please try again.")


if __name__ == "__main__":
    main()