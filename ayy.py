import streamlit as st

# 读取本地html文件
with open("index.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# 渲染网页
st.components.v1.html(html_content, height=8000, scrolling=True)
