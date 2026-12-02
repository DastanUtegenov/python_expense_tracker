from flask import Flask, render_template, request, url_for, redirect
from database import initialize_database
from expense_service import view_expenses, create_expense

app = Flask(__name__)
initialize_database()

@app.route("/")
def home():
    expenses = view_expenses()

    return render_template(
        'index.html',
        expenses=expenses
    )

@app.route("/create", methods=["GET", "POST"])
def create_new_expense():
    if request.method == "POST":
        
        amount = float(request.form["amount"])
        category = request.form["category"]
        description = request.form["description"]
        expense_date = request.form["date"]

        create_expense(amount, category, expense_date, description)
        return redirect(url_for('home'))
    else:
        return render_template('create_new_expense.html')

@app.route("/<int:expense_id>/delete", methods=["POST"])
def delete_expense(expense_id):
    
    delete_expense(expense_id)
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)