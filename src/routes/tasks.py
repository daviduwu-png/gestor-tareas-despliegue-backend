from flask import Blueprint, jsonify, request
from ..extensions import db
from ..models import Task

tasks_bp = Blueprint("tasks", __name__, url_prefix="/api")


@tasks_bp.get("/health")
def health():
    return jsonify({"status": "ok", "message": "API funcionando correctamente"}), 200


@tasks_bp.get("/tasks")
def get_tasks():
    tasks = Task.query.order_by(Task.id.desc()).all()
    return jsonify([t.to_dict() for t in tasks]), 200


@tasks_bp.post("/tasks")
def create_task():
    data = request.get_json()

    if not data or not data.get("title"):
        return jsonify({"error": "El campo 'title' es obligatorio"}), 400

    task = Task(
        title=data["title"].strip(),
        description=data.get("description", "").strip(),
        completed=data.get("completed", False),
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task.to_dict()), 201


@tasks_bp.get("/tasks/<int:task_id>")
def get_task(task_id: int):
    task = db.session.get(Task, task_id)
    if not task:
        return jsonify({"error": "Tarea no encontrada"}), 404
    return jsonify(task.to_dict()), 200


@tasks_bp.put("/tasks/<int:task_id>")
def update_task(task_id: int):
    task = db.session.get(Task, task_id)
    if not task:
        return jsonify({"error": "Tarea no encontrada"}), 404

    data = request.get_json()
    if "title" in data:
        task.title = data["title"].strip()
    if "description" in data:
        task.description = data["description"].strip()
    if "completed" in data:
        task.completed = bool(data["completed"])

    db.session.commit()
    return jsonify(task.to_dict()), 200


@tasks_bp.delete("/tasks/<int:task_id>")
def delete_task(task_id: int):
    task = db.session.get(Task, task_id)
    if not task:
        return jsonify({"error": "Tarea no encontrada"}), 404

    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": f"Tarea {task_id} eliminada correctamente"}), 200
