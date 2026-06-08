import re
from utils.knowledge_base import FAQ_DATA, CIPUT_CONTEXT

class CIPUT_DFA_Chatbot:
    def __init__(self):
        # ==========================================
        # 1. DEFINISI FORMAL DFA: (Q, Σ, δ, q0, F)
        # ==========================================
        
        # Q (States): Kondisi/topik percakapan
        self.states = ['q0', 'q_org', 'q_member', 'q_event', 'q_contact', 'q_struct', 'q_fallback']
        
        # q0 (Start State)
        self.initial_state = 'q0'
        
        # Σ (Alphabet/Keyword mapping) -> Memetakan kata ke simbol transisi
        self.keyword_map = {
            'i_org': ['ciput', 'organisasi', 'visi', 'misi', 'sejarah', 'apa', 'itu', 'tentang', 'komunitas', 'apa itu'],
            'i_member': ['daftar', 'gabung', 'anggota', 'biaya', 'syarat', 'bergabung', 'pengalaman', 'pemula', 'cara'],
            'i_event': ['kegiatan', 'acara', 'event', 'festival', 'workshop', 'lomba', 'produksi', 'premiere', 'film', 'pelatihan'],
            'i_contact': ['kontak', 'hubungi', 'ig', 'tiktok', 'email', 'instagram', 'media', 'sosial', 'wa', 'whatsapp'],
            'i_struct': ['struktur', 'ketua', 'divisi', 'pengurus', 'sekretaris', 'bendahara', 'humas', 'sdm', 'kreator'],
            'i_greet': ['halo', 'hai', 'hello', 'hi', 'selamat', 'pagi', 'siang', 'sore', 'malam', 'assalamualaikum'],
            'i_thanks': ['terima', 'kasih', 'makasih', 'thanks', 'thx', 'ty'],
            'i_other': [] # Default jika tidak ada keyword yang cocok
        }

        # δ (Transition Function): Tabel transisi state
        # Format: delta[current_state][input_symbol] = next_state
        self.delta = {
            'q0': {
                'i_org': 'q_org', 'i_member': 'q_member', 'i_event': 'q_event',
                'i_contact': 'q_contact', 'i_struct': 'q_struct', 'i_greet': 'q0',
                'i_thanks': 'q0', 'i_other': 'q0'
            },
            # Jika sudah di state tertentu, dan membaca keyword lain, state bisa bergeser
            # Ini memungkinkan DFA memproses kalimat seperti "Bagaimana cara daftar kegiatan?"
            # Akan berakhir di state terakhir yang dikenali.
            'q_org': {
                'i_org': 'q_org', 'i_member': 'q_member', 'i_event': 'q_event',
                'i_contact': 'q_contact', 'i_struct': 'q_struct', 'i_greet': 'q_org',
                'i_thanks': 'q_org', 'i_other': 'q_org'
            },
            'q_member': {
                'i_org': 'q_org', 'i_member': 'q_member', 'i_event': 'q_event',
                'i_contact': 'q_contact', 'i_struct': 'q_struct', 'i_greet': 'q_member',
                'i_thanks': 'q_member', 'i_other': 'q_member'
            },
            'q_event': {
                'i_org': 'q_org', 'i_member': 'q_member', 'i_event': 'q_event',
                'i_contact': 'q_contact', 'i_struct': 'q_struct', 'i_greet': 'q_event',
                'i_thanks': 'q_event', 'i_other': 'q_event'
            },
            'q_contact': {
                'i_org': 'q_org', 'i_member': 'q_member', 'i_event': 'q_event',
                'i_contact': 'q_contact', 'i_struct': 'q_struct', 'i_greet': 'q_contact',
                'i_thanks': 'q_contact', 'i_other': 'q_contact'
            },
            'q_struct': {
                'i_org': 'q_org', 'i_member': 'q_member', 'i_event': 'q_event',
                'i_contact': 'q_contact', 'i_struct': 'q_struct', 'i_greet': 'q_struct',
                'i_thanks': 'q_struct', 'i_other': 'q_struct'
            }
        }

        # F (Final/Accepting States) & Output Mapping
        self.outputs = {
            'q0': "Halo! 👋 Saya CIPUT Bot. Silakan tanyakan tentang CIPUT Community, kegiatan, cara bergabung, atau kontak kami.",
            'q_org': "CIPUT Community (Cinema Independent Putra) adalah organisasi yang bergerak di bidang perfilman dan sinematografi.\n\n🎯 **Visi:** Menjadi organisasi perfilman yang kreatif, inovatif, dan profesional.\n\n📖 **Sejarah:** Didirikan sebagai wadah bagi para pecinta sinematografi untuk mengembangkan kreativitas, keterampilan, serta pengalaman di bidang audiovisual.",
            'q_member': "Komunitas ini terbuka untuk pelajar, mahasiswa, maupun masyarakat umum. Tidak perlu pengalaman! 💡\n\nAnda bisa mendaftar melalui menu **Pendaftaran** di website ini atau menghubungi kami via Instagram @ciputcinema. Biaya keanggotaan menyesuaikan kebijakan organisasi.",
            'q_event': "Kegiatan kami meliputi: 🎥 Produksi besar, 🌟 Premiere film, 🏆 Lomba film pendek, 🎪 Festival film, Workshop, dan Diskusi film.\n\nCek menu **Kegiatan** untuk info jadwal terbaru!",
            'q_contact': "Anda bisa menghubungi kami melalui:\n- 📸 Instagram: [@ciputcinema](https://instagram.com/ciputcinema)\n- 🎵 TikTok: [@ciputcinemaa](https://tiktok.com/@ciputcinemaa)\n- 📧 Email: ciputcinema@gmail.com",
            'q_struct': "Struktur organisasi CIPUT terdiri dari:\n👑 **Pimpinan:** Ketua, Sekretaris, Bendahara\n🏢 **Divisi:** Humas, SDM, Produksi, Screening, Media Kreatif",
            'q_fallback': "Maaf, saya belum bisa memahami pertanyaan itu secara spesifik. 🤔\n\nAnda bisa bertanya tentang:\n- Sejarah/Visi CIPUT\n- Cara bergabung\n- Kegiatan\n- Kontak & Struktur"
        }

    def _lex(self, word):
        """Lexer: Mengubah kata input menjadi simbol alphabet DFA"""
        word_lower = word.lower()
        for symbol, keywords in self.keyword_map.items():
            if word_lower in keywords:
                return symbol
        return 'i_other'

    def process(self, text):
        """Memproses string input menggunakan mesin DFA"""
        current_state = self.initial_state
        
        # Bersihkan teks dan pecah menjadi token (kata)
        clean_text = re.sub(r'[^\w\s]', '', text.lower())
        tokens = clean_text.split()
        
        # Proses token satu per satu sesuai aturan transisi DFA
        for token in tokens:
            symbol = self._lex(token)
            # Ambil state selanjutnya dari tabel transisi
            current_state = self.delta.get(current_state, {}).get(symbol, current_state)

        # Special handling untuk greeting dan thanking
        has_greet = any(self._lex(w) == 'i_greet' for w in tokens)
        has_thanks = any(self._lex(w) == 'i_thanks' for w in tokens)

        if current_state == 'q0':
            if has_thanks:
                return "Sama-sama! 😊 Senang bisa membantu. Ada lagi yang ingin ditanyakan tentang CIPUT Community?"
            elif has_greet:
                return "Halo! 👋 Selamat datang di CIPUT Community. Ada yang bisa saya bantu hari ini?"

        # Jika berakhir di q0 tapi bukan greeting/thanks (kata tidak dikenali), masuk fallback
        if current_state == 'q0' and tokens:
            return self.outputs['q_fallback']
        elif not tokens:
            return self.outputs['q0']

        # Kembalikan output berdasarkan state akhir DFA
        return self.outputs.get(current_state, self.outputs['q_fallback'])

# Inisialisasi mesin DFA
dfa_engine = CIPUT_DFA_Chatbot()

def get_llm_response(prompt, history):
    """
    Fungsi interface agar tetap kompatibel dengan app.py.
    History diabaikan karena DFA bersifat stateless per input (tidak bergantung riwayat chat).
    """
    return dfa_engine.process(prompt)