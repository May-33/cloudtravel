"""
==================== 后端表单验证模块 ====================
对所有用户提交的数据进行服务器端验证
与前端验证形成双重保障，防止绕过前端直接调用API
"""

import re


def validate_register(username, email, password):
    """验证注册表单数据
    Returns: (is_valid, error_message)
    """
    # 用户名验证
    if not username:
        return False, '用户名不能为空'
    if len(username) < 3 or len(username) > 20:
        return False, '用户名长度需为3-20个字符'
    if not re.match(r'^[\u4e00-\u9fa5a-zA-Z0-9_]+$', username):
        return False, '用户名只能包含中文、字母、数字和下划线'

    # 邮箱验证
    if not email:
        return False, '邮箱不能为空'
    if not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
        return False, '邮箱格式不正确'

    # 密码验证
    if not password:
        return False, '密码不能为空'
    if len(password) < 6:
        return False, '密码长度至少6位'
    if len(password) > 50:
        return False, '密码长度不能超过50位'
    if not re.match(r'(?=.*[a-zA-Z])(?=.*\d)', password):
        return False, '密码需同时包含字母和数字'

    return True, ''


def validate_login(account, password):
    """验证登录表单数据"""
    if not account:
        return False, '请输入账号'
    if not password:
        return False, '请输入密码'
    return True, ''


def validate_review(content, rating):
    """验证评论数据"""
    if not content or not content.strip():
        return False, '评论内容不能为空'
    if len(content.strip()) < 5:
        return False, '评论内容至少5个字符'
    if len(content.strip()) > 500:
        return False, '评论内容不能超过500个字符'
    try:
        r = int(rating)
        if r < 1 or r > 5:
            return False, '评分需在1-5之间'
    except (ValueError, TypeError):
        return False, '评分格式不正确'
    return True, ''


def validate_contact(name, email, subject, message):
    """验证联系表单数据"""
    if not name or len(name.strip()) < 2:
        return False, '姓名至少2个字符'
    if not email or not re.match(r'^[^\s@]+@[^\s@]+\.[^\s@]+$', email):
        return False, '请输入有效的邮箱地址'
    if not subject:
        return False, '请选择主题'
    if not message or len(message.strip()) < 10:
        return False, '留言内容至少10个字符'
    if len(message.strip()) > 500:
        return False, '留言内容不能超过500个字符'
    return True, ''


def validate_destination(data):
    """验证景点数据（管理员增改时使用）"""
    required_fields = ['name', 'location', 'description', 'image', 'category']
    for field in required_fields:
        if not data.get(field):
            return False, f'{field} 字段不能为空'
    if len(data['name']) > 50:
        return False, '景点名称不能超过50个字符'
    if len(data['description']) > 500:
        return False, '简介不能超过500个字符'
    try:
        price = float(data.get('price', 0))
        if price < 0:
            return False, '价格不能为负数'
    except (ValueError, TypeError):
        return False, '价格格式不正确'
    try:
        rating = float(data.get('rating', 5.0))
        if rating < 1 or rating > 5:
            return False, '评分需在1-5之间'
    except (ValueError, TypeError):
        return False, '评分格式不正确'
    return True, ''


def validate_guide(data):
    """验证攻略数据"""
    if not data.get('title'):
        return False, '标题不能为空'
    if len(data['title']) > 100:
        return False, '标题不能超过100个字符'
    if not data.get('excerpt'):
        return False, '摘要不能为空'
    if not data.get('content'):
        return False, '正文不能为空'
    return True, ''
