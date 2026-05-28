import pytest
from httpx import ASGITransport, AsyncClient
from faker import Faker
from app.main import app, memory_db

fake = Faker()

@pytest.fixture(autouse=True)
def clear_db():
    memory_db.clear()
    yield
    memory_db.clear()

@pytest.mark.asyncio
async def test_create_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        payload = {"username": fake.user_name(), "age": fake.random_int(min=18, max=60)}
        response = await client.post("/users", json=payload)

    assert response.status_code == 201
    data = response.json()
    assert data["id"] >= 1
    assert data["username"] == payload["username"]
    assert data["age"] == payload["age"]

@pytest.mark.asyncio
async def test_get_existing_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        payload = {"username": fake.user_name(), "age": 30}
        created = await client.post("/users", json=payload)
        user_id = created.json()["id"]
        response = await client.get(f"/users/{user_id}")

    assert response.status_code == 200
    assert response.json()["username"] == payload["username"]

@pytest.mark.asyncio
async def test_get_missing_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        response = await client.get("/users/999999")

    assert response.status_code == 404
    assert response.json()["detail"] == "User not found"

@pytest.mark.asyncio
async def test_delete_existing_user_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        created = await client.post("/users", json={"username": fake.user_name(), "age": 25})
        user_id = created.json()["id"]
        response = await client.delete(f"/users/{user_id}")

    assert response.status_code == 204

@pytest.mark.asyncio
async def test_delete_same_user_twice_async():
    async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
        created = await client.post("/users", json={"username": fake.user_name(), "age": 25})
        user_id = created.json()["id"]
        first = await client.delete(f"/users/{user_id}")
        second = await client.delete(f"/users/{user_id}")

    assert first.status_code == 204
    assert second.status_code == 404
