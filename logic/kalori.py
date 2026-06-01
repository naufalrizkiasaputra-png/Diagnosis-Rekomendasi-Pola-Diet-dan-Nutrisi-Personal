def hitung_bmr(berat, tinggi, umur, jenis_kelamin):
    if jenis_kelamin == "pria":
        return 10 * berat + 6.25 * tinggi - 5 * umur + 5
    else:
        return 10 * berat + 6.25 * tinggi - 5 * umur - 161

def hitung_tdee(bmr, aktivitas):
    if aktivitas == "rendah":
        return bmr * 1.2
    elif aktivitas == "sedang":
        return bmr * 1.55
    else:
        return bmr * 1.725

def rekomendasi_kalori(tdee, diet):
    if diet == "cutting":
        return tdee - 500
    elif diet == "bulking":
        return tdee + 500
    else:
        return tdee