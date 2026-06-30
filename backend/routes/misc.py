"""
==================== 订阅与联系路由 ====================
提供邮箱订阅和联系表单提交功能
端点:
  POST /api/subscribe     - 邮箱订阅
  POST /api/contact       - 联系表单提交
"""

from flask import Blueprint, request, jsonify
from db import execute_db, query_db
from validators import validate_contact

misc_bp = Blueprint('misc', __name__, url_prefix='/api')


@misc_bp.route('/subscribe', methods=['POST'])
def subscribe():
    """邮箱订阅"""
    data = request.get_json(silent=True) or {}
    email = data.get('email', '').strip()

    if not email:
        return jsonify({'success': False, 'message': '请输入邮箱地址'}), 400

    import re
    if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
        return jsonify({'success': False, 'message': '邮箱格式不正确'}), 400

    # 检查是否已订阅
    existing = query_db('SELECT id FROM subscriptions WHERE email = ?', (email,), one=True)
    if existing:
        return jsonify({'success': False, 'message': '该邮箱已订阅'}), 409

    execute_db('INSERT INTO subscriptions (email) VALUES (?)', (email,))

    return jsonify({'success': True, 'message': '订阅成功！我们会将最新旅行资讯发送到 ' + email})


@misc_bp.route('/contact', methods=['POST'])
def contact():
    """联系表单提交"""
    data = request.get_json(silent=True) or {}

    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    subject = data.get('subject', '').strip()
    message = data.get('message', '').strip()

    # 后端验证
    is_valid, error_msg = validate_contact(name, email, subject, message)
    if not is_valid:
        return jsonify({'success': False, 'message': error_msg}), 400

    # 保存联系留言到数据库
    execute_db(
        'INSERT INTO contact_messages (name, email, subject, message) VALUES (?, ?, ?, ?)',
        (name, email, subject, message)
    )

    return jsonify({
        'success': True,
        'message': f'感谢您的留言，{name}！我们会尽快与您联系。'
    })
