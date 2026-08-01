# Smart Expense Tracker API

A RESTful API built with FastAPI to manage personal expenses. The API supports adding, viewing, filtering, calculating totals, and deleting expenses. Data is stored in a local JSON file without requiring a database.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense
- Interactive API documentation using Swagger

## Tech Stack

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- Pytest

## Project Structure

```
expense_tracker/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── .gitignore
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   ├── storage.py
│   └── expenses.json
└── tests/
    ├── __init__.py
    └── test_api.py
```

## Installation

Clone the repository:

```bash
git clone https://github.com/seshapubharath/smart-expense-tracker-api.git
cd smart-expense-tracker-api
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment

**Git Bash**

```bash
source venv/Scripts/activate
```

**Windows Command Prompt**

```cmd
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the Server

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

## Run Tests

```bash
python -m pytest -v
```

Expected output:

```
5 passed
```

## Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/expenses` | Add a new expense |
| GET | `/expenses` | View all expenses |
| GET | `/expenses/category/{category}` | Filter expenses by category |
| GET | `/expenses/total` | Calculate overall total |
| GET | `/expenses/total/{category}` | Calculate total for a category |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

## Sample Request

POST `/expenses`

```json
{
  "id": 1,
  "title": "Coffee",
  "amount": 150,
  "category": "Food",
  "date": "2026-08-01"
}
```

Sample Response

```json
{
  "message": "Expense added successfully"
}
```