rules = {
    "cutting": [
        ("bmi > 25", 0.8),
        ("aktivitas == 'rendah'", 0.6),
        ("tujuan == 'cutting'", 0.6)
    ],
    "bulking": [
        ("bmi < 18.5", 0.8),
        ("tujuan == 'bulking'", 0.4),

        # ❗ penalti kalau kondisi tidak cocok
        ("bmi > 25", -0.7)
    ],
    "maintain": [
        ("18.5 <= bmi < 25", 0.7),
        ("tujuan == 'maintain'", 0.6)
    ]
}