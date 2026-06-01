import streamlit as st
import pandas as pd
import sqlite3
import hashlib
import time
from logic.bmi import hitung_bmi, kategori_bmi
from logic.kalori import hitung_bmr, hitung_tdee, rekomendasi_kalori
from inference.engine import inferensi_diet

# --- 1. DATABASE LOGIC ---
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users 
                 (username TEXT PRIMARY KEY, password TEXT)''')
    conn.commit()
    conn.close()

def make_hashes(password):
    return hashlib.sha256(str.encode(password)).hexdigest()

def login_user(username, password):
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, password))
    data = c.fetchone()
    conn.close()
    return data

# --- 2. DATA REKOMENDASI MAKANAN (FORMAT TABEL) ---
FOOD_DETAILS = {
    "cutting": [
        {"Waktu": "Pagi", "Menu": "Omelet bayam (2 telur), sedikit minyak zaitun", "Porsi": "1 Piring", "Kalori": "~350 kcal"},
        {"Waktu": "Siang", "Menu": "Dada ayam panggang, nasi merah, brokoli kukus", "Porsi": "150g Ayam", "Kalori": "~500 kcal"},
        {"Waktu": "Malam", "Menu": "Ikan panggang/Pepes tahu, tumis buncis, salad", "Porsi": "1 Potong", "Kalori": "~400 kcal"},
        {"Waktu": "Cemilan", "Menu": "Buah apel atau segenggam almond", "Porsi": "1 Buah", "Kalori": "~150 kcal"}
    ],
    "bulking": [
        {"Waktu": "Pagi", "Menu": "Oatmeal susu full cream, pisang, selai kacang", "Porsi": "1 Mangkuk", "Kalori": "~600 kcal"},
        {"Waktu": "Siang", "Menu": "Daging sapi/ayam, nasi putih (porsi penuh), tempe", "Porsi": "200g Daging", "Kalori": "~850 kcal"},
        {"Waktu": "Malam", "Menu": "Nasi goreng sehat (ayam & telur), alpukat, susu", "Porsi": "1 Piring", "Kalori": "~750 kcal"},
        {"Waktu": "Cemilan", "Menu": "Roti gandum bakar & telur rebus", "Porsi": "2 Tangkup", "Kalori": "~300 kcal"}
    ],
    "maintain": [
        {"Waktu": "Pagi", "Menu": "Roti gandum panggang, telur mata sapi, jus buah", "Porsi": "2 Lembar", "Kalori": "~400 kcal"},
        {"Waktu": "Siang", "Menu": "Nasi putih/cokelat, ikan/ayam panggang, sup sayur", "Porsi": "Porsi Sedang", "Kalori": "~650 kcal"},
        {"Waktu": "Malam", "Menu": "Pasta gandum atau bihun rebus & potongan ayam", "Porsi": "1 Mangkuk", "Kalori": "~550 kcal"},
        {"Waktu": "Cemilan", "Menu": "Yogurt rendah lemak & potongan buah segar", "Porsi": "1 Cup", "Kalori": "~200 kcal"}
    ]
}

# --- 3. FUNGSI PERHITUNGAN MAKRO NUTRISI ---
def hitung_makro(total_kalori, tujuan):
    if tujuan == "cutting":
        p, c, l = 0.30, 0.40, 0.30 
    elif tujuan == "bulking":
        p, c, l = 0.25, 0.55, 0.20 
    else:
        p, c, l = 0.20, 0.50, 0.30
    
    protein = (total_kalori * p) / 4
    karbo = (total_kalori * c) / 4
    lemak = (total_kalori * l) / 9
    return protein, karbo, lemak

# --- 4. KONFIGURASI HALAMAN ---
st.set_page_config(page_title="NutriPakar - Smart Diet Assistant", page_icon="🥗", layout="wide")

st.markdown("""
    <style>
    .stButton>button { width: 100%; border-radius: 8px; height: 3em; font-weight: bold; background-color: #FF4B4B; color: white; }
    .big-font { font-size:26px !important; font-weight: bold; color: #FF4B4B; margin-bottom: 10px; }
    .bmi-bar { display: flex; text-align: center; border-radius: 8px; overflow: hidden; margin-top: 10px; margin-bottom: 20px; font-size: 12px; height: 45px; line-height: 22px; box-shadow: 0 2px 4px rgba(0,0,0,0.1); }
    [data-testid="stTable"] { width: 100%; }
    </style>
    """, unsafe_allow_html=True)

init_db()
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

# --- 5. HALAMAN UTAMA ---
def show_main_app():
    with st.sidebar:
        st.markdown(f"### 👤 {st.session_state.get('user_name', 'User')}")
        st.divider()
        if st.button("🚪 Keluar / Logout", type="secondary"):
            st.session_state['logged_in'] = False
            st.rerun()

    st.markdown("# 🥗 Dashboard Analisis Nutrisi")

    # PERBESAR PERTANYAAN AKTIVITAS
    with st.container(border=True):
        st.markdown('<p class="big-font">Seberapa aktif aktivitas Anda dalam seminggu terakhir?</p>', unsafe_allow_html=True)
        st.info("**Penjelasan:** Aktivitas fisik menentukan jumlah energi tambahan yang dibakar tubuh Anda setiap hari.")
        opsi_lengkap = {
            "Rendah": "🏃 **Rendah**: Dominan duduk/diam (Contoh: Belajar, koding, atau bekerja di depan laptop).",
            "Sedang": "🚴 **Sedang**: Olahraga ringan 3–4 kali seminggu (Contoh: Jalan santai, bersepeda, atau yoga).",
            "Tinggi": "🏋️ **Tinggi**: Olahraga berat/fisik aktif hampir setiap hari (Contoh: Gym intens, lari, atau angkat beban)."
        }
        pilihan_akt = st.radio("", options=list(opsi_lengkap.keys()), format_func=lambda x: opsi_lengkap[x])
        akt = pilihan_akt.lower()

    st.divider()

    st.subheader("📋 Lengkapi Data Fisik")
    c1, c2 = st.columns(2)
    with c1:
        berat = st.number_input("Berat Badan (kg)", min_value=10.0, value=70.0, step=0.5)
        tinggi = st.number_input("Tinggi Badan (cm)", min_value=50.0, value=170.0, step=1.0)
    with c2:
        umur = st.number_input("Umur", min_value=1, value=25)
        jk = st.selectbox("Jenis Kelamin", ["pria", "wanita"])

    if st.button("🚀 Mulai Analisis Diagnosis", type="primary"):
        with st.spinner('Menganalisis data gizi...'):
            time.sleep(1)
            bmi = hitung_bmi(berat, tinggi)
            kat = kategori_bmi(bmi)
            
            # Penentuan Tujuan Berdasarkan BMI
            if bmi >= 25.0: 
                tuj_rekomendasi = "cutting"
            elif bmi < 18.5: 
                tuj_rekomendasi = "bulking"
            else: 
                tuj_rekomendasi = "maintain"

            hasil, cf = inferensi_diet(bmi, akt, tuj_rekomendasi)
            bmr = hitung_bmr(berat, tinggi, umur, jk)
            tdee = hitung_tdee(bmr, akt)
            kalori_target = rekomendasi_kalori(tdee, hasil)
            prot, karb, lem = hitung_makro(kalori_target, hasil)

        # --- SEKSI KEBUTUHAN NUTRISI HARIAN ---
        st.subheader("🍎 Kebutuhan Nutrisi Harian")
        st.info(f"Berdasarkan tingkat aktivitas **{pilihan_akt}**, berikut adalah rincian kebutuhan gizi harian Anda:")
        
        # Menampilkan Angka Utama
        n1, n2, n3, n4 = st.columns(4)
        n1.metric("Energi (Kalori)", f"{int(kalori_target)} kcal")
        n2.metric("Karbohidrat", f"{int(karb)}g")
        n3.metric("Protein", f"{int(prot)}g")
        n4.metric("Lemak", f"{int(lem)}g")

        # Rincian Nutrisi Langsung Muncul (Tanpa Expander)
        with st.container(border=True):
            st.markdown(f"""
            *   **Kalori**: Energi total yang dibutuhkan untuk mencapai target **{hasil}**.
            *   **Karbohidrat**: Sumber energi utama untuk mendukung aktivitas **{pilihan_akt}** Anda.
            *   **Protein**: Zat pembangun untuk memperbaiki sel dan menjaga massa otot.
            *   **Lemak**: Penting untuk hormon dan penyerapan vitamin (Gunakan lemak sehat).
            """)
        
        st.divider()

        # --- BAR VISUAL BMI ---
        st.subheader("📊 Analisis Indeks Massa Tubuh (BMI)")
        
        # Logika penjelasan simpel
        if bmi < 18.5:
            deskripsi_simpel = "Berat badan Anda kurang. Disarankan untuk meningkatkan asupan nutrisi padat gizi."
        elif 18.5 <= bmi < 25:
            deskripsi_simpel = "Berat badan Anda berada di rentang ideal. Pertahankan pola makan dan aktivitas saat ini."
        elif 25 <= bmi < 30:
            deskripsi_simpel = "Anda masuk kategori berat badan berlebih. Cobalah untuk lebih aktif bergerak."
        else:
            deskripsi_simpel = "Kategori obesitas. Disarankan untuk mulai mengatur pola makan dan konsultasi lebih lanjut."

        st.markdown(f"""
        <div class="bmi-bar">
            <div style="flex: 1.85; background-color: #5bc0eb; color: white;"><b>&lt; 18.5</b><br>Thin</div>
            <div style="flex: 0.65; background-color: #9bc53d; color: white;"><b>18.5-25</b><br>Normal</div>
            <div style="flex: 0.5; background-color: #fde74c; color: #333;"><b>25-30</b><br>Over</div>
            <div style="flex: 1; background-color: #fa7921; color: white;"><b>30-40</b><br>Obese</div>
            <div style="flex: 1; background-color: #e55934; color: white;"><b>&gt; 40</b><br>Extremely</div>
        </div>
        <div style="text-align: center; margin-top: 15px;">
            <p style="font-size: 20px; margin-bottom: 5px;">Status Anda: <b>{kat}</b> ({bmi:.2f})</p>
            <p style="font-size: 16px; color: #666;"><i>{deskripsi_simpel}</i></p>
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()

        # --- HASIL DIAGNOSIS & REKOMENDASI TABEL ---
        col_fokus, col_tabel = st.columns([1, 1.6])
        
        with col_fokus:
            st.subheader(f"🎯 Fokus Program: {hasil.upper()}")
            st.info(f"Program **{hasil.capitalize()}** disarankan berdasarkan BMI {bmi:.2f}.")
            st.markdown(f"**Definisi:** {'Mengurangi lemak tubuh melalui defisit kalori.' if hasil == 'cutting' else 'Menambah berat badan sehat melalui surplus kalori.' if hasil == 'bulking' else 'Menjaga berat badan stabil dengan energi seimbang.'}")
            
            st.markdown("#### 🏃 Saran Aktivitas")
            st.write("Disarankan: " + ("Kardio LISS & Defisit Kalori" if hasil == "cutting" else "Latihan Beban & Surplus Kalori" if hasil == "bulking" else "Olahraga Rutin & Gizi Seimbang"))

        with col_tabel:
            st.subheader("🍽️ Rekomendasi Menu (Meal Plan)")
            df_menu = pd.DataFrame(FOOD_DETAILS[hasil])
            st.table(df_menu) 
            st.caption(f"*Porsi disesuaikan untuk target harian {int(kalori_target)} kalori.")

    else:
        st.info("Lengkapi data di atas dan klik tombol 'Mulai Analisis' untuk melihat diagnosis lengkap.")

# --- 6. LOGIKA LOGIN ---
if not st.session_state['logged_in']:
    st.markdown("<h2 style='text-align: center;'>🥗 NutriPakar Portal</h2>", unsafe_allow_html=True)
    user = st.text_input("Username")
    pw = st.text_input("Password", type="password")
    if st.button("Masuk Sekarang"):
        st.session_state['logged_in'] = True
        st.session_state['user_name'] = user
        st.rerun()
else:
    show_main_app()