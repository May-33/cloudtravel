"""
==================== 数据库模块 ====================
使用 SQLite 作为数据存储，轻量级无需额外安装
提供数据库初始化、连接获取、表创建等功能
"""

import sqlite3
import os

# 数据库文件路径（与 backend 同目录）
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'travel.db')


def get_db():
    """获取数据库连接，设置 row_factory 为 dict 方便操作"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    # 启用外键约束
    conn.execute('PRAGMA foreign_keys = ON')
    return conn


def init_db():
    """初始化数据库，创建所有必要的表"""
    conn = get_db()
    cursor = conn.cursor()

    # ==================== 用户表 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            avatar TEXT DEFAULT '',
            role TEXT DEFAULT 'user' CHECK(role IN ('user', 'admin')),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # ==================== 景点表 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS destinations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            location TEXT NOT NULL,
            country TEXT NOT NULL DEFAULT '',
            description TEXT NOT NULL DEFAULT '',
            image TEXT NOT NULL DEFAULT '',
            price REAL DEFAULT 0,
            rating REAL DEFAULT 5.0,
            reviews_count INTEGER DEFAULT 0,
            badge TEXT DEFAULT '',
            category TEXT DEFAULT 'all',
            open_time TEXT DEFAULT '',
            best_time TEXT DEFAULT '',
            duration TEXT DEFAULT '',
            address TEXT DEFAULT '',
            tips TEXT DEFAULT '',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # ==================== 景点图库（一对多） ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS destination_images (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination_id INTEGER NOT NULL,
            image_url TEXT NOT NULL,
            FOREIGN KEY (destination_id) REFERENCES destinations(id) ON DELETE CASCADE
        )
    ''')

    # ==================== 景点标签 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS destination_tags (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination_id INTEGER NOT NULL,
            tag TEXT NOT NULL,
            FOREIGN KEY (destination_id) REFERENCES destinations(id) ON DELETE CASCADE
        )
    ''')

    # ==================== 景点亮点 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS destination_highlights (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination_id INTEGER NOT NULL,
            highlight TEXT NOT NULL,
            FOREIGN KEY (destination_id) REFERENCES destinations(id) ON DELETE CASCADE
        )
    ''')

    # ==================== 攻略表 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS guides (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            excerpt TEXT NOT NULL DEFAULT '',
            content TEXT NOT NULL DEFAULT '',
            cover_image TEXT NOT NULL DEFAULT '',
            author_id INTEGER,
            author_name TEXT DEFAULT '匿名',
            author_avatar TEXT DEFAULT '',
            views INTEGER DEFAULT 0,
            likes INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (author_id) REFERENCES users(id) ON DELETE SET NULL
        )
    ''')

    # ==================== 攻略标签 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS guide_tags (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            guide_id INTEGER NOT NULL,
            tag TEXT NOT NULL,
            FOREIGN KEY (guide_id) REFERENCES guides(id) ON DELETE CASCADE
        )
    ''')

    # ==================== 评论表 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reviews (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            username TEXT NOT NULL,
            avatar TEXT DEFAULT '',
            rating INTEGER DEFAULT 5 CHECK(rating BETWEEN 1 AND 5),
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (destination_id) REFERENCES destinations(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    # ==================== 收藏表 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS favorites (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            destination_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(user_id, destination_id),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            FOREIGN KEY (destination_id) REFERENCES destinations(id) ON DELETE CASCADE
        )
    ''')

    # ==================== 用户认证令牌 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_tokens (
            token TEXT PRIMARY KEY,
            user_id INTEGER NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    ''')

    # ==================== 订阅记录表 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT NOT NULL UNIQUE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # ==================== 联系留言表 ====================
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS contact_messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL,
            subject TEXT NOT NULL DEFAULT '',
            message TEXT NOT NULL,
            is_read INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()
    print('[DB] 数据库初始化完成')


def query_db(sql, args=(), one=False):
    """便捷查询函数，返回 dict 或 dict 列表"""
    conn = get_db()
    cursor = conn.execute(sql, args)
    rows = cursor.fetchall()
    conn.close()
    if one:
        return dict(rows[0]) if rows else None
    return [dict(r) for r in rows]


def execute_db(sql, args=()):
    """便捷执行函数，返回受影响行数"""
    conn = get_db()
    cursor = conn.execute(sql, args)
    conn.commit()
    affected = cursor.rowcount
    last_id = cursor.lastrowid
    conn.close()
    return {'affected': affected, 'last_id': last_id}
