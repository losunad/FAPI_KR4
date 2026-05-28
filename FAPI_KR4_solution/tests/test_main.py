from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Контрольная работа №4 FastAPI"

def test_custom_exception_a():
    response = client.get("/error/a")
    assert response.status_code == 400
    assert response.json()["error_code"] == "CUSTOM_A"

def test_custom_exception_b():
    response = client.get("/error/b/999")
    assert response.status_code == 404
    assert response.json()["error_code"] == "CUSTOM_B"

def test_validate_user_success():
    payload = {
        "username": "ivan",
        "age": 20,
        "email": "ivan@example.com",
        "password": "password123"
    }
    response = client.post("/validate-user", json=payload)
    assert response.status_code == 200
    assert response.json()["message"] == "Данные пользователя корректны"

def test_validate_user_error():
    payload = {
        "username": "ivan",
        "age": 15,
        "email": "bad-email",
        "password": "123"
    }
    response = client.post("/validate-user", json=payload)
    assert response.status_code == 422
    assert response.json()["error_code"] == "VALIDATION_ERROR"

def test_memory_user_crud_sync():
    create_response = client.post("/users", json={"username": "test_user", "age": 22})
    assert create_response.status_code == 201
    user_id = create_response.json()["id"]

    get_response = client.get(f"/users/{user_id}")
    assert get_response.status_code == 200
    assert get_response.json()["username"] == "test_user"

    delete_response = client.delete(f"/users/{user_id}")
    assert delete_response.status_code == 204

    second_delete = client.delete(f"/users/{user_id}")
    assert second_delete.status_code == 404
