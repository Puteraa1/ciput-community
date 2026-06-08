import streamlit as st
from utils.knowledge_base import FAQ_DATA
from utils.styles import apply_global_style

st.set_page_config(page_title="FAQ", page_icon="❓", layout="wide")

apply_global_style()

st.title("❓ Pertanyaan yang Sering Diajukan (FAQ)")
st.write("Temukan jawaban untuk pertanyaan umum seputar CIPUT Community.")
st.divider()

for faq in FAQ_DATA:
    with st.expander(faq['question']):
        st.write(faq["answer"])

st.markdown("---")
st.markdown("##### Masih punya pertanyaan? 😊")
if st.button("💬 Tanyakan di Chatbot", use_container_width=True):
    st.switch_page("app.py")