"""
==================== 评论路由 ====================
提供景点评论的增删查功能
端点:
  GET    /api/destinations/<id>/reviews  - 获取景点评论列表
  POST   /api/destinations/<id>/reviews  - 发表评论（需登录）
  DELETE /api/reviews/<id>               - 删除评论（作者或管理员）
"""

from flask import Blueprint, request, jsonify
from db import query_db, execute_db
from auth import require_auth, require_admin
from validators import validate_review

reviews_bp = Blueprint('reviews', __name__, url_prefix='/api')


@reviews_bp.route('/destinations/<int:dest_id>/reviews', methods=['GET'])
def list_reviews(dest_id):
    """获取景点评论列表（分页）"""
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 10))

    total = query_db(
        'SELECT COUNT(*) as cnt FROM reviews WHERE destination_id = ?',
        (dest_id,), one=True
    )['cnt']

    offset = (page - 1) * per_page
    reviews = query_db(
        '''SELECT r.id, r.destination_id, r.user_id, r.username, r.avatar,
           r.rating, r.content, r.created_at
           FROM reviews r WHERE r.destination_id = ?
           ORDER BY r.created_at DESC LIMIT ? OFFSET ?''',
        (dest_id, per_page, offset)
    )

    return jsonify({
        'success': True,
        'data': reviews,
        'total': total,
        'page': page,
        'per_page': per_page
    })


@reviews_bp.route('/destinations/<int:dest_id>/reviews', methods=['POST'])
def create_review(dest_id):
    """发表评论（需登录）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    # 检查景点是否存在
    dest = query_db('SELECT id FROM destinations WHERE id = ?', (dest_id,), one=True)
    if not dest:
        return jsonify({'success': False, 'message': '景点不存在'}), 404

    data = request.get_json(silent=True) or {}
    content = data.get('content', '').strip()
    rating = data.get('rating', 5)

    # 后端验证
    is_valid, error_msg = validate_review(content, rating)
    if not is_valid:
        return jsonify({'success': False, 'message': error_msg}), 400

    result = execute_db(
        '''INSERT INTO reviews (destination_id, user_id, username, avatar, rating, content)
           VALUES (?, ?, ?, ?, ?, ?)''',
        (dest_id, user['id'], user['username'], user.get('avatar', ''), int(rating), content)
    )

    # 更新景点评论数
    execute_db(
        'UPDATE destinations SET reviews_count = reviews_count + 1 WHERE id = ?',
        (dest_id,)
    )

    return jsonify({
        'success': True,
        'message': '评论发表成功',
        'data': {
            'id': result['last_id'],
            'destination_id': dest_id,
            'user_id': user['id'],
            'username': user['username'],
            'avatar': user.get('avatar', ''),
            'rating': int(rating),
            'content': content,
            'created_at': query_db('SELECT created_at FROM reviews WHERE id = ?', (result['last_id'],), one=True)['created_at']
        }
    }), 201


@reviews_bp.route('/reviews/<int:review_id>', methods=['DELETE'])
def delete_review(review_id):
    """删除评论（作者本人或管理员）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    review = query_db('SELECT user_id, destination_id FROM reviews WHERE id = ?', (review_id,), one=True)
    if not review:
        return jsonify({'success': False, 'message': '评论不存在'}), 404

    # 权限检查
    if review['user_id'] != user['id'] and user['role'] != 'admin':
        return jsonify({'success': False, 'message': '无权删除此评论'}), 403

    execute_db('DELETE FROM reviews WHERE id = ?', (review_id,))
    # 更新景点评论数
    execute_db(
        'UPDATE destinations SET reviews_count = reviews_count - 1 WHERE id = ? AND reviews_count > 0',
        (review['destination_id'],)
    )

    return jsonify({'success': True, 'message': '评论删除成功'})


@reviews_bp.route('/reviews', methods=['GET'])
@require_auth
def list_all_reviews():
    """获取全部评论（管理员专用，分页）"""
    user = request.current_user
    if user['role'] != 'admin':
        return jsonify({'success': False, 'message': '需要管理员权限'}), 403

    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 20))

    total = query_db('SELECT COUNT(*) as cnt FROM reviews', (), one=True)['cnt']

    offset = (page - 1) * per_page
    reviews = query_db(
        '''SELECT r.id, r.destination_id, r.user_id, r.username, r.avatar,
              r.rating, r.content, r.created_at,
              d.name as dest_name
           FROM reviews r
           LEFT JOIN destinations d ON r.destination_id = d.id
           ORDER BY r.created_at DESC LIMIT ? OFFSET ?''',
        (per_page, offset)
    )

    return jsonify({
        'success': True,
        'data': reviews,
        'total': total,
        'page': page,
        'per_page': per_page
    })
