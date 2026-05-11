from flask import Blueprint, jsonify
from flask_login import login_required, current_user
import pandas as pd
import numpy as np
from app.models import Task

analytics_bp = Blueprint('analytics', __name__)


@analytics_bp.route('/api/analytics')
@login_required
def get_analytics():
    tasks = Task.query.filter_by(user_id=current_user.id).all()

    if not tasks:
        return jsonify({
            'total': 0,
            'completed': 0,
            'pending': 0,
            'in_progress': 0,
            'completion_percentage': 0.0,
            'by_priority': {'low': 0, 'medium': 0, 'high': 0},
        })

    df = pd.DataFrame([t.to_dict() for t in tasks])

    total = int(np.int64(len(df)))
    completed = int(np.int64((df['status'] == 'completed').sum()))
    pending = int(np.int64((df['status'] == 'pending').sum()))
    in_progress = int(np.int64((df['status'] == 'in_progress').sum()))
    completion_pct = float(np.round((completed / total) * 100, 2)) if total > 0 else 0.0

    priority_counts = df['priority'].value_counts().to_dict()

    return jsonify({
        'total': total,
        'completed': completed,
        'pending': pending,
        'in_progress': in_progress,
        'completion_percentage': completion_pct,
        'by_priority': {
            'low': int(priority_counts.get('low', 0)),
            'medium': int(priority_counts.get('medium', 0)),
            'high': int(priority_counts.get('high', 0)),
        },
    })
