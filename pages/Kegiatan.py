import streamlit as st
from utils.styles import apply_global_style

st.set_page_config(page_title="Kegiatan", page_icon="📅", layout="wide")

apply_global_style()

st.title("📅 Kegiatan & Event Calendar")
st.write("Ikuti berbagai kegiatan seru dari CIPUT Community!")
st.divider()

# Event Cards menggunakan container native
events = [
    {"emoji": "📝", "nama": "Workshop Penulisan Naskah", "tag": "Workshop", "tanggal": "17 Agustus 2024", "desc": "Belajar teknik menulis naskah film yang menarik dan profesional."},
    {"emoji": "🌟", "nama": "Premiere Film: Jejak Waktu", "tag": "Premiere", "tanggal": "21 September 2024", "desc": "Penayangan eksklusif film pendek terbaru karya anggota CIPUT."},
    {"emoji": "🏆", "nama": "Lomba Film Pendek Nasional", "tag": "Kompetisi", "tanggal": "5 Oktober 2024", "desc": "Kompetisi film pendek terbuka untuk sineas muda se-Indonesia."},
    {"emoji": "🎪", "nama": "CIPUT Film Festival 2024", "tag": "Festival", "tanggal": "15 Desember 2024", "desc": "Festival film tahunan dengan screening, diskusi, dan penghargaan."},
]

for ev in events:
    with st.container(border=True):
        col1, col2 = st.columns([3, 1])
        with col1:
            st.subheader(f"{ev['emoji']} {ev['nama']}")
            st.write(ev['desc'])
        with col2:
            st.caption(f"📅 {ev['tanggal']}")
            if ev['tag'] == "Workshop":
                st.success(ev['tag'])
            elif ev['tag'] == "Premiere":
                st.error(ev['tag'])
            elif ev['tag'] == "Kompetisi":
                st.warning(ev['tag'])
            else:
                st.info(ev['tag'])

st.markdown("---")

# Program Unggulan
st.subheader("💡 Program Unggulan CIPUT")
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.markdown("##### 🎥 Produksi Besar")
        st.write("Produksi film kolaborasi anggota dengan standar industri profesional.")
    with st.container(border=True):
        st.markdown("##### 🏆 Lomba Film Pendek")
        st.write("Wadah kompetisi bagi sineas muda untuk menunjukkan karyanya.")

with col2:
    with st.container(border=True):
        st.markdown("##### 🌟 Premiere Film")
        st.write("Penayangan eksklusif karya-karya terbaik anggota CIPUT Community.")
    with st.container(border=True):
        st.markdown("##### 🎪 Festival Film")
        st.write("Perayaan tahunan perfilman yang mempertemukan kreator dan penikmat film.")