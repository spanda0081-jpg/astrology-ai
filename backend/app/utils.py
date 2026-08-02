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

NAKSHATRAS = [
    "Ashwini",
    "Bharani",
    "Krittika",
    "Rohini",
    "Mrigashira",
    "Ardra",
    "Punarvasu",
    "Pushya",
    "Ashlesha",
    "Magha",
    "Purva Phalguni",
    "Uttara Phalguni",
    "Hasta",
    "Chitra",
    "Swati",
    "Vishakha",
    "Anuradha",
    "Jyeshta",
    "Moola",
    "Purvashada",
    "Uttarashada",
    "Shravana",
    "Dhanishta",
    "Shatabhisha",
    "Purva Bhadrapada",
    "Uttara Bhadrapada",
    "Revati",
]


def get_rasi(degree: float):
    index = int(degree // 30)
    return {
        "name": RASI_NAMES[index],
        "degree_in_rasi": round(degree % 30, 6),
    }


def get_nakshatra(degree: float):
    size = 13 + (20 / 60)  # 13°20'
    index = int(degree // size)

    return {
        "name": NAKSHATRAS[index],
        "pada": int((degree % size) // (size / 4)) + 1,
    }


def get_house(planet_degree: float, house_cusps):
    """
    Returns house number (1-12) for a given planet longitude.
    """
    for i in range(12):
        start = house_cusps[i]
        end = house_cusps[(i + 1) % 12]

        if start < end:
            if start <= planet_degree < end:
                return i + 1
        else:
            if planet_degree >= start or planet_degree < end:
                return i + 1

    return 12