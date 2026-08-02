from .mahadasha import DASHA_ORDER, DASHA_YEARS


def get_antardasha(mahadasha_lord):
    result = []

    maha_years = DASHA_YEARS[mahadasha_lord]

    start = DASHA_ORDER.index(mahadasha_lord)

    for i in range(9):
        lord = DASHA_ORDER[(start + i) % 9]

        years = (maha_years * DASHA_YEARS[lord]) / 120

        result.append({
            "lord": lord,
            "years": round(years, 6),
        })

    return result