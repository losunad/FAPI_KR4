from itertools import count
from threading import Lock
from fastapi import Depends, FastAPI, HTTPException, Request, Response, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from sqlalchemy.orm import Session

from .database import Base, engine, get_db
from .exceptions import CustomExceptionA, CustomExceptionB
from .models import Product, Todo
from .schemas import (
    ErrorResponse,
    MemoryUserIn,
    MemoryUserOut,
    ProductCreate,
    ProductOut,
    TodoCreate,
    TodoOut,
    TodoUpdate,
    ValidationUser,
)

app = FastAPI(title="Контрольная работа №4", version="1.0.0")

# Для удобства проверки без ручного запуска alembic.
# В реальном проекте схему лучше обновлять командой: alembic upgrade head
Base.metadata.create_all(bind=engine)

memory_db: dict[int, dict] = {}
_id_seq = count(start=1)
_id_lock = Lock()

def next_user_id() -> int:
    with _id_lock:
        return next(_id_seq)

@app.exception_handler(CustomExceptionA)
async def custom_exception_a_handler(request: Request, exc: CustomExceptionA):
    print(f"CustomExceptionA: {exc.message}")
    return JSONResponse(
        status_code=400,
        content=ErrorResponse(error_code="CUSTOM_A", message=exc.message).model_dump(),
    )

@app.exception_handler(CustomExceptionB)
async def custom_exception_b_handler(request: Request, exc: CustomExceptionB):
    print(f"CustomExceptionB: {exc.message}")
    return JSONResponse(
        status_code=404,
        content=ErrorResponse(error_code="CUSTOM_B", message=exc.message).model_dump(),
    )

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    return JSONResponse(
        status_code=422,
        content={
            "error_code": "VALIDATION_ERROR",
            "message": "Ошибка валидации входных данных",
            "details": exc.errors(),
        },
    )

@app.get("/")
def root():
    return {"message": "Контрольная работа №4 FastAPI"}

# Задание 9.1: SQLAlchemy-модель Product + Alembic-миграции.
@app.post("/products", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    new_product = Product(**product.model_dump())
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@app.get("/products/{product_id}", response_model=ProductOut)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.get(Product, product_id)
    if product is None:
        raise CustomExceptionB("Product not found")
    return product

# Задание 10.1: пользовательские исключения.
@app.get("/error/a", responses={400: {"model": ErrorResponse}})
def raise_error_a(allowed: bool = False):
    if not allowed:
        raise CustomExceptionA("Доступ запрещён из-за невыполненного условия")
    return {"message": "Условие выполнено"}

@app.get("/error/b/{resource_id}", responses={404: {"model": ErrorResponse}})
def raise_error_b(resource_id: int):
    if resource_id != 1:
        raise CustomExceptionB("Ресурс с таким id не найден")
    return {"id": 1, "name": "demo resource"}

# Задание 10.2: кастомная обработка ошибок валидации.
@app.post("/validate-user")
def validate_user(user: ValidationUser):
    return {"message": "Данные пользователя корректны", "user": user.model_dump()}

# Задания 11.1/11.2: in-memory пользователи и тесты.
@app.post("/users", response_model=MemoryUserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: MemoryUserIn):
    user_id = next_user_id()
    memory_db[user_id] = user.model_dump()
    return {"id": user_id, **memory_db[user_id]}

@app.get("/users/{user_id}", response_model=MemoryUserOut)
def get_user(user_id: int):
    if user_id not in memory_db:
        raise HTTPException(status_code=404, detail="User not found")
    return {"id": user_id, **memory_db[user_id]}

@app.delete("/users/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    if memory_db.pop(user_id, None) is None:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)

# Задание 8.2 из прошлой темы полезно как CRUD-ресурс для тестов и демонстрации БД.
@app.post("/todos", response_model=TodoOut, status_code=status.HTTP_201_CREATED)
def create_todo(todo: TodoCreate, db: Session = Depends(get_db)):
    new_todo = Todo(**todo.model_dump(), completed=False)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@app.get("/todos/{todo_id}", response_model=TodoOut)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.get(Todo, todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo

@app.put("/todos/{todo_id}", response_model=TodoOut)
def update_todo(todo_id: int, todo_data: TodoUpdate, db: Session = Depends(get_db)):
    todo = db.get(Todo, todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    for key, value in todo_data.model_dump().items():
        setattr(todo, key, value)
    db.commit()
    db.refresh(todo)
    return todo

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = db.get(Todo, todo_id)
    if todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    db.delete(todo)
    db.commit()
    return {"message": "Todo deleted successfully"}
