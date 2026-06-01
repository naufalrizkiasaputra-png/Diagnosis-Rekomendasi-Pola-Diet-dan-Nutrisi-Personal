from logic.bmi import hitung_bmi, kategori_bmi
from logic.kalori import hitung_bmr, hitung_tdee, rekomendasi_kalori
from inference.engine import inferensi_diet

# Input
berat = float(input("Berat (kg): "))
tinggi = float(input("Tinggi (cm): "))
umur = int(input("Umur: "))
jenis_kelamin = input("Jenis kelamin (pria/wanita): ").lower()
aktivitas = input("Aktivitas (rendah/sedang/tinggi): ").lower()
tujuan = input("Tujuan (cutting/bulking/maintain): ").lower()

# Proses
bmi = hitung_bmi(berat, tinggi)
kategori = kategori_bmi(bmi)
hasil, cf = inferensi_diet(bmi, aktivitas, tujuan)

# Hitung kalori
bmr = hitung_bmr(berat, tinggi, umur, jenis_kelamin)
tdee = hitung_tdee(bmr, aktivitas)
kalori = rekomendasi_kalori(tdee, hasil)

# Penjelasan + rekomendasi
penjelasan = ""
rekomendasi_makan = ""
rekomendasi_aktivitas = ""

if hasil == "cutting":
    penjelasan = (
        "Rekomendasi cutting diberikan karena BMI Anda berada di atas normal. "
        "Fokus utama adalah menurunkan berat badan secara bertahap."
    )
    rekomendasi_makan = (
        "- Defisit kalori (kurangi ±500 kcal dari kebutuhan harian)\n"
        "- Perbanyak protein (ayam, telur, tempe)\n"
        "- Kurangi gula dan makanan berlemak\n"
        "- Perbanyak sayur dan serat"
    )
    rekomendasi_aktivitas = (
        "- Kardio ringan–sedang (jalan cepat, jogging)\n"
        "- Latihan 3–5 kali per minggu\n"
        "- Kombinasi kardio + latihan beban ringan"
    )

elif hasil == "bulking":
    penjelasan = (
        "Rekomendasi bulking diberikan karena BMI Anda di bawah normal. "
        "Fokus utama adalah meningkatkan massa tubuh secara sehat."
    )
    rekomendasi_makan = (
        "- Surplus kalori (tambah ±500 kcal dari kebutuhan harian)\n"
        "- Tingkatkan protein (daging, telur, susu)\n"
        "- Konsumsi karbohidrat kompleks\n"
        "- Makan lebih sering (3–5 kali sehari)"
    )
    rekomendasi_aktivitas = (
        "- Latihan beban (weight training)\n"
        "- Fokus pada peningkatan massa otot\n"
        "- Latihan 3–5 kali per minggu"
    )

elif hasil == "maintain":
    penjelasan = (
        "Rekomendasi maintain diberikan karena BMI Anda berada pada kondisi normal. "
        "Fokus utama adalah menjaga keseimbangan tubuh."
    )
    rekomendasi_makan = (
        "- Konsumsi makanan seimbang\n"
        "- Jaga asupan kalori stabil\n"
        "- Kombinasi protein, karbo, dan lemak sehat\n"
        "- Hindari makan berlebihan"
    )
    rekomendasi_aktivitas = (
        "- Olahraga ringan–sedang\n"
        "- Aktivitas rutin seperti jalan kaki\n"
        "- Jaga konsistensi gaya hidup aktif"
    )

# Catatan jika tujuan user tidak sesuai
catatan = ""
if tujuan != hasil:
    catatan = (
        f"\nCatatan: Tujuan Anda adalah '{tujuan}', namun sistem merekomendasikan '{hasil}' "
        "yang lebih sesuai dengan kondisi tubuh Anda."
    )

# Output
print("\n=== HASIL ===")
print(f"BMI: {bmi:.2f}")
print(f"Kategori: {kategori}")
print(f"Rekomendasi Diet: {hasil}")
print(f"Tingkat Keyakinan: {cf:.2f}")

print(f"\nBMR: {bmr:.2f} kcal")
print(f"TDEE: {tdee:.2f} kcal")
print(f"Rekomendasi Kalori Harian: {kalori:.2f} kcal")

print("\nPenjelasan:")
print(penjelasan)

print("\nRekomendasi Pola Makan:")
print(rekomendasi_makan)

print("\nRekomendasi Aktivitas Fisik:")
print(rekomendasi_aktivitas)

if catatan:
    print(catatan)