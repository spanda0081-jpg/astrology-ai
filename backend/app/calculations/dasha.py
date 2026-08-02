DASHA_SEQUENCE = [
    ("Ketu", 7),
    ("Venus", 20),
    ("Sun", 6),
    ("Moon", 10),
    ("Mars", 7),
    ("Rahu", 18),
    ("Jupiter", 16),
    ("Saturn", 19),
    ("Mercury", 17),
]

NAKSHATRA_LORDS = [
    "Ketu",
    "Venus",
    "Sun",
    "Moon",
    "Mars",
    "Rahu",
    "Jupiter",
    "Saturn",
    "Mercury",
] * 3

NAKSHATRA_SIZE = 13 + (20 / 60)


def get_dasha_years(planet):
    for p, years in DASHA_SEQUENCE:
        if p == planet:
            return years
    return 0


def get_birth_balance(moon_longitude):
    nak_index = int(moon_longitude // NAKSHATRA_SIZE)

    lord = NAKSHATRA_LORDS[nak_index]

    years = get_dasha_years(lord)

    degree_inside = moon_longitude % NAKSHATRA_SIZE

    remaining = NAKSHATRA_SIZE - degree_inside

    balance_years = years * (remaining / NAKSHATRA_SIZE)

    return {
        "lord": lord,
        "balance_years": round(balance_years, 6),
    }