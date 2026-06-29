"""
pages/stats.py — 分类统计页面

功能：按月份筛选，柱状图展示各分类消费金额，表格展示汇总与占比
"""
import streamlit as st
import pandas as pd
from database import get_months, get_stats


def show():
    st.title("分类统计")

    # ---- 筛选区 ----
    st.subheader("筛选条件")
    months = get_months()
    month_options = ["全部"] + months
    selected_month = st.selectbox("按月份", month_options)

    # ---- 数据查询 ----
    year_month = None if selected_month == "全部" else selected_month
    stats_data = get_stats(year_month)

    if not stats_data:
        st.info("暂无数据")
        return

    # 转为 DataFrame
    df = pd.DataFrame(stats_data)
    df.rename(columns={"category": "分类", "total": "金额合计"}, inplace=True)

    # 计算占比
    total_all = df["金额合计"].sum()
    df["占比"] = df["金额合计"].apply(lambda x: f"{x / total_all * 100:.1f}%")

    # ---- 柱状图 ----
    st.subheader("消费分布柱状图")
    chart_df = df.set_index("分类")[["金额合计"]]
    st.bar_chart(chart_df, use_container_width=True)

    # ---- 汇总表 ----
    st.subheader("分类汇总表")
    st.dataframe(df, use_container_width=True, hide_index=True)
    st.caption(f"合计：¥{total_all:.2f}")
