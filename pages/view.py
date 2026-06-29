"""
pages/view.py — 查看账目页面

功能：按月份和分类筛选数据、表格展示、按 ID 删除账目
"""
import streamlit as st
import pandas as pd
from database import CATEGORIES, get_all, get_months, delete


def show():
    st.title("查看账目")

    # ---- 筛选区 ----
    st.subheader("筛选条件")
    col1, col2 = st.columns(2)
    with col1:
        months = get_months()
        month_options = ["全部"] + months
        selected_month = st.selectbox("按月份", month_options, help="选择月份可查看该月账目")
    with col2:
        cat_options = ["全部"] + CATEGORIES
        selected_category = st.selectbox("按分类", cat_options)

    # ---- 数据查询 ----
    year_month = None if selected_month == "全部" else selected_month
    category = None if selected_category == "全部" else selected_category
    records = get_all(year_month, category)

    # ---- 表格展示 ----
    if records:
        df = pd.DataFrame(records)
        # 格式化金额列，保留两位小数
        df["amount"] = df["amount"].apply(lambda x: f"¥{x:.2f}")
        # 重命名列名为中文
        df.rename(columns={
            "id": "ID",
            "amount": "金额",
            "category": "分类",
            "date": "日期",
            "note": "备注"
        }, inplace=True)
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("暂无记录，请先添加账目。")

    # ---- 删除区 ----
    st.divider()
    with st.expander("删除账目", expanded=False):
        st.caption("输入要删除的账目 ID，确认后删除。")
        delete_id = st.number_input("账目 ID", min_value=1, step=1)
        col_confirm, col_space = st.columns([1, 3])
        with col_confirm:
            confirm = st.checkbox("确认删除", key="confirm_delete")

        if confirm and st.button("删除", type="primary"):
            success = delete(delete_id)
            if success:
                st.success(f"已删除 ID={delete_id}")
                st.rerun()
            else:
                st.error(f"ID={delete_id} 不存在")
