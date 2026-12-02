Python Expense Tracker

A command-line expense tracker built with Python and SQLite. Allows users to record expenses, view transaction history, search by date range, and generate yearly spending summaries.

Features

Add and view expenses

Search expenses by date range

Generate monthly spending summaries by year

Store expense data persistently using SQLite

Use integer cents for accurate monetary calculations

Technologies

Python

SQLite

Dataclasses

Decimal

Project Structure

main.py – Command-line interface

database.py – Database initialization and connections

expense.py – Expense data model

expense_repository.py – Database queries and operations

expense_service.py – Business logic and validation

Run

python src/main.py

Future Improvements

Automated testing

Expense editing and deletion

Category-based spending reports

Flask web interface