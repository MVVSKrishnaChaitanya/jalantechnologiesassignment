from flask import Blueprint, request, jsonify
from .models import tasks, comments

api = Blueprint("api", __name__)

# ---------- HEALTH ----------
@api.route("/health", methods=["GET"])
def health():
    return {"status": "OK"}


# ---------- TASK CRUD ----------
@api.route("/tasks", methods=["POST"])
def create_task():
    task_id = len(tasks) + 1
    data = request.json
    tasks[task_id] = {"id": task_id, "title": data["title"]}
    return jsonify(tasks[task_id]), 201


@api.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(list(tasks.values()))


@api.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    tasks.pop(task_id, None)
    return {"message": "Task deleted"}


# ---------- COMMENT CRUD ----------
@api.route("/tasks/<int:task_id>/comments", methods=["POST"])
def add_comment(task_id):
    comment_id = len(comments) + 1
    data = request.json
    comments[comment_id] = {
        "id": comment_id,
        "task_id": task_id,
        "text": data["text"]
    }
    return jsonify(comments[comment_id]), 201


@api.route("/tasks/<int:task_id>/comments", methods=["GET"])
def get_comments(task_id):
    task_comments = [
        c for c in comments.values() if c["task_id"] == task_id
    ]
    return jsonify(task_comments)


@api.route("/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    comments.pop(comment_id, None)
    return {"message": "Comment deleted"}

@api.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    if task_id not in tasks:
        return {"error": "Task not found"}, 404

    data = request.json
    tasks[task_id]["title"] = data["title"]
    return tasks[task_id]

@api.route("/", methods=["GET"])
def home():
    return {
        "message": "Backend is running successfully"
    }
