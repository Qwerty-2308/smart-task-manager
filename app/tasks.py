from flask import Blueprint, request, jsonify, render_template
from flask_login import login_required, current_user
from app import db, socketio
from app.models import Task

tasks_bp = Blueprint('tasks', __name__)


@tasks_bp.route('/')
@login_required
def index():
    return render_template('index.html')


@tasks_bp.route('/api/tasks', methods=['GET'])
@login_required
def get_tasks():
    tasks = Task.query.filter_by(user_id=current_user.id).order_by(Task.created_date.desc()).all()
    return jsonify([t.to_dict() for t in tasks])


@tasks_bp.route('/api/tasks', methods=['POST'])
@login_required
def add_task():
    data = request.get_json()
    if not data or not data.get('title', '').strip():
        return jsonify({'error': 'Title is required'}), 400

    priority = data.get('priority', 'medium')
    if priority not in ('low', 'medium', 'high'):
        return jsonify({'error': 'Priority must be low, medium, or high'}), 400

    task = Task(
        title=data['title'].strip(),
        description=data.get('description', '').strip(),
        priority=priority,
        status='pending',
        user_id=current_user.id,
    )
    db.session.add(task)
    db.session.commit()

    socketio.emit('task_added', task.to_dict(), room=f'user_{current_user.id}')
    return jsonify(task.to_dict()), 201


@tasks_bp.route('/api/tasks/<int:task_id>', methods=['PUT'])
@login_required
def update_task(task_id: int):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    data = request.get_json()

    if 'title' in data and data['title'].strip():
        task.title = data['title'].strip()
    if 'description' in data:
        task.description = data['description'].strip()
    if 'priority' in data and data['priority'] in ('low', 'medium', 'high'):
        task.priority = data['priority']
    if 'status' in data and data['status'] in ('pending', 'in_progress', 'completed'):
        task.status = data['status']

    db.session.commit()
    socketio.emit('task_updated', task.to_dict(), room=f'user_{current_user.id}')
    return jsonify(task.to_dict())


@tasks_bp.route('/api/tasks/<int:task_id>', methods=['DELETE'])
@login_required
def delete_task(task_id: int):
    task = Task.query.filter_by(id=task_id, user_id=current_user.id).first_or_404()
    db.session.delete(task)
    db.session.commit()
    socketio.emit('task_deleted', {'id': task_id}, room=f'user_{current_user.id}')
    return jsonify({'message': 'Task deleted'})
