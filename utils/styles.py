import streamlit as st

def apply_global_style():
    """Memasang CSS global agar sidebar Navy Blue di semua halaman"""
    st.markdown("""
    <style>
        :root {
            --navy: #001f3f;
        }

        /* Styling Sidebar - Berlaku untuk semua halaman */
        [data-testid="stSidebar"] {
            background-color: var(--navy) !important;
            background-image: none !important;
        }
        [data-testid="stSidebar"] * {
            color: #ffffff !important;
        }
        
        /* Fix default nav links biar tetap putih */
        [data-testid="stSidebarNav"] a, [data-testid="stSidebarNav"] span {
            color: #ffffff !important;
        }
        [data-testid="stSidebarNav"] li a:hover {
            background-color: rgba(255,255,255,0.15) !important;
        }

        /* Hilangkan garis border atas header */
        [data-testid="stHeader"] {
            background-color: transparent;
        }
    </style>
    """, unsafe_allow_html=True)