"""
database.py — SQLite 数据库操作模块

功能：建表、添加账目、查询账目、删除账目、分类统计汇总
"""
import sqlite3
import os

# 数据库文件路径（与当前文件同级目录）
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.db")

# 预设分类
CATEGORIES = ["餐饮", "交通", "购物", "娱乐", "居住", "其他"]


def _get_conn():
    """获取数据库连接（内部辅助函数）"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # 让查询结果可以用字典方式访问
    return conn


def init_db():
    """初始化数据库：创建交易记录表（如果不存在）"""
    conn = _get_conn()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            note TEXT DEFAULT ''
        )
    """)
    conn.commit()
    conn.close()


def add(amount, category, date, note):
    """添加一条交易记录"""
    conn = _get_conn()
    conn.execute(
        "INSERT INTO transactions (amount, category, date, note) VALUES (?, ?, ?, ?)",
        (amount, category, date, note)
    )
    conn.commit()
    conn.close()


def get_all(year_month=None, category=None):
    """
    查询交易记录，支持按月度和分类筛选

    参数：
        year_month: str，格式 "YYYY-MM"，为 None 时不过滤
        category: str，为 None 或 "全部" 时不过滤

    返回：list[dict]
    """
    conn = _get_conn()
    sql = "SELECT * FROM transactions WHERE 1=1"
    params = []

    if year_month:
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(year_month)

    if category and category != "全部":
        sql += " AND category = ?"
        params.append(category)

    sql += " ORDER BY date DESC, id DESC"
    rows = conn.execute(sql, params).fetchall()
    conn.close()

    # 将 Row 对象转为字典列表
    return [dict(row) for row in rows]


def delete(tid):
    """按 ID 删除记录，返回 True 表示删除成功，False 表示 ID 不存在"""
    conn = _get_conn()
    cursor = conn.execute("DELETE FROM transactions WHERE id = ?", (tid,))
    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()
    return deleted


def get_stats(year_month=None):
    """
    按分类汇总金额

    参数：
        year_month: str，格式 "YYYY-MM"，为 None 时统计全部

    返回：list[dict]，每项含 category 和 total
    """
    conn = _get_conn()
    sql = "SELECT category, SUM(amount) AS total FROM transactions WHERE 1=1"
    params = []

    if year_month:
        sql += " AND strftime('%Y-%m', date) = ?"
        params.append(year_month)

    sql += " GROUP BY category ORDER BY total DESC"
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return [dict(row) for row in rows]


def get_months():
    """
    获取数据库中有记录的月份列表（用于筛选下拉框）

    返回：list[str]，如 ["2026-06", "2026-05"]
    """
    conn = _get_conn()
    rows = conn.execute(
        "SELECT DISTINCT strftime('%Y-%m', date) AS month FROM transactions ORDER BY month DESC"
    ).fetchall()
    conn.close()
    return [row["month"] for row in rows]
