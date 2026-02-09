import streamlit as st

# サイドバーにタイトル
st.sidebar.title("設定メニュー")

# サイドバーに入力項目を追加
user_id = st.sidebar.text_input("ID入力")
mode = st.sidebar.selectbox("モード", ["閲覧", "編集"])

st.write(f"メイン画面：現在のモードは {mode} です。")