"""
==================== 数据统计路由 ====================
提供数据可视化所需的统计接口
端点:
  GET /api/stats/overview    - 总览统计
  GET /api/stats/categories  - 分类分布统计
  GET /api/stats/ratings     - 评分分布统计
  GET /api/stats/reviews     - 评论趋势统计
  GET /api/stats/users       - 用户统计
"""

from flask import Blueprint, jsonify
from db import query_db

stats_bp = Blueprint('stats', __name__, url_prefix='/api/stats')


@stats_bp.route('/overview', methods=['GET'])
def overview():
    """总览统计：景点数、攻略数、用户数、评论数"""
    dest_count = query_db('SELECT COUNT(*) as cnt FROM destinations', one=True)['cnt']
    guide_count = query_db('SELECT COUNT(*) as cnt FROM guides', one=True)['cnt']
    user_count = query_db('SELECT COUNT(*) as cnt FROM users', one=True)['cnt']
    review_count = query_db('SELECT COUNT(*) as cnt FROM reviews', one=True)['cnt']
    fav_count = query_db('SELECT COUNT(*) as cnt FROM favorites', one=True)['cnt']

    return jsonify({
        'success': True,
        'data': {
            'destinations': dest_count,
            'guides': guide_count,
            'users': user_count,
            'reviews': review_count,
            'favorites': fav_count
        }
    })


@stats_bp.route('/categories', methods=['GET'])
def categories():
    """景点分类分布统计"""
    cats = query_db(
        '''SELECT category, COUNT(*) as count, AVG(rating) as avg_rating
           FROM destinations GROUP BY category ORDER BY count DESC'''
    )

    # 分类中文映射
    cat_map = {
        'history': '历史人文',
        'nature': '自然风光',
        'city': '城市地标',
        'island': '海岛度假',
        'adventure': '探险体验',
        'all': '全部',
    }

    result = []
    for c in cats:
        result.append({
            'category': c['category'],
            'name': cat_map.get(c['category'], c['category']),
            'count': c['count'],
            'avg_rating': round(c['avg_rating'], 1)
        })

    return jsonify({'success': True, 'data': result})


@stats_bp.route('/ratings', methods=['GET'])
def ratings():
    """评分分布统计"""
    rating_dist = query_db(
        '''SELECT 
           CASE 
             WHEN rating >= 4.9 THEN '4.9-5.0'
             WHEN rating >= 4.7 THEN '4.7-4.8'
             WHEN rating >= 4.5 THEN '4.5-4.6'
             WHEN rating >= 4.0 THEN '4.0-4.4'
             ELSE '4.0以下'
           END as range,
           COUNT(*) as count
           FROM destinations
           GROUP BY range ORDER BY range DESC'''
    )

    # 评论评分分布
    review_rating_dist = query_db(
        '''SELECT rating, COUNT(*) as count FROM reviews GROUP BY rating ORDER BY rating'''
    )

    return jsonify({
        'success': True,
        'data': {
            'destination_ratings': rating_dist,
            'review_ratings': review_rating_dist
        }
    })


@stats_bp.route('/reviews', methods=['GET'])
def reviews_trend():
    """评论趋势统计（按景点排名）"""
    top_reviewed = query_db(
        '''SELECT d.name, d.reviews_count, d.rating, d.category
           FROM destinations d ORDER BY d.reviews_count DESC LIMIT 10'''
    )

    recent_reviews = query_db(
        '''SELECT COUNT(*) as cnt FROM reviews 
           WHERE created_at >= date('now', '-7 days')'''
    )['cnt']

    return jsonify({
        'success': True,
        'data': {
            'top_reviewed': top_reviewed,
            'recent_week': recent_reviews
        }
    })


@stats_bp.route('/users', methods=['GET'])
def users_stats():
    """用户统计"""
    total_users = query_db('SELECT COUNT(*) as cnt FROM users', one=True)['cnt']
    admin_count = query_db('SELECT COUNT(*) as cnt FROM users WHERE role = "admin"', one=True)['cnt']
    active_tokens = query_db('SELECT COUNT(*) as cnt FROM user_tokens', one=True)['cnt']

    # 各用户评论数
    top_reviewers = query_db(
        '''SELECT u.username, COUNT(r.id) as review_count
           FROM users u LEFT JOIN reviews r ON u.id = r.user_id
           GROUP BY u.id ORDER BY review_count DESC LIMIT 5'''
    )

    return jsonify({
        'success': True,
        'data': {
            'total': total_users,
            'admins': admin_count,
            'active_sessions': active_tokens,
            'top_reviewers': top_reviewers
        }
    })


@stats_bp.route('/price-range', methods=['GET'])
def price_range():
    """价格区间分布"""
    price_data = query_db(
        '''SELECT 
           CASE
             WHEN price = 0 THEN '免费'
             WHEN price <= 30 THEN '1-30元'
             WHEN price <= 50 THEN '31-50元'
             WHEN price <= 100 THEN '51-100元'
             ELSE '100元以上'
           END as range,
           COUNT(*) as count,
           AVG(price) as avg_price
           FROM destinations GROUP BY range ORDER BY avg_price'''
    )

    return jsonify({'success': True, 'data': price_data})
