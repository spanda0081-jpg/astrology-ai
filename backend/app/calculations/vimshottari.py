from datetime import timedelta
from .mahadasha import DASHA_ORDER, DASHA_YEARS
from datetime import datetime

def dasha_duration(parent_years, child_lord):
    return (parent_years * DASHA_YEARS[child_lord]) / 120


def generate_level(parent_lord, parent_start, parent_years):

    result = []

    index = DASHA_ORDER.index(parent_lord)

    current = parent_start

    for i in range(9):

        lord = DASHA_ORDER[(index + i) % 9]

        years = dasha_duration(parent_years, lord)

        end = current + timedelta(days=years * 365.2425)

        result.append({
            "lord": lord,
            "years": round(years, 8),
            "start": current,
            "end": end,
        })

        current = end

    return result
    


def get_running_vimshottari(
    birth_date,
    start_lord,
    balance_years,
    current_date=None,
):
    if current_date is None:
        current_date = datetime.now()

    # Mahadasha
    mahadashas = generate_level(
        start_lord,
        birth_date,
        balance_years,
    )

    current_maha = get_running_level(
        mahadashas,
        current_date,
    )

    # Antardasha
    antardashas = generate_level(
        current_maha["lord"],
        current_maha["start"],
        current_maha["years"],
    )

    current_antara = get_running_level(
        antardashas,
        current_date,
    )

    # Pratyantardasha
    pratyantardashas = generate_level(
        current_antara["lord"],
        current_antara["start"],
        current_antara["years"],
    )

    current_praty = get_running_level(
        pratyantardashas,
        current_date,
    )

    # Sukshma
    sukshmas = generate_level(
        current_praty["lord"],
        current_praty["start"],
        current_praty["years"],
    )

    current_sukshma = get_running_level(
        sukshmas,
        current_date,
    )

    # Prana
    pranas = generate_level(
        current_sukshma["lord"],
        current_sukshma["start"],
        current_sukshma["years"],
    )

    current_prana = get_running_level(
        pranas,
        current_date,
    )

    return {
        "mahadasha": current_maha,
        "antardasha": current_antara,
        "pratyantardasha": current_praty,
        "sukshma": current_sukshma,
        "prana": current_prana,
    }