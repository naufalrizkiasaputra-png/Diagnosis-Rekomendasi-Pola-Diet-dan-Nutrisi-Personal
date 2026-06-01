from knowledge.rules import rules

def combine_cf(cf1, cf2):
    if cf1 >= 0 and cf2 >= 0:
        return cf1 + cf2 * (1 - cf1)
    elif cf1 < 0 and cf2 < 0:
        return cf1 + cf2 * (1 + cf1)
    else:
        return (cf1 + cf2) / (1 - min(abs(cf1), abs(cf2)))

def evaluate_condition(cond, bmi, aktivitas, tujuan):
    return eval(cond)

def hitung_cf(rule_list, bmi, aktivitas, tujuan):
    cf_list = []

    for kondisi, cf in rule_list:
        if evaluate_condition(kondisi, bmi, aktivitas, tujuan):
            cf_list.append(cf)

    if not cf_list:
        return 0

    total = cf_list[0]
    for cf in cf_list[1:]:
        total = combine_cf(total, cf)

    return total

def inferensi_diet(bmi, aktivitas, tujuan):
    hasil = {}

    for diet, rule_list in rules.items():
        hasil[diet] = hitung_cf(rule_list, bmi, aktivitas, tujuan)

    best = max(hasil.items(), key=lambda x: x[1])
    return best