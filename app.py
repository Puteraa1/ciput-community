import streamlit as st
from utils.chatbot_engine import get_llm_response
from utils.styles import apply_global_style

# Page Config
st.set_page_config(
    page_title="CIPUT Community - Chatbot",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)
apply_global_style()

st.markdown("""

""", unsafe_allow_html=True)

# ==================== SIDEBAR ====================
with st.sidebar:
    # Logo dan Navigasi Bawaan Streamlit akan otomatis muncul di atas
    
    st.image("CP.png", width=80)
    st.markdown("## CIPUT Community")
    st.caption("Cinema Independent Putra")
    st.divider()
    
    # Informasi Kontak di bawah navigasi
    st.markdown("#### 📞 Kontak Kami")
    st.markdown("""
    📸 IG: [@ciputcinema](https://instagram.com/ciputcinema)  
    🎵 TikTok: [@ciputcinemaa](https://tiktok.com/@ciputcinemaa)  
    📧 ciputcinema@gmail.com
    """)

# ==================== MAIN CONTENT ====================
st.title("🎬 CIPUT Community Bot")
st.caption("Halo! Saya asisten virtual CIPUT. Tanyakan apa saja seputar komunitas kami.")

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "history_engine" not in st.session_state:
    st.session_state.history_engine = []

# Welcome card (hanya muncul jika belum ada chat)
if len(st.session_state.messages) == 0:
    with st.container(border=True):
        st.markdown("##### 👋 Selamat Datang!")
        st.write("Anda bisa bertanya tentang CIPUT Community, cara bergabung, kegiatan, atau struktur organisasi.")
        
        # Quick question buttons menggunakan columns agar sejajar
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("🎯 Apa itu CIPUT?", use_container_width=True):
                st.session_state.quick_q = "Apa itu CIPUT Community?"
        with col2:
            if st.button("📝 Cara bergabung?", use_container_width=True):
                st.session_state.quick_q = "Bagaimana cara mendaftar menjadi anggota?"
        with col3:
            if st.button("📅 Kegiatan apa saja?", use_container_width=True):
                st.session_state.quick_q = "Kegiatan apa saja yang diselenggarakan?"

# Display chat history (Menggunakan native chat component)
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle quick question from button
if "quick_q" in st.session_state:
    prompt = st.session_state.quick_q
    del st.session_state.quick_q
    
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
        
    with st.chat_message("assistant"):
        response = get_llm_response(prompt, st.session_state.history_engine)
        st.markdown(response)
        
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.session_state.history_engine.append({"user": prompt, "assistant": response})
    st.rerun()

# Handle regular chat input
if prompt := st.chat_input("Ketik pertanyaanmu di sini..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Berfikir..."):
            response = get_llm_response(prompt, st.session_state.history_engine)
        st.markdown(response)
    
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.session_state.history_engine.append({"user": prompt, "assistant": response})