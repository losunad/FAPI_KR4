import pytest
from app.main import memory_db

@pytest.fixture(autouse=True)
def clear_memory_db():
    memory_db.clear()
    yield
    memory_db.clear()
