# ClaudeFinance — Python 记账工具

## 项目简介

基于 Web 的个人记账工具，支持添加账目、按月份/分类筛选查看、按 ID 删除、分类统计图表。

## 技术栈

- **Python 3.x** — 开发语言
- **Streamlit** — Web UI 框架（无需写 HTML/CSS/JS）
- **SQLite3** — 嵌入式数据库（Python 内置，零配置）

## 项目结构

```
ClaudeFinance/
├── CLAUDE.md              # 本文件
├── app.py                 # 主入口：sidebar 导航 + 页面路由
├── database.py            # SQLite 建表与 CRUD 操作
├── pages/
│   ├── __init__.py        # 空文件，标记为 Python 包
│   ├── add.py             # 页面：添加账目表单
│   ├── view.py            # 页面：查看列表 + 筛选 + 删除
│   └── stats.py           # 页面：分类统计（柱状图 + 汇总表）
├── requirements.txt       # Python 依赖
└── data.db                # SQLite 数据库文件（自动生成，已 ignore）
```

## 如何运行

```bash
# 1. 安装依赖（仅首次）
pip3 install -r requirements.txt

# 2. 启动应用
streamlit run app.py

# 3. 浏览器打开 http://localhost:8501
```

## 数据库表结构

**transactions**（交易记录表）：

| 字段 | 类型 | 说明 |
|------|------|------|
| id | INTEGER PK | 自增主键 |
| amount | REAL | 金额 |
| category | TEXT | 分类：餐饮/交通/购物/娱乐/居住/其他 |
| date | TEXT | 日期，格式 `YYYY-MM-DD` |
| note | TEXT | 备注，可为空 |

## 编码约定

- Python 命名：变量/函数用 `snake_case`，常量用 `UPPER_CASE`
- 注释用中文，面向编程新手
- 每个 `.py` 文件顶部注明职责
- 页面模块只暴露 `show()` 函数
