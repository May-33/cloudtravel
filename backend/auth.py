"""
==================== 认证工具模块 ====================
提供密码哈希、令牌生成与验证、权限检查等功能
使用 werkzeug 进行安全的密码哈希（PBKDF2）
"""

import secrets
from werkzeug.security import generate_password_hash, check_password_hash
from db import query_db, execute_db


def hash_password(password):
    """对密码进行哈希处理（使用 werkzeug 的 PBKDF2 算法）"""
    return generate_password_hash(password, method='pbkdf2:sha256', salt_length=16)


def verify_password(password, password_hash):
    """验证密码是否匹配哈希"""
    return check_password_hash(password_hash, password)


def generate_token():
    """生成随机认证令牌（64字节，128位十六进制）"""
    return secrets.token_hex(32)


def create_token(user_id):
    """为用户创建认证令牌，存入数据库"""
    token = generate_token()
    execute_db(
        'INSERT INTO user_tokens (token, user_id) VALUES (?, ?)',
        (token, user_id)
    )
    return token


def get_user_by_token(token):
    """根据令牌获取用户信息"""
    if not token:
        return None
    token_row = query_db(
        'SELECT user_id FROM user_tokens WHERE token = ?',
        (token,), one=True
    )
    if not token_row:
        return None
    user = query_db(
        'SELECT id, username, email, avatar, role, created_at FROM users WHERE id = ?',
        (token_row['user_id'],), one=True
    )
    return user


def delete_token(token):
    """删除令牌（退出登录）"""
    execute_db('DELETE FROM user_tokens WHERE token = ?', (token,))


def require_auth(request):
    """从请求中提取并验证认证令牌
    返回 (user_dict, error_response)
    如果认证成功，user_dict 有值，error_response 为 None
    如果认证失败，user_dict 为 None，error_response 有值
    """
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return None, ({'success': False, 'message': '未提供认证令牌'}, 401)

    token = auth_header[7:]
    user = get_user_by_token(token)
    if not user:
        return None, ({'success': False, 'message': '认证令牌无效或已过期'}, 401)

    return user, None


def require_admin(user):
    """检查用户是否为管理员
    返回 error_response 或 None
    """
    if user['role'] != 'admin':
        return {'success': False, 'message': '需要管理员权限'}, 403
    return None
