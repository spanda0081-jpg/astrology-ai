from datetime import datetime, timedelta

DASHA_ORDER = [
    "Ketu",
    "Venus",
    "Sun",
    "Moon",
    "Mars",
    "Rahu",
    "Jupiter",
    "Saturn",
    "Mercury",
]

DASHA_YEARS = {
    "Ketu": 7,
    "Venus": 20,
    "Sun": 6,
    "Moon": 10,
    "Mars": 7,
    "Rahu": 18,
    "Jupiter": 16,
    "Saturn": 19,
    "Mercury": 17,
}


def years_to_days(years: float) -> float:
    return years * 365.2425


def add_years(dt: datetime, years: float) -> datetime:
    return dt + timedelta(days=years_to_days(years))


def next_lord(lord: str) -> str:
    index = DASHA_ORDER.index(lord)
    return DASHA_ORDER[(index + 1) % 9]


def previous_lord(lord: str) -> str:
    index = DASHA_ORDER.index(lord)
    return DASHA_ORDER[(index - 1) % 9]


def find_running(sequence, moment):

    for item in sequence:

        if item["start"] <= moment < item["end"]:
            return item

    return None


def generate_mahadasha(
    start_lord: str,
    birth_datetime: datetime,
    balance_years: float,
):

    sequence = []

    current_start = birth_datetime
    current_lord = start_lord

    # First Mahadasha (Balance)

    current_end = add_years(
        current_start,
        balance_years,
    )

    sequence.append({
        "lord": current_lord,
        "years": round(balance_years, 6),
        "balance": True,
        "start": current_start,
        "end": current_end,
    })

    current_start = current_end
    current_lord = next_lord(current_lord)

    # Remaining Mahadashas

    for _ in range(8):

        years = DASHA_YEARS[current_lord]

        current_end = add_years(
            current_start,
            years,
        )

        sequence.append({
            "lord": current_lord,
            "years": years,
            "balance": False,
            "start": current_start,
            "end": current_end,
        })

        current_start = current_end
        current_lord = next_lord(current_lord)

    return sequence