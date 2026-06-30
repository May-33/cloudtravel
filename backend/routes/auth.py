"""
==================== 认证路由 ====================
提供用户注册、登录、退出、获取当前用户信息等API
端点:
  POST /api/auth/register  - 注册新用户
  POST /api/auth/login     - 用户登录
  POST /api/auth/logout    - 退出登录
  GET  /api/auth/me        - 获取当前登录用户信息
"""

from flask import Blueprint, request, jsonify
from db import query_db, execute_db
from auth import hash_password, verify_password, create_token, delete_token, get_user_by_token, require_auth
from validators import validate_register, validate_login

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    """用户注册接口"""
    data = request.get_json(silent=True) or {}

    username = data.get('username', '').strip()
    email = data.get('email', '').strip()
    password = data.get('password', '')

    # 后端表单验证
    is_valid, error_msg = validate_register(username, email, password)
    if not is_valid:
        return jsonify({'success': False, 'message': error_msg}), 400

    # 检查邮箱是否已注册
    existing = query_db('SELECT id FROM users WHERE email = ?', (email,), one=True)
    if existing:
        return jsonify({'success': False, 'message': '该邮箱已被注册'}), 409

    # 检查用户名是否已存在
    existing = query_db('SELECT id FROM users WHERE username = ?', (username,), one=True)
    if existing:
        return jsonify({'success': False, 'message': '该用户名已被使用'}), 409

    # 创建用户
    password_hash = hash_password(password)
    result = execute_db(
        'INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
        (username, email, password_hash)
    )

    # 自动登录，返回令牌
    token = create_token(result['last_id'])

    user = query_db(
        'SELECT id, username, email, avatar, role, created_at FROM users WHERE id = ?',
        (result['last_id'],), one=True
    )

    return jsonify({
        'success': True,
        'message': '注册成功',
        'token': token,
        'user': user
    }), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    """用户登录接口"""
    data = request.get_json(silent=True) or {}

    account = data.get('account', '').strip()
    password = data.get('password', '')

    # 后端验证
    is_valid, error_msg = validate_login(account, password)
    if not is_valid:
        return jsonify({'success': False, 'message': error_msg}), 400

    # 查找用户（支持邮箱或用户名登录）
    user = query_db(
        'SELECT id, username, email, password_hash, avatar, role, created_at FROM users WHERE email = ? OR username = ?',
        (account, account), one=True
    )

    if not user or not verify_password(password, user['password_hash']):
        return jsonify({'success': False, 'message': '账号或密码错误'}), 401

    # 创建认证令牌
    token = create_token(user['id'])

    # 返回用户信息（不含密码）
    user_info = {
        'id': user['id'],
        'username': user['username'],
        'email': user['email'],
        'avatar': user['avatar'],
        'role': user['role'],
        'created_at': user['created_at']
    }

    return jsonify({
        'success': True,
        'message': '登录成功',
        'token': token,
        'user': user_info
    })


@auth_bp.route('/logout', methods=['POST'])
def logout():
    """退出登录接口"""
    auth_header = request.headers.get('Authorization', '')
    if auth_header.startswith('Bearer '):
        token = auth_header[7:]
        delete_token(token)

    return jsonify({'success': True, 'message': '已退出登录'})


@auth_bp.route('/me', methods=['GET'])
def get_me():
    """获取当前登录用户信息"""
    user, error = get_user_by_token(
        request.headers.get('Authorization', '').replace('Bearer ', '') if request.headers.get('Authorization', '').startswith('Bearer ') else ''
    )
    if not user:
        # 令牌无效也返回未登录状态，而非 401 错误
        return jsonify({'success': True, 'user': None})

    return jsonify({'success': True, 'user': user})


@auth_bp.route('/change-password', methods=['POST'])
def change_password():
    """修改密码"""
    from auth import require_auth
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    data = request.get_json(silent=True) or {}
    old_password = data.get('old_password', '')
    new_password = data.get('new_password', '')

    if not old_password or not new_password:
        return jsonify({'success': False, 'message': '请输入旧密码和新密码'}), 400

    # 验证旧密码
    user_full = query_db('SELECT password_hash FROM users WHERE id = ?', (user['id'],), one=True)
    if not verify_password(old_password, user_full['password_hash']):
        return jsonify({'success': False, 'message': '旧密码不正确'}), 400

    # 验证新密码
    if len(new_password) < 6:
        return jsonify({'success': False, 'message': '新密码长度至少6位'}), 400

    # 更新密码
    new_hash = hash_password(new_password)
    execute_db('UPDATE users SET password_hash = ? WHERE id = ?', (new_hash, user['id']))

    return jsonify({'success': True, 'message': '密码修改成功'})


@auth_bp.route('/users', methods=['GET'])
@require_auth
def list_users():
    """获取所有用户列表（管理员专用）"""
    user = request.current_user
    if user['role'] != 'admin':
        return jsonify({'success': False, 'message': '需要管理员权限'}), 403

    users = query_db(
        'SELECT id, username, email, avatar, role, created_at FROM users ORDER BY id ASC'
    )

    return jsonify({'success': True, 'data': users})


@auth_bp.route('/users/<int:user_id>', methods=['DELETE'])
@require_auth
def delete_user(user_id):
    """删除用户（管理员专用）"""
    user = request.current_user
    if user['role'] != 'admin':
        return jsonify({'success': False, 'message': '需要管理员权限'}), 403

    if user_id == user['id']:
        return jsonify({'success': False, 'message': '不能删除自己的账号'}), 400

    existing = query_db('SELECT id FROM users WHERE id = ?', (user_id,), one=True)
    if not existing:
        return jsonify({'success': False, 'message': '用户不存在'}), 404

    execute_db('DELETE FROM users WHERE id = ?', (user_id,))
    return jsonify({'success': True, 'message': '用户已删除'})
