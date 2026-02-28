import streamlit as st
import json

st.set_page_config(page_title="News Dashboard", layout="wide")

st.title("📰 News Dashboard")

with open("news.json", "r", encoding="utf-8") as f:
    data = json.load(f)


for item in data:

    title = item.get("title", "No title")
    author = item.get("author", "Unknown")
    date = item.get("date", "")

    st.markdown(
        f"""
        <div style="
            border-radius:12px;
            padding:20px;
            margin-bottom:20px;
            background:#ffffff;
            box-shadow:0 2px 8px rgba(0,0,0,0.2);
            color:black;
        ">
            <h3 style="color:black;">{title}</h3>
            <p style="color:black;"><b>Author:</b> {author}</p>
            <p style="color:black;"><b>Date:</b> {date}</p>
        </div>
        """,
        unsafe_allow_html=True
    )