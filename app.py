"""
app.py — 主入口

初始化数据库，侧边栏菜单导航切换三个页面（添加、查看、统计）
"""
import streamlit as st
from database import init_db
from pages import add, view, stats


def main():
    # 页面配置
    st.set_page_config(
        page_title="个人记账本",
        page_icon="💰",
        layout="wide"
    )

    # 初始化数据库（仅首次建表）
    init_db()

    # 初始化当前页面
    if "page" not in st.session_state:
        st.session_state.page = "添加账目"

    # ---- 侧边栏菜单 ----
    st.sidebar.title("💰 个人记账本")
    st.sidebar.divider()

    # 菜单项：选中项高亮为 primary，其余为 secondary
    menu_items = ["添加账目", "查看账目", "分类统计"]
    for item in menu_items:
        if item == st.session_state.page:
            st.sidebar.button(item, key=item, use_container_width=True, type="primary")
        else:
            if st.sidebar.button(item, key=item, use_container_width=True):
                st.session_state.page = item
                st.rerun()

    # ---- 路由到对应页面 ----
    page = st.session_state.page
    if page == "添加账目":
        add.show()
    elif page == "查看账目":
        view.show()
    elif page == "分类统计":
        stats.show()


if __name__ == "__main__":
    main()
