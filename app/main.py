import os
from flask import Flask, jsonify, request
import psycopg2

app = Flask(__name__)

todos = [
    {"id": 1, "title": "Setup GitHub Repository", "done": True},
    {"id": 2, "title": "Build Docker Pipeline", "done": False},
]


def get_db_connection():
    db_url = os.environ.get("DATABASE_URL")
    if not db_url:
        return None
    return psycopg2.connect(db_url)


@app.route("/")
def home():
    return jsonify({"message": "DevOps Todo API is running!", "version": "1.0.0"})


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/todos", methods=["GET"])
def get_todos():
    return jsonify(todos), 200


@app.route("/todos", methods=["POST"])
def add_todo():
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400
    new_todo = {
        "id": len(todos) + 1,
        "title": data["title"],
        "done": False,
    }
    todos.append(new_todo)
    return jsonify(new_todo), 201


@app.route("/todos/<int:todo_id>", methods=["DELETE"])
def delete_todo(todo_id):
    global todos
    todos = [t for t in todos if t["id"] != todo_id]
    return jsonify({"message": f"Todo {todo_id} deleted"}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
