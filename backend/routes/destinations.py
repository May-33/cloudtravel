"""
==================== 景点路由 ====================
提供景点列表、详情、增删改查等API
端点:
  GET  /api/destinations          - 景点列表（分页、筛选、搜索）
  GET  /api/destinations/<id>     - 景点详情
  POST /api/destinations          - 创建景点（管理员）
  PUT  /api/destinations/<id>     - 更新景点（管理员）
  DELETE /api/destinations/<id>   - 删除景点（管理员）
"""

from flask import Blueprint, request, jsonify
from db import query_db, execute_db
from auth import require_auth, require_admin
from validators import validate_destination

dest_bp = Blueprint('destinations', __name__, url_prefix='/api/destinations')


def _build_destination_detail(dest_row):
    """将景点基础数据扩展为完整详情（含图库、标签、亮点）"""
    dest_id = dest_row['id']
    images = query_db('SELECT image_url FROM destination_images WHERE destination_id = ?', (dest_id,))
    tags = query_db('SELECT tag FROM destination_tags WHERE destination_id = ?', (dest_id,))
    highlights = query_db('SELECT highlight FROM destination_highlights WHERE destination_id = ?', (dest_id,))

    return {
        **dest_row,
        'gallery': [img['image_url'] for img in images],
        'tags': [t['tag'] for t in tags],
        'highlights': [h['highlight'] for h in highlights],
    }


@dest_bp.route('', methods=['GET'])
def list_destinations():
    """获取景点列表，支持分页、分类筛选、关键词搜索"""
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 6))
    category = request.args.get('category', 'all')
    search = request.args.get('search', '').strip()

    # 构建查询条件
    conditions = []
    params = []

    if category != 'all':
        conditions.append('category = ?')
        params.append(category)

    if search:
        conditions.append('(name LIKE ? OR location LIKE ? OR description LIKE ? OR country LIKE ?)')
        params.extend([f'%{search}%', f'%{search}%', f'%{search}%', f'%{search}%'])

    where_clause = ' AND '.join(conditions) if conditions else ''
    if where_clause:
        where_clause = 'WHERE ' + where_clause

    # 总数查询
    total = query_db(
        f'SELECT COUNT(*) as cnt FROM destinations {where_clause}',
        params, one=True
    )['cnt']

    # 分页查询
    offset = (page - 1) * per_page
    destinations = query_db(
        f'SELECT * FROM destinations {where_clause} ORDER BY rating DESC, id ASC LIMIT ? OFFSET ?',
        params + [per_page, offset]
    )

    # 附加标签信息
    result_list = []
    for dest in destinations:
        tags = query_db('SELECT tag FROM destination_tags WHERE destination_id = ?', (dest['id'],))
        result_list.append({
            'id': dest['id'],
            'name': dest['name'],
            'location': dest['location'],
            'country': dest['country'],
            'category': dest['category'],
            'tags': [t['tag'] for t in tags],
            'image': dest['image'],
            'rating': dest['rating'],
            'reviews': dest['reviews_count'],
            'desc': dest['description'],
            'price': dest['price'],
            'badge': dest['badge'],
        })

    return jsonify({
        'success': True,
        'data': result_list,
        'total': total,
        'page': page,
        'per_page': per_page,
        'total_pages': (total + per_page - 1) // per_page
    })


@dest_bp.route('/<int:dest_id>', methods=['GET'])
def get_destination(dest_id):
    """获取景点详情"""
    dest = query_db('SELECT * FROM destinations WHERE id = ?', (dest_id,), one=True)
    if not dest:
        return jsonify({'success': False, 'message': '景点不存在'}), 404

    detail = _build_destination_detail(dest)
    return jsonify({'success': True, 'data': detail})


@dest_bp.route('', methods=['POST'])
def create_destination():
    """创建景点（管理员权限）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]
    admin_error = require_admin(user)
    if admin_error:
        return jsonify(admin_error[0]), admin_error[1]

    data = request.get_json(silent=True) or {}

    # 验证
    is_valid, error_msg = validate_destination(data)
    if not is_valid:
        return jsonify({'success': False, 'message': error_msg}), 400

    # 插入景点
    result = execute_db(
        '''INSERT INTO destinations (name, location, country, description, image, price, rating, badge, category,
           open_time, best_time, duration, address, tips)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
        (data['name'], data['location'], data.get('country', ''), data['description'],
         data['image'], data.get('price', 0), data.get('rating', 5.0), data.get('badge', ''),
         data.get('category', 'all'), data.get('open_time', ''), data.get('best_time', ''),
         data.get('duration', ''), data.get('address', ''), data.get('tips', ''))
    )

    dest_id = result['last_id']

    # 插入标签
    for tag in data.get('tags', []):
        execute_db('INSERT INTO destination_tags (destination_id, tag) VALUES (?, ?)', (dest_id, tag))

    # 插入图库
    for img in data.get('gallery', []):
        execute_db('INSERT INTO destination_images (destination_id, image_url) VALUES (?, ?)', (dest_id, img))

    # 插入亮点
    for hl in data.get('highlights', []):
        execute_db('INSERT INTO destination_highlights (destination_id, highlight) VALUES (?, ?)', (dest_id, hl))

    dest = query_db('SELECT * FROM destinations WHERE id = ?', (dest_id,), one=True)
    detail = _build_destination_detail(dest)

    return jsonify({'success': True, 'message': '景点创建成功', 'data': detail}), 201


@dest_bp.route('/<int:dest_id>', methods=['PUT'])
def update_destination(dest_id):
    """更新景点（管理员权限）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]
    admin_error = require_admin(user)
    if admin_error:
        return jsonify(admin_error[0]), admin_error[1]

    dest = query_db('SELECT id FROM destinations WHERE id = ?', (dest_id,), one=True)
    if not dest:
        return jsonify({'success': False, 'message': '景点不存在'}), 404

    data = request.get_json(silent=True) or {}

    # 更新景点主表
    execute_db(
        '''UPDATE destinations SET
           name=?, location=?, country=?, description=?, image=?, price=?, rating=?, badge=?, category=?,
           open_time=?, best_time=?, duration=?, address=?, tips=?
           WHERE id=?''',
        (data.get('name'), data.get('location'), data.get('country'), data.get('description'),
         data.get('image'), data.get('price', 0), data.get('rating', 5.0), data.get('badge', ''),
         data.get('category', 'all'), data.get('open_time', ''), data.get('best_time', ''),
         data.get('duration', ''), data.get('address', ''), data.get('tips', ''), dest_id)
    )

    # 重建标签
    execute_db('DELETE FROM destination_tags WHERE destination_id = ?', (dest_id,))
    for tag in data.get('tags', []):
        execute_db('INSERT INTO destination_tags (destination_id, tag) VALUES (?, ?)', (dest_id, tag))

    # 重建图库
    execute_db('DELETE FROM destination_images WHERE destination_id = ?', (dest_id,))
    for img in data.get('gallery', []):
        execute_db('INSERT INTO destination_images (destination_id, image_url) VALUES (?, ?)', (dest_id, img))

    # 重建亮点
    execute_db('DELETE FROM destination_highlights WHERE destination_id = ?', (dest_id,))
    for hl in data.get('highlights', []):
        execute_db('INSERT INTO destination_highlights (destination_id, highlight) VALUES (?, ?)', (dest_id, hl))

    updated = query_db('SELECT * FROM destinations WHERE id = ?', (dest_id,), one=True)
    detail = _build_destination_detail(updated)

    return jsonify({'success': True, 'message': '景点更新成功', 'data': detail})


@dest_bp.route('/<int:dest_id>', methods=['DELETE'])
def delete_destination(dest_id):
    """删除景点（管理员权限）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]
    admin_error = require_admin(user)
    if admin_error:
        return jsonify(admin_error[0]), admin_error[1]

    dest = query_db('SELECT id FROM destinations WHERE id = ?', (dest_id,), one=True)
    if not dest:
        return jsonify({'success': False, 'message': '景点不存在'}), 404

    execute_db('DELETE FROM destinations WHERE id = ?', (dest_id,))
    return jsonify({'success': True, 'message': '景点删除成功'})


@dest_bp.route('/categories', methods=['GET'])
def get_categories():
    """获取所有景点分类"""
    cats = query_db('SELECT DISTINCT category FROM destinations ORDER BY category')
    return jsonify({
        'success': True,
        'data': [c['category'] for c in cats if c['category']]
    })
