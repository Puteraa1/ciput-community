import streamlit as st
from utils.styles import apply_global_style

st.set_page_config(page_title="Tentang Kami", page_icon="🎥", layout="wide")

apply_global_style()

st.title("🎥 Tentang CIPUT Community")
st.divider()

# Sejarah
with st.container(border=True):
    st.subheader("📖 Sejarah Singkat")
    st.write("CIPUT Community didirikan sebagai wadah bagi para pecinta sinematografi dan perfilman untuk mengembangkan kreativitas, keterampilan, serta pengalaman di bidang audiovisual. Berawal dari komunitas kecil yang memiliki minat yang sama terhadap dunia film, CIPUT Community berkembang menjadi organisasi yang aktif menyelenggarakan pelatihan, produksi karya film, diskusi, dan berbagai kegiatan kreatif lainnya. Hingga saat ini, organisasi terus berupaya menjadi ruang kolaborasi yang mendukung lahirnya karya-karya film yang berkualitas, inovatif, dan bermanfaat bagi masyarakat.")

st.markdown("---")

# Visi & Misi berdampingan
col1, col2 = st.columns(2)

with col1:
    with st.container(border=True):
        st.subheader("🎯 Visi")
        st.info("Menjadi organisasi perfilman yang kreatif, inovatif, dan profesional dalam mengembangkan talenta serta menghasilkan karya film yang berkualitas, inspiratif, dan berdampak positif bagi masyarakat.")

with col2:
    with st.container(border=True):
        st.subheader("🚀 Misi")
        misi_list = [
            "Mengembangkan kemampuan anggota dalam bidang sinematografi, penyutradaraan, penulisan naskah, dll.",
            "Menjadi wadah bagi anggota untuk berkreasi, berkolaborasi, dan berekspresi.",
            "Menyelenggarakan pelatihan, workshop, diskusi, dan kegiatan edukatif.",
            "Menghasilkan karya film yang kreatif, berkualitas, dan bernilai edukatif/sosial.",
            "Membangun jaringan kerja sama dengan komunitas dan pelaku industri kreatif.",
            "Mendorong partisipasi anggota dalam festival dan kompetisi.",
            "Menumbuhkan sikap profesional, disiplin, dan bertanggung jawab."
        ]
        for i, m in enumerate(misi_list, 1):
            st.markdown(f"**{i}.** {m}")

st.markdown("---")

# Struktur Organisasi
st.subheader("🏢 Struktur Organisasi")

col_pimpinan1, col_pimpinan2, col_pimpinan3 = st.columns(3)
with col_pimpinan1:
    st.button("👤 Ketua", disabled=True, use_container_width=True)
with col_pimpinan2:
    st.button("📝 Sekretaris", disabled=True, use_container_width=True)
with col_pimpinan3:
    st.button("💰 Bendahara", disabled=True, use_container_width=True)

st.markdown("") # Spacer

col_d1, col_d2, col_d3, col_d4, col_d5 = st.columns(5)
with col_d1:
    st.info("📢 Humas")
with col_d2:
    st.info("👥 SDM")
with col_d3:
    st.info("🎬 Produksi")
with col_d4:
    st.info("🎥 Screening")
with col_d5:
    st.info("🎨 Media Kreatif")