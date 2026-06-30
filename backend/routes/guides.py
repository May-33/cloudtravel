"""
==================== 攻略路由 ====================
提供攻略列表、详情、增删改查、点赞等API
端点:
  GET    /api/guides             - 攻略列表（分页、筛选）
  GET    /api/guides/<id>        - 攻略详情
  POST   /api/guides             - 创建攻略（需登录）
  PUT    /api/guides/<id>        - 更新攻略（作者或管理员）
  DELETE /api/guides/<id>        - 删除攻略（作者或管理员）
  POST   /api/guides/<id>/like  - 点赞攻略（需登录）
"""

from flask import Blueprint, request, jsonify
from db import query_db, execute_db
from auth import require_auth, require_admin

guides_bp = Blueprint('guides', __name__, url_prefix='/api/guides')


@guides_bp.route('', methods=['GET'])
def list_guides():
    """获取攻略列表，支持分页、标签筛选、搜索"""
    page = int(request.args.get('page', 1))
    per_page = int(request.args.get('per_page', 6))
    tag = request.args.get('tag', 'all')
    search = request.args.get('search', '').strip()

    # 构建查询条件
    conditions = []
    params = []

    if tag != 'all':
        conditions.append('g.id IN (SELECT guide_id FROM guide_tags WHERE tag = ?)')
        params.append(tag)

    if search:
        conditions.append('(g.title LIKE ? OR g.excerpt LIKE ? OR g.author_name LIKE ?)')
        params.extend([f'%{search}%', f'%{search}%', f'%{search}%'])

    where_clause = ' AND '.join(conditions) if conditions else ''
    if where_clause:
        where_clause = 'WHERE ' + where_clause

    total = query_db(
        f'SELECT COUNT(*) as cnt FROM guides g {where_clause}',
        params, one=True
    )['cnt']

    offset = (page - 1) * per_page
    guides = query_db(
        f'SELECT g.* FROM guides g {where_clause} ORDER BY g.created_at DESC LIMIT ? OFFSET ?',
        params + [per_page, offset]
    )

    result_list = []
    for guide in guides:
        tags = query_db('SELECT tag FROM guide_tags WHERE guide_id = ?', (guide['id'],))
        result_list.append({
            'id': guide['id'],
            'title': guide['title'],
            'excerpt': guide['excerpt'],
            'image': guide['cover_image'],
            'tags': [t['tag'] for t in tags],
            'author': guide['author_name'],
            'authorAvatar': guide['author_avatar'],
            'date': guide['created_at'][:10] if guide['created_at'] else '',
            'views': guide['views'],
            'likes': guide['likes'],
            'destinationId': guide.get('destination_id') if 'destination_id' in guide else None,
        })

    return jsonify({
        'success': True,
        'data': result_list,
        'total': total,
        'page': page,
        'per_page': per_page,
        'total_pages': (total + per_page - 1) // per_page
    })


@guides_bp.route('/<int:guide_id>', methods=['GET'])
def get_guide(guide_id):
    """获取攻略详情"""
    guide = query_db('SELECT * FROM guides WHERE id = ?', (guide_id,), one=True)
    if not guide:
        return jsonify({'success': False, 'message': '攻略不存在'}), 404

    tags = query_db('SELECT tag FROM guide_tags WHERE guide_id = ?', (guide_id,))

    # 增加阅读量
    execute_db('UPDATE guides SET views = views + 1 WHERE id = ?', (guide_id,))

    result = {
        'id': guide['id'],
        'title': guide['title'],
        'excerpt': guide['excerpt'],
        'content': guide['content'],
        'image': guide['cover_image'],
        'tags': [t['tag'] for t in tags],
        'author': guide['author_name'],
        'authorAvatar': guide['author_avatar'],
        'date': guide['created_at'][:10] if guide['created_at'] else '',
        'views': guide['views'] + 1,  # 包含本次浏览
        'likes': guide['likes'],
        'destinationId': guide.get('destination_id') if 'destination_id' in guide else None,
    }

    return jsonify({'success': True, 'data': result})


@guides_bp.route('', methods=['POST'])
def create_guide():
    """创建攻略（需登录）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    data = request.get_json(silent=True) or {}

    if not data.get('title'):
        return jsonify({'success': False, 'message': '标题不能为空'}), 400

    result = execute_db(
        '''INSERT INTO guides (title, excerpt, content, cover_image, author_id, author_name, author_avatar)
           VALUES (?, ?, ?, ?, ?, ?, ?)''',
        (data['title'], data.get('excerpt', ''), data.get('content', ''),
         data.get('cover_image', ''), user['id'], user['username'],
         data.get('author_avatar', user.get('avatar', '')))
    )

    guide_id = result['last_id']

    for tag in data.get('tags', []):
        execute_db('INSERT INTO guide_tags (guide_id, tag) VALUES (?, ?)', (guide_id, tag))

    return jsonify({'success': True, 'message': '攻略创建成功', 'id': guide_id}), 201


@guides_bp.route('/<int:guide_id>', methods=['PUT'])
def update_guide(guide_id):
    """更新攻略（作者或管理员）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    guide = query_db('SELECT author_id FROM guides WHERE id = ?', (guide_id,), one=True)
    if not guide:
        return jsonify({'success': False, 'message': '攻略不存在'}), 404

    # 权限检查：作者本人或管理员
    if guide['author_id'] != user['id'] and user['role'] != 'admin':
        return jsonify({'success': False, 'message': '无权编辑此攻略'}), 403

    data = request.get_json(silent=True) or {}

    execute_db(
        '''UPDATE guides SET title=?, excerpt=?, content=?, cover_image=? WHERE id=?''',
        (data.get('title'), data.get('excerpt'), data.get('content'),
         data.get('cover_image'), guide_id)
    )

    # 重建标签
    execute_db('DELETE FROM guide_tags WHERE guide_id = ?', (guide_id,))
    for tag in data.get('tags', []):
        execute_db('INSERT INTO guide_tags (guide_id, tag) VALUES (?, ?)', (guide_id, tag))

    return jsonify({'success': True, 'message': '攻略更新成功'})


@guides_bp.route('/<int:guide_id>', methods=['DELETE'])
def delete_guide(guide_id):
    """删除攻略（作者或管理员）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    guide = query_db('SELECT author_id FROM guides WHERE id = ?', (guide_id,), one=True)
    if not guide:
        return jsonify({'success': False, 'message': '攻略不存在'}), 404

    if guide['author_id'] != user['id'] and user['role'] != 'admin':
        return jsonify({'success': False, 'message': '无权删除此攻略'}), 403

    execute_db('DELETE FROM guides WHERE id = ?', (guide_id,))
    return jsonify({'success': True, 'message': '攻略删除成功'})


@guides_bp.route('/<int:guide_id>/like', methods=['POST'])
def like_guide(guide_id):
    """点赞攻略（需登录）"""
    user, error = require_auth(request)
    if error:
        return jsonify(error[0]), error[1]

    guide = query_db('SELECT likes FROM guides WHERE id = ?', (guide_id,), one=True)
    if not guide:
        return jsonify({'success': False, 'message': '攻略不存在'}), 404

    execute_db('UPDATE guides SET likes = likes + 1 WHERE id = ?', (guide_id,))

    return jsonify({'success': True, 'likes': guide['likes'] + 1})
