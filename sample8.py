import streamlit as st

st.title("レイアウト分割")

# 2つのカラムを作成
col1, col2 = st.columns(2)

with col1:
    st.header("左側")
    st.write("ここには画像や説明を入れます。")

with col2:
    st.header("右側")
    st.button("右側のボタン")