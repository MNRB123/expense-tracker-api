# Expense Tracker API

A backend API built with FastAPI and SQLite to track daily expenses.

## Features
- POST /expenses - Add a new expense
- GET /expenses - View all expenses
- GET /total - Get total spending
- DELETE /expenses/{id} - Delete an expense

## Tech Stack
- Python
- FastAPI
- SQLite

## How to Run

pip install -r requirements.txt

python -m uvicorn main:app --reload

Then open http://127.0.0.1:8000/docs