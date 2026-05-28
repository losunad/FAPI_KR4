from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_todo_crud():
    created = client.post("/todos", json={"title": "Buy groceries", "description": "Milk, eggs, bread"})
    assert created.status_code == 201
    todo_id = created.json()["id"]
    assert created.json()["completed"] is False

    got = client.get(f"/todos/{todo_id}")
    assert got.status_code == 200
    assert got.json()["title"] == "Buy groceries"

    updated = client.put(
        f"/todos/{todo_id}",
        json={"title": "Buy groceries", "description": "Milk, eggs, bread and cheese", "completed": True},
    )
    assert updated.status_code == 200
    assert updated.json()["completed"] is True

    deleted = client.delete(f"/todos/{todo_id}")
    assert deleted.status_code == 200
    assert deleted.json()["message"] == "Todo deleted successfully"

    missing = client.get(f"/todos/{todo_id}")
    assert missing.status_code == 404
