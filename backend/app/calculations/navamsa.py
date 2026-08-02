RASI_NAMES = [
    "Mesha",
    "Vrishabha",
    "Mithuna",
    "Karka",
    "Simha",
    "Kanya",
    "Tula",
    "Vrischika",
    "Dhanu",
    "Makara",
    "Kumbha",
    "Meena",
]


def get_navamsa(longitude):
    sign = int(longitude // 30)
    degree_in_sign = longitude % 30

    navamsa_number = int(degree_in_sign / (30 / 9))

    navamsa_sign = (sign * 9 + navamsa_number) % 12

    return {
        "sign": RASI_NAMES[navamsa_sign],
        "pada": navamsa_number + 1,
    }