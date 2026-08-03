from datetime import timedelta
from .mahadasha import DASHA_ORDER, DASHA_YEARS


def get_antardasha(mahadasha_lord, maha_start_date, maha_years):

    result = []

    start_index = DASHA_ORDER.index(mahadasha_lord)

    current = maha_start_date

    for i in range(9):

        lord = DASHA_ORDER[(start_index + i) % 9]

        years = (maha_years * DASHA_YEARS[lord]) / 120

        end = current + timedelta(days=years * 365.2425)

        result.append({
            "lord": lord,
            "years": round(years, 6),
            "start": current.strftime("%Y-%m-%d"),
            "end": end.strftime("%Y-%m-%d"),
        })

        current = end

    return result