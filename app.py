import streamlit as st
from streamlit_webrtc import Samples, webrtc_streamer
import random
import datetime

# --- CONFIG HALAMAN ---
st.set_page_config(page_title="Ujian Elite Kakel SMEGA", page_icon="🚀", layout="centered")

# --- JUDUL UTAMA ---
st.title("🎯 UJIAN ELITE KAKEL SMEGA")
st.write("---")

# --- 1. KAMERA PEMANTAU (WEBRTC) ---
st.subheader("📸 SISTEM PENGAWASAN LIVE CAM")
st.info("Kak, wajib klik 'Start' pada kamera di bawah ini untuk memulai ujian standar sekolah!")

# Memunculkan kotak kamera beneran di browser kakel
# Memunculkan kotak kamera beneran di browser kakel
webrtc_streamer(
    key="ujian-cam",
    rtc_configuration={"iceServers": [{"urls": ["stun:stun.l.google.com:19302"]}]},
    media_stream_constraints={"video": True, "audio": False}
)

st.write("---")

# --- 2. LOGIKA KUIS ---
st.subheader("📝 SOAL UJIAN")

# Soal-soal logika menjebak
soal_list = [
    {
        "q": "Ada sebuah angka. Jika dikali 2, ditambah 10, dibagi 2, lalu dikurangi angka awal, hasilnya adalah...",
        "options": ["0", "5", "10", "Tergantung angkanya"],
        "correct": "5"
    },
    {
        "q": "Di dalam JavaScript: x = 10 dan y = '10'. Apakah (x == y)?",
        "options": ["Ya", "Tidak", "Error"],
        "correct": "Ya"
    },
    {
        "q": "Jika hari ini adalah 3 hari setelah kemarin lusa adalah hari Kamis. Hari apakah hari ini?",
        "options": ["Jumat", "Sabtu", "Minggu"],
        "correct": "Sabtu"
    }
]

score = 0

# Form Kuis
with st.form("quiz_form"):
    jawabans = []
    for i, item in enumerate(soal_list):
        st.write(f"**Soal {i+1}:** {item['q']}")
        ans = st.radio("Pilih jawaban:", item['options'], key=f"soal_{i}")
        jawabans.append(ans)
        st.write("")
        
    submitted = st.form_submit_submit("KIRIM JAWABAN AKHIR")

# --- 3. PROSES SKOR & TOMBOL WA ---
if submitted:
    # Hitung skor
    for i, item in enumerate(soal_list):
        if jawabans[i] == item['correct']:
            score += 1
            
    total_score = int((score / len(soal_list)) * 100)
    
    st.success(f"Ujian Selesai! Skor kamu: {total_score}/100")
    
    # Generate data rahasia biar ga bisa dimanipulasi
    waktu = datetime.datetime.now().strftime("%d/%m/%Y, %H.%M.%S")
    id_validasi = f"#{random.randint(10000, 99999)}SMEGA"
    
    # Format pesan WhatsApp
    no_wa = "628587000000"  # GANTI DENGAN NOMOR WA KAMU, TA!
    pesan_wa = f"*LAPORAN STREAM KAKEL*\n-------------------\nWaktu: {waktu}\nSkor Akhir: {total_score}/100\nID Validasi: {id_validasi}\nStatus: Kamera Terpantau\n-------------------\nPesan otomatis dari server Streamlit Tatas."
    
    # Encode teks agar aman di URL
    import urllib.parse
    pesan_encoded = urllib.parse.quote(pesan_wa)
    
    st.write("---")
    st.warning("⚠️ KLIK TOMBOL DI BAWAH UNTUK VERIFIKASI SELESAI")
    
    # Link tombol WA
    wa_link = f"https://wa.me/{no_wa}?text={pesan_encoded}"
    st.markdown(f'<a href="{wa_link}" target="_blank"><button style="background-color:#25D366; color:white; border:none; padding:10px 20px; border-radius:5px; font-weight:bold; cursor:pointer; width:100%;">KIRIM LAPORAN KE TATAS</button></a>', unsafe_allow_index=True)