def calc_repeat_rate(total, repeat):
    if total == 0:
        return 0.00
    return round(repeat / total * 100, 2)
