# config.py

# --- KONFIGURASI DATABASE ---
DB_NAME = "users.db"

# --- KONFIGURASI TAMPILAN ---
APP_TITLE = "NutriPakar - Smart Diet Assistant"
APP_ICON = "🥗"
PRIMARY_COLOR = "#FF4B4B"

# --- DATA STATIS SISTEM PAKAR ---
# Kamu bisa menyimpan teks rekomendasi di sini agar app.py tidak terlalu panjang
REKOMENDASI_TEXT = {
    "cutting": {
        "judul": "Penurunan Lemak (Fat Loss)",
        "tips": [
            "Defisit kalori ±500 kcal dari TDEE.",
            "Prioritaskan protein tinggi untuk menjaga otot.",
            "Lakukan kardio LISS (jalan kaki) secara rutin."
        ],
        "warna": "warning"
    },
    "bulking": {
        "judul": "Peningkatan Massa Otot (Muscle Gain)",
        "tips": [
            "Surplus kalori ±300-500 kcal dari TDEE.",
            "Fokus pada latihan beban (Progressive Overload).",
            "Pastikan istirahat cukup (7-8 jam) untuk pemulihan."
        ],
        "warna": "success"
    },
    "maintain": {
        "judul": "Pemeliharaan Tubuh (Maintenance)",
        "tips": [
            "Makan sesuai kebutuhan energi harian.",
            "Jaga komposisi tubuh dengan gizi seimbang.",
            "Tetap aktif berolahraga 3x seminggu."
        ],
        "warna": "info"
    }
}