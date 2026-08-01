# Smart Expense Tracker API

A RESTful API built with **FastAPI** to manage personal expenses.

This project was developed as part of the **Software Engineering Apprenticeship 2026** take-home assignment.

---

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense
- Interactive Swagger API documentation
- Automated API tests using pytest

---

## Tech Stack

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- Pytest

---

## Project Structure

```
expense_tracker/
│
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── models.py
│   ├── routes.py
│   ├── storage.py
│   └── expenses.json
│
└── tests/
    ├── __init__.py
    └── test_api.py
```

---

## Installation

Clone the repository

```bash
git clone <repository-url>
cd expense_tracker
```

Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

Git Bash

```bash
source venv/Scripts/activate
```

Windows Command Prompt

```cmd
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the API

```bash
uvicorn src.main:app --reload
```

Server runs at

```
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## Running Tests

```bash
python -m pytest -v
```

Expected Output

```
===== 5 passed =====
```

---

## API Endpoints

| Method | Endpoint | Description |
|----------|----------|-------------|
| GET | / | Health Check |
| POST | /expenses | Add Expense |
| GET | /expenses | Get All Expenses |
| GET | /expenses/category/{category} | Filter by Category |
| GET | /expenses/total | Total Expenses |
| GET | /expenses/total/{category} | Category Total |
| DELETE | /expenses/{expense_id} | Delete Expense |

---

## Sample Request

POST `/expenses`

```json
{
    "id":1,
    "title":"Coffee",
    "amount":150,
    "category":"Food",
    "date":"2026-08-01"
}
```

Response

```json
{
    "message":"Expense added successfully"
}
```

---

## Future Improvements

- SQLite / PostgreSQL support
- User Authentication
- Expense Update Endpoint
- Pagination
- Docker Deployment

---

## Author

Bharath Chand