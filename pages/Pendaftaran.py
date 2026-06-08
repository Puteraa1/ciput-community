import streamlit as st
import re  # Library untuk validasi teks (Regex)
from utils.styles import apply_global_style

st.set_page_config(page_title="Pendaftaran Anggota", page_icon="📝", layout="wide")

# Panggil CSS global agar sidebar tetap Navy
apply_global_style()

st.title("📝 Pendaftaran Anggota Baru")
st.write("Tertarik bergabung dengan CIPUT Community? Silakan isi formulir di bawah ini.")
st.divider()

# ==========================================
# 1. CEK NOTIFIKASI SUKSES DARI SESSION STATE
# ==========================================
if st.session_state.get("show_success", False):
    st.success("🎉 Terima kasih! Pendaftaran Anda berhasil dikirim. Kami akan menghubungi Anda segera.")
    st.balloons()
    # Setelah ditampilkan, matikan lagi agar tidak muncul terus saat halaman di-refresh
    st.session_state.show_success = False 

# ==========================================
# 2. TRIK FORM COUNTER UNTUK MERESPET FORM
# ==========================================
if "form_counter" not in st.session_state:
    st.session_state.form_counter = 0

# Gunakan counter untuk membuat ID form yang selalu baru setelah submit
form_key = f"registration_form_{st.session_state.form_counter}"

with st.form(form_key):
    st.subheader("📋 Data Diri")
    
    # Semua key widget juga ditambahkan counter agar streamlit meresetnya total
    nama_lengkap = st.text_input("👤 Nama Lengkap *", key=f"form_nama_{st.session_state.form_counter}")
    email = st.text_input("📧 Email * (contoh: nama@gmail.com)", key=f"form_email_{st.session_state.form_counter}")
    no_hp = st.text_input("📱 No. WhatsApp * (contoh: 081234567890)", key=f"form_no_hp_{st.session_state.form_counter}")
    
    col1, col2 = st.columns(2)
    with col1:
        asal_instansi = st.text_input("🏫 Asal Instansi/Sekolah/Kampus", key=f"form_asal_{st.session_state.form_counter}")
    with col2:
        usia = st.number_input("🎂 Usia", min_value=15, max_value=50, value=20, key=f"form_usia_{st.session_state.form_counter}")
    
    minat = st.multiselect("🎬 Minat di Bidang Film", 
                           ["Penulisan Naskah", "Penyutradaraan", "Kamera/Sinematografi", 
                            "Editing", "Akting", "Produksi", "Suara/Audio", "Fotografi"], 
                           key=f"form_minat_{st.session_state.form_counter}")
    
    st.subheader("💡 Motivasi")
    alasan = st.text_area("Mengapa Anda ingin bergabung dengan CIPUT Community? *", height=120, key=f"form_alasan_{st.session_state.form_counter}")
    
    st.markdown("---")
    submitted = st.form_submit_button("🚀 Kirim Pendaftaran", use_container_width=True)
    
    if submitted:
        # 1. Cek apakah kolom wajib ada yang kosong
        if not nama_lengkap or not email or not no_hp or not alasan:
            st.error("⚠️ Harap isi kolom yang bertanda bintang (*)!")
        
        # 2. Validasi Format Email
        elif not re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email):
            st.error("⚠️ Format email tidak valid! Pastikan menggunakan format yang benar (contoh: nama@gmail.com).")
        
        # 3. Validasi Nomor WhatsApp
        elif not re.match(r'^[0-9+]{10,15}$', no_hp):
            st.error("⚠️ Nomor WhatsApp tidak valid! Harus berupa angka minimal 10 digit (contoh: 081234567890).")
        
        # 4. Jika semua lolos validasi
        else:
            # Jangan taruh st.success atau st.balloons di sini, karena akan ketimpa oleh rerun
            # Simpan status sukses ke session state
            st.session_state.show_success = True
            
            # Tingkatkan counter agar saat rerun, form dibuat dengan ID yang baru (kosong kembali)
            st.session_state.form_counter += 1
            
            # Rerun halaman untuk menampilkan form kosong dan notifikasi sukses
            st.rerun()