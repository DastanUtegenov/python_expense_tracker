from flask import Flask, render_template, request, url_for, redirect, jsonify
from database import initialize_database
from expense_service import get_expense, view_expenses, create_expense, delete_expense, update_expense

app = Flask(__name__)
initialize_database()

@app.route("/")
def home():
    expenses = view_expenses()

    return render_template(
        'dashboard.html',
        expenses=expenses
    )

@app.route("/api/expenses")
def get_data():
    expenses = view_expenses()
    return jsonify(expenses)

@app.route("/transactions")
def transactions():
    expenses = view_expenses()
    return render_template(
        "index.html",
        expenses = expenses
    )

@app.route("/create", methods=["GET", "POST"])
def create_new_expense():
    if request.method == "POST":
        
        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]
        expense_date = request.form["date"]

        create_expense(amount, category, expense_date, description)
        return redirect(url_for('home'))
    else:
        return render_template('create_new_expense.html')

@app.route("/expenses/<int:expense_id>/delete", methods=["POST"])
def del_expense(expense_id):
    
    delete_expense(expense_id)
    return redirect(url_for("home"))

@app.route("/expenses/<int:expense_id>/edit", methods=["GET", "POST"])
def edit_expense(expense_id):
    if(request.method == "POST"):
        amount = request.form["amount"]
        category = request.form["category"]
        description = request.form["description"]
        expense_date = request.form["date"]

        update_expense(expense_id, amount, category, expense_date, description)
        return redirect(url_for('home'))
    else:
        expense = get_expense(expense_id)
        if not expense:
            return "Expense not found", 404
        return render_template('edit_expense.html', expense=expense[0])



if __name__ == "__main__":
    app.run(debug=True)