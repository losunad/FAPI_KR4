# Контрольная работа №4 — FastAPI

Проект выполнен для контрольной работы №4 по дисциплине «Технологии разработки серверных приложений».

## Что реализовано

- Alembic-миграции для таблицы `products`.
- SQLAlchemy-модель `Product` с полями `id`, `title`, `price`, `count`, `description`.
- Добавление двух начальных записей через миграцию.
- Кастомные исключения и обработчики ошибок.
- Pydantic-валидация данных пользователя.
- Кастомный обработчик ошибок валидации.
- Мини-приложение с in-memory пользователями для синхронных и асинхронных тестов.
- CRUD для `Todo` через SQLite.
- Тесты через `pytest`, `pytest-asyncio`, `httpx.AsyncClient`, `ASGITransport`, `Faker`.

## Установка

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Установить зависимости:

```bash
pip install -r requirements.txt
```

## Миграции Alembic

Применить миграции:

```bash
alembic upgrade head
```

Откатить последнюю миграцию:

```bash
alembic downgrade -1
```

Создать новую миграцию автоматически:

```bash
alembic revision --autogenerate -m "migration name"
```

## Запуск приложения

```bash
uvicorn app.main:app --reload
```

Документация Swagger:

```text
http://127.0.0.1:8000/docs
```

## Проверка ключевых эндпоинтов

### Главная страница

```bash
curl http://127.0.0.1:8000/
```

### Создать продукт

```bash
curl -X POST http://127.0.0.1:8000/products \
-H "Content-Type: application/json" \
-d '{"title":"Keyboard","price":59.99,"count":10,"description":"Mechanical keyboard"}'
```

### Получить продукт

```bash
curl http://127.0.0.1:8000/products/1
```

### Проверка кастомной ошибки A

```bash
curl http://127.0.0.1:8000/error/a
```

### Проверка кастомной ошибки B

```bash
curl http://127.0.0.1:8000/error/b/999
```

### Проверка валидации пользователя

```bash
curl -X POST http://127.0.0.1:8000/validate-user \
-H "Content-Type: application/json" \
-d '{"username":"ivan","age":20,"email":"ivan@example.com","password":"password123"}'
```

Некорректный запрос:

```bash
curl -X POST http://127.0.0.1:8000/validate-user \
-H "Content-Type: application/json" \
-d '{"username":"ivan","age":15,"email":"bad-email","password":"123"}'
```

### In-memory пользователи

```bash
curl -X POST http://127.0.0.1:8000/users \
-H "Content-Type: application/json" \
-d '{"username":"test_user","age":22}'
```

```bash
curl http://127.0.0.1:8000/users/1
```

```bash
curl -X DELETE http://127.0.0.1:8000/users/1
```

### CRUD Todo

```bash
curl -X POST http://127.0.0.1:8000/todos \
-H "Content-Type: application/json" \
-d '{"title":"Buy groceries","description":"Milk, eggs, bread"}'
```

```bash
curl http://127.0.0.1:8000/todos/1
```

```bash
curl -X PUT http://127.0.0.1:8000/todos/1 \
-H "Content-Type: application/json" \
-d '{"title":"Buy groceries","description":"Milk, eggs, bread and cheese","completed":true}'
```

```bash
curl -X DELETE http://127.0.0.1:8000/todos/1
```

## Запуск тестов

```bash
pytest
```

## Переменные окружения

Пример находится в `.env.example`.

Файл `.env` не нужно загружать в GitHub, он добавлен в `.gitignore`.
