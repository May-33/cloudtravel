"""
==================== 文件上传路由 ====================
提供图片上传功能，支持 jpg/png/gif/webp 格式
端点:
  POST /api/upload - 上传图片文件
"""

import os
import uuid
from flask import Blueprint, request, jsonify

upload_bp = Blueprint('upload', __name__, url_prefix='/api/upload')

# 上传目录（与前端 images/ 同级，便于引用）
UPLOAD_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'images', 'uploads')

# 允许的文件类型
ALLOWED_EXTENSIONS = {'jpg', 'jpeg', 'png', 'gif', 'webp'}

# 最大文件大小（2MB）
MAX_FILE_SIZE = 2 * 1024 * 1024


def allowed_file(filename):
    """检查文件扩展名是否在允许列表中"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@upload_bp.route('', methods=['POST'])
def upload_file():
    """上传图片文件"""
    # 验证登录状态
    from auth import require_auth
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    if 'file' not in request.files:
        return jsonify({'success': False, 'message': '未选择文件'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'success': False, 'message': '文件名为空'}), 400

    if not allowed_file(file.filename):
        return jsonify({'success': False, 'message': f'仅支持 {", ".join(ALLOWED_EXTENSIONS)} 格式的图片'}), 400

    # 检查文件大小
    file.seek(0, os.SEEK_END)
    file_size = file.tell()
    file.seek(0)
    if file_size > MAX_FILE_SIZE:
        return jsonify({'success': False, 'message': '文件大小不能超过2MB'}), 400

    # 生成唯一文件名
    ext = file.filename.rsplit('.', 1)[1].lower()
    unique_name = f'{uuid.uuid4().hex[:8]}_{uuid.uuid4().hex[:4]}.{ext}'

    # 确保上传目录存在
    os.makedirs(UPLOAD_DIR, exist_ok=True)

    # 保存文件
    file_path = os.path.join(UPLOAD_DIR, unique_name)
    file.save(file_path)

    # 返回可访问的URL路径（相对于前端根目录）
    url_path = f'images/uploads/{unique_name}'

    return jsonify({
        'success': True,
        'message': '文件上传成功',
        'url': url_path,
        'filename': unique_name,
        'size': file_size
    }), 201
