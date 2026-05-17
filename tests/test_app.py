# Тести для TaskTracker API
# Flask test client дозволяє перевіряти endpoint без запуску реального сервера

import sys
from pathlib import Path

# Додаємо корінь проєкту до шляху імпорту
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app


def test_health_endpoint():
    # Створення тестового клієнта Flask
    client = app.test_client()

    # Перевірка health endpoint
    response = client.get("/health")

    assert response.status_code == 200
    assert response.get_json() == {"status": "ok"}


def test_create_and_list_task():
    # Перевірка створення задачі і перегляду списку
    client = app.test_client()

    create_response = client.post("/tasks", json={"title": "Підготувати РЗ"})
    assert create_response.status_code == 201

    list_response = client.get("/tasks")
    data = list_response.get_json()

    assert isinstance(data, list)
    assert len(data) >= 1
