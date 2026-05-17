# Основний Flask застосунок TaskTracker API
# У застосунку реалізовано простий REST API для керування задачами

import os
from flask import Flask, jsonify, request

app = Flask(__name__)

# Для стартової версії використовується пам'ять процесу.
# У подальшому цей шар можна замінити на PostgreSQL.
tasks = []
next_id = 1


@app.route("/")
def index():
    # Головна сторінка потрібна для швидкої перевірки роботи API
    return jsonify({
        "service": "TaskTracker API",
        "status": "running"
    })


@app.route("/health")
def health():
    # Health endpoint використовується для тестів, CI/CD і моніторингу
    return jsonify({"status": "ok"})


@app.route("/tasks", methods=["GET"])
def get_tasks():
    # Повернення всіх задач
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def create_task():
    # Створення нової задачі з JSON тіла запиту
    global next_id

    data = request.get_json(silent=True) or {}
    title = data.get("title")

    if not title:
        return jsonify({"error": "title is required"}), 400

    task = {
        "id": next_id,
        "title": title,
        "done": False
    }

    tasks.append(task)
    next_id += 1

    return jsonify(task), 201


@app.route("/tasks/<int:task_id>/done", methods=["PUT"])
def mark_task_done(task_id):
    # Позначення задачі як виконаної
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return jsonify(task)

    return jsonify({"error": "task not found"}), 404


@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    # Видалення задачі за ідентифікатором
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return jsonify({"deleted": True})

    return jsonify({"error": "task not found"}), 404


if __name__ == "__main__":
    # Порт береться зі змінної середовища, щоб Ansible міг керувати конфігурацією
    port = int(os.environ.get("PORT", 5000))
    app.run(host="127.0.0.1", port=port)
