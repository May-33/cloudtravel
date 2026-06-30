"""
==================== SQLite 数据库快速查看工具 ====================
用于在命令行中查看 travel.db 里的数据，无需安装额外 GUI 工具。

用法:
  python view_db.py              # 显示所有表的记录数
  python view_db.py users        # 查看 users 表全部数据
  python view_db.py destinations # 查看 destinations 表全部数据
  python view_db.py reviews 10   # 查看 reviews 表前 10 条
"""

import sys
import os
import sqlite3

# 数据库文件路径
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'travel.db')


def get_db():
    """获取数据库连接"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def list_tables():
    """列出所有用户表及其记录数"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
    tables = [row[0] for row in cursor.fetchall()]

    print(f"\n数据库文件: {DB_PATH}")
    print("=" * 60)
    print(f"{'表名':<25} {'记录数':>10}")
    print("-" * 60)
    for table in tables:
        count = cursor.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(f"{table:<25} {count:>10}")
    print("=" * 60)
    print("\n提示: 使用 'python view_db.py <表名> [条数]' 查看具体数据")
    conn.close()


def view_table(table_name, limit=None):
    """查看指定表的数据"""
    conn = get_db()
    cursor = conn.cursor()

    # 检查表是否存在
    cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
        (table_name,)
    )
    if not cursor.fetchone():
        print(f"错误: 表 '{table_name}' 不存在")
        conn.close()
        return

    # 获取列名
    cursor.execute(f"PRAGMA table_info({table_name})")
    columns = [row[1] for row in cursor.fetchall()]

    # 查询数据
    sql = f"SELECT * FROM {table_name}"
    if limit:
        sql += f" LIMIT {limit}"
    cursor.execute(sql)
    rows = cursor.fetchall()

    print(f"\n表: {table_name}  |  共返回 {len(rows)} 条数据")
    print("=" * 100)
    print(" | ".join(columns))
    print("-" * 100)
    for row in rows:
        values = []
        for val in row:
            if val is None:
                s = "NULL"
            else:
                s = str(val)
                # 截断长文本，避免显示混乱
                if len(s) > 40:
                    s = s[:37] + "..."
            values.append(s)
        print(" | ".join(values))
    print("=" * 100)
    conn.close()


if __name__ == '__main__':
    if len(sys.argv) == 1:
        list_tables()
    elif len(sys.argv) == 2:
        view_table(sys.argv[1])
    else:
        view_table(sys.argv[1], sys.argv[2])
