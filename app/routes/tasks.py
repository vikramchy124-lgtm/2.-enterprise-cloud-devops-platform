from flask import Blueprint, jsonify, request

from app.extensions import db
from app.models.task import Task

tasks_bp = Blueprint("tasks", __name__)


@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({
            "error": "Task title is required"
        }), 400

    task = Task(
        title=data["title"],
        description=data.get("description"),
        status="pending"
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Task created successfully",
        "task": task.to_dict()
    }), 201


@tasks_bp.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = Task.query.order_by(Task.id.desc()).all()

    return jsonify({
        "count": len(tasks),
        "tasks": [task.to_dict() for task in tasks]
    }), 200


# UPDATE TASK
@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    task = db.session.get(Task, task_id)

    if not task:
        return jsonify({
            "error": "Task not found"
        }), 404

    data = request.get_json()

    if not data:
        return jsonify({
            "error": "Request body is required"
        }), 400

    if "title" in data:
        if not data["title"]:
            return jsonify({
                "error": "Task title cannot be empty"
            }), 400
        task.title = data["title"]

    if "description" in data:
        task.description = data["description"]

    if "status" in data:
        if data["status"] not in ["pending", "in_progress", "completed"]:
            return jsonify({
                "error": "Invalid task status"
            }), 400
        task.status = data["status"]

    db.session.commit()

    return jsonify({
        "message": "Task updated successfully",
        "task": task.to_dict()
    }), 200

# DELETE TASK
@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    task = db.session.get(Task, task_id)

    if not task:
        return jsonify({
            "error": "Task not found"
        }), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({
        "message": "Task deleted successfully",
        "task_id": task_id
    }), 200
