from fastapi import APIRouter, HTTPException
from src.models import Expense
from src.storage import load_expenses, save_expenses

router = APIRouter()


@router.get("/")
def home():
    return {
        "message": "Expense Tracker API is running!"
    }
    
@router.get("/expenses")
def get_all_expenses():

    expenses = load_expenses()

    return expenses


@router.post("/expenses")
def add_expense(expense: Expense):

    expenses = load_expenses()

    for existing_expense in expenses:
        if existing_expense["id"] == expense.id:
            raise HTTPException(
                status_code=400,
                detail="Expense ID already exists."
            )

    expenses.append(expense.model_dump())

    save_expenses(expenses)

    return {
        "message": "Expense added successfully"
    }

@router.get("/expenses/category/{category}")
def get_expenses_by_category(category: str):

    expenses = load_expenses()

    filtered_expenses = []
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            filtered_expenses.append(expense)

    return filtered_expenses

@router.get("/expenses/total")
def get_total_expenses():

    expenses = load_expenses()

    total = sum(expense["amount"] for expense in expenses)

    return {
        "total": total
    }

@router.get("/expenses/total/{category}")
def get_category_total(category: str):

    expenses = load_expenses()

    total = sum(
        expense["amount"]
        for expense in expenses
        if expense["category"].lower() == category.lower()
    )

    return {
        "category": category,
        "total": total
    }

@router.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):

    expenses = load_expenses()

    updated_expenses = []

    deleted = False

    for expense in expenses:

        if expense["id"] == expense_id:

            deleted = True

            continue

        updated_expenses.append(expense)

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Expense not found."
        )

    save_expenses(updated_expenses)

    return {
        "message":"Expense deleted successfully."
    }