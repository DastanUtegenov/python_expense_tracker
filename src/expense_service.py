from datetime import date
from expense import Expense
import expense_repository
from decimal import Decimal, InvalidOperation

def create_expense(
        amount,
        category,
        expense_date,
        description
    ):
    try:
        amount = Decimal(amount)
    except InvalidOperation:
        raise ValueError("Invalid amount")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero")

    if amount != amount.quantize(Decimal("0.01")):
        raise ValueError("Amount cannot have more than two decimal places")

    amount_in_cents = int(amount * 100)

    if not category.strip():
        raise ValueError("Category cannot be empty")

    date.fromisoformat(expense_date)

    expense = Expense(
        amount=amount_in_cents,
        category=category.strip(),
        date=expense_date,
        description=description
    )

    expense_repository.add_expense(expense)

def view_expenses():
    return expense_repository.view_expenses()


def search_by_date(
            from_date, 
            to_date
    ):
    date.fromisoformat(to_date)
    date.fromisoformat(from_date)

    if(from_date > to_date):
        raise ValueError("From date cannot be after the to date")

    return expense_repository.search_by_date(
        from_date,
        to_date
    )
    
def get_expenses_by_month(
        year
    ):
    try:
        year = int(year)
        if not 1 <= year <= 9999:
            print("Invalid year")
    except ValueError:
        print("Invalid year")

    return expense_repository.get_expenses_by_year(year)

def get_expense(
        expense_id    
    ):
    return expense_repository.get_expense(expense_id)

def delete_expense(
        expense_id
    ):
    return expense_repository.delete_expense(expense_id)

def update_expense(
        expense_id,
        amount,
        category,
        expense_date,
        description
    ):
    try:
        amount = Decimal(amount)
    except InvalidOperation:
        raise ValueError("Invalid amount")

    if not amount.is_finite() or amount <= 0:
        raise ValueError("Amount must be greater than zero")

    if amount != amount.quantize(Decimal("0.01")):
        raise ValueError("Amount cannot have more than two decimal places")

    amount_in_cents = int(amount * 100)

    if not category.strip():
        raise ValueError("Category cannot be empty")

    date.fromisoformat(expense_date)

    expense = Expense(
        id=expense_id,
        amount=amount_in_cents,
        category=category.strip(),
        date=expense_date,
        description=description
    )

    expense_repository.update_expense(expense)

