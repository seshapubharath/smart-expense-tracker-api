from fastapi.testclient import TestClient
from src.main import app
import json

client = TestClient(app)


def setup_function():
    """Reset the JSON file before every test."""
    with open("src/expenses.json", "w") as file:
        json.dump([], file)


def test_add_expense():
    response = client.post(
        "/expenses",
        json={
            "id": 1,
            "title": "Coffee",
            "amount": 150,
            "category": "Food",
            "date": "2026-08-01",
        },
    )

    assert response.status_code == 200
    assert response.json()["message"] == "Expense added successfully"


def test_get_all_expenses():

    client.post(
        "/expenses",
        json={
            "id":1,
            "title":"Coffee",
            "amount":150,
            "category":"Food",
            "date":"2026-08-01"
        }
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1



def test_filter_by_category():

    client.post(
        "/expenses",
        json={
            "id":1,
            "title":"Coffee",
            "amount":150,
            "category":"Food",
            "date":"2026-08-01"
        }
    )

    client.post(
        "/expenses",
        json={
            "id":2,
            "title":"Bus",
            "amount":50,
            "category":"Travel",
            "date":"2026-08-01"
        }
    )

    response = client.get("/expenses/category/Food")

    assert len(response.json()) == 1
    assert response.json()[0]["category"] == "Food"


def test_total():

    client.post(
        "/expenses",
        json={
            "id":1,
            "title":"Coffee",
            "amount":100,
            "category":"Food",
            "date":"2026-08-01"
        }
    )

    client.post(
        "/expenses",
        json={
            "id":2,
            "title":"Bus",
            "amount":200,
            "category":"Travel",
            "date":"2026-08-01"
        }
    )

    response = client.get("/expenses/total")

    assert response.json()["total"] == 300



def test_delete():

    client.post(
        "/expenses",
        json={
            "id":1,
            "title":"Coffee",
            "amount":150,
            "category":"Food",
            "date":"2026-08-01"
        }
    )

    response = client.delete("/expenses/1")

    assert response.status_code == 200

    response = client.get("/expenses")

    assert len(response.json()) == 0