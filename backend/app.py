"""
==================== 云游天下 - Flask 主应用 ====================
旅游网站后端服务，提供REST API支持前后端数据交互

启动方式:
  python app.py

API端点汇总:
  认证:   /api/auth/register, /api/auth/login, /api/auth/logout, /api/auth/me
  景点:   /api/destinations (列表/创建), /api/destinations/<id> (详情/更新/删除)
  攻略:   /api/guides (列表/创建), /api/guides/<id> (详情/更新/删除/点赞)
  评论:   /api/destinations/<id>/reviews, /api/reviews/<id>
  收藏:   /api/favorites, /api/favorites/<dest_id>, /api/favorites/check/<dest_id>
  上传:   /api/upload
  统计:   /api/stats/overview, /api/stats/categories, /api/stats/ratings, /api/stats/reviews, /api/stats/users
  其他:   /api/subscribe, /api/contact
"""

import os
import sys

from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS

# 确保能导入同目录模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from db import init_db
from routes.auth import auth_bp
from routes.destinations import dest_bp
from routes.guides import guides_bp
from routes.reviews import reviews_bp
from routes.favorites import fav_bp
from routes.upload import upload_bp
from routes.stats import stats_bp
from routes.misc import misc_bp


def create_app():
    """创建并配置 Flask 应用"""
    app = Flask(__name__)

    # 配置密钥（用于 session 等，虽然本项目主要用 token 认证）
    # 优先使用环境变量，本地开发可用默认值
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'cloudtravel-secret-key-2026')

    # 允许跨域请求（前端在不同端口/域访问后端API）
    CORS(app, resources={
        r'/api/*': {
            'origins': '*',
            'methods': ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS'],
            'allow_headers': ['Content-Type', 'Authorization']
        }
    })

    # 初始化数据库
    init_db()

    # 注册所有路由蓝图
    app.register_blueprint(auth_bp)
    app.register_blueprint(dest_bp)
    app.register_blueprint(guides_bp)
    app.register_blueprint(reviews_bp)
    app.register_blueprint(fav_bp)
    app.register_blueprint(upload_bp)
    app.register_blueprint(stats_bp)
    app.register_blueprint(misc_bp)

    # ==================== 静态文件服务 ====================
    # 将前端静态文件也通过 Flask 提供访问（可选，便于一键部署）
    frontend_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    @app.route('/')
    def serve_index():
        return send_from_directory(frontend_dir, 'index.html')

    @app.route('/<path:path>')
    def serve_static(path):
        # 优先查找前端静态文件
        file_path = os.path.join(frontend_dir, path)
        if os.path.isfile(file_path):
            return send_from_directory(frontend_dir, path)
        return jsonify({'success': False, 'message': '文件不存在'}), 404

    # ==================== 错误处理 ====================
    @app.errorhandler(404)
    def not_found(e):
        return jsonify({'success': False, 'message': '请求的资源不存在'}), 404

    @app.errorhandler(500)
    def server_error(e):
        return jsonify({'success': False, 'message': '服务器内部错误'}), 500

    @app.errorhandler(400)
    def bad_request(e):
        return jsonify({'success': False, 'message': '请求参数错误'}), 400

    return app


# ==================== 启动入口 ====================
if __name__ == '__main__':
    app = create_app()

    # 检查是否需要初始化种子数据
    from db import query_db
    dest_count = query_db('SELECT COUNT(*) as cnt FROM destinations', one=True)['cnt']
    if dest_count == 0:
        print('[APP] 数据库为空，正在初始化种子数据...')
        from seed import seed_data
        seed_data()
        print('[APP] 种子数据初始化完成')

    print('[APP] 云游天下后端服务启动中...')
    print('[APP] API地址: http://localhost:5000/api/')
    print('[APP] 前端地址: http://localhost:5000/')

    # 启动 Flask 服务
    # Render 等平台通过 PORT 环境变量指定端口
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
