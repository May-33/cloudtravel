"""
==================== 收藏路由 ====================
提供景点收藏的增删查功能
端点:
  GET    /api/favorites               - 获取用户收藏列表
  POST   /api/favorites/<dest_id>     - 添加收藏（需登录）
  DELETE /api/favorites/<dest_id>     - 取消收藏（需登录）
  GET    /api/favorites/check/<dest_id> - 检查是否已收藏
"""

from flask import Blueprint, request, jsonify
from db import query_db, execute_db
from auth import require_auth

fav_bp = Blueprint('favorites', __name__, url_prefix='/api/favorites')


@fav_bp.route('', methods=['GET'])
def list_favorites():
    """获取当前用户的收藏列表"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    favorites = query_db(
        '''SELECT d.id, d.name, d.location, d.image, d.rating, d.price, d.badge, d.category,
           f.created_at as fav_date
           FROM favorites f
           JOIN destinations d ON f.destination_id = d.id
           WHERE f.user_id = ?
           ORDER BY f.created_at DESC''',
        (user['id'],)
    )

    # 附加标签
    result = []
    for fav in favorites:
        tags = query_db('SELECT tag FROM destination_tags WHERE destination_id = ?', (fav['id'],))
        result.append({
            'id': fav['id'],
            'name': fav['name'],
            'location': fav['location'],
            'image': fav['image'],
            'rating': fav['rating'],
            'price': fav['price'],
            'badge': fav['badge'],
            'category': fav['category'],
            'tags': [t['tag'] for t in tags],
            'desc': fav.get('description', ''),
            'favDate': fav['fav_date']
        })

    return jsonify({'success': True, 'data': result})


@fav_bp.route('/<int:dest_id>', methods=['POST'])
def add_favorite(dest_id):
    """添加收藏"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    dest = query_db('SELECT id FROM destinations WHERE id = ?', (dest_id,), one=True)
    if not dest:
        return jsonify({'success': False, 'message': '景点不存在'}), 404

    # 检查是否已收藏
    existing = query_db(
        'SELECT id FROM favorites WHERE user_id = ? AND destination_id = ?',
        (user['id'], dest_id), one=True
    )
    if existing:
        return jsonify({'success': False, 'message': '已经收藏过了'}), 409

    execute_db(
        'INSERT INTO favorites (user_id, destination_id) VALUES (?, ?)',
        (user['id'], dest_id)
    )

    return jsonify({'success': True, 'message': '收藏成功'})


@fav_bp.route('/<int:dest_id>', methods=['DELETE'])
def remove_favorite(dest_id):
    """取消收藏"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    existing = query_db(
        'SELECT id FROM favorites WHERE user_id = ? AND destination_id = ?',
        (user['id'], dest_id), one=True
    )
    if not existing:
        return jsonify({'success': False, 'message': '未收藏此景点'}), 404

    execute_db('DELETE FROM favorites WHERE user_id = ? AND destination_id = ?', (user['id'], dest_id))

    return jsonify({'success': True, 'message': '取消收藏成功'})


@fav_bp.route('/check/<int:dest_id>', methods=['GET'])
def check_favorite(dest_id):
    """检查景点是否已被当前用户收藏"""
    user, error = require_auth(request)
    if error:
        # 未登录也返回，只是 is_favorited 为 false
        return jsonify({'success': True, 'is_favorited': False})

    existing = query_db(
        'SELECT id FROM favorites WHERE user_id = ? AND destination_id = ?',
        (user['id'], dest_id), one=True
    )

    return jsonify({'success': True, 'is_favorited': existing is not None})
