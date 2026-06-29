"""
pages/add.py — 添加账目页面

展示表单，用户填写金额、分类、日期、备注后提交写入数据库
"""
import streamlit as st
from database import CATEGORIES, add


def show():
    st.title("添加账目")
    st.markdown("填写以下信息，记录一笔新账目。")

    # 使用 st.form 让表单可以整体提交，防止每次修改都重新运行
    with st.form("add_form", clear_on_submit=True):
        amount = st.number_input(
            "金额（元）",
            min_value=0.01,
            max_value=999999.99,
            step=0.01,
            format="%.2f",
            help="输入正整数或小数，如 39.90"
        )
        category = st.selectbox("分类", CATEGORIES)
        date = st.date_input("日期")
        note = st.text_input("备注", placeholder="例如：午餐、地铁充值…")

        submitted = st.form_submit_button("提交")

        if submitted:
            if amount <= 0:
                st.error("金额必须大于 0")
            else:
                add(amount, category, str(date), note)
                st.success(f"已记录：¥{amount:.2f} | {category} | {date}")
                st.rerun()  # 触发表单清空
