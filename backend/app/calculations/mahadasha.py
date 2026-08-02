from datetime import datetime, timedelta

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


def get_mahadasha_sequence(start_lord, birth_date):
    result = []

    index = DASHA_ORDER.index(start_lord)
    current = birth_date

    for i in range(9):
        lord = DASHA_ORDER[(index + i) % 9]
        years = DASHA_YEARS[lord]

        end = current + timedelta(days=years * 365.2425)

        result.append({
            "lord": lord,
            "years": years,
            "start": current.strftime("%Y-%m-%d"),
            "end": end.strftime("%Y-%m-%d"),
        })

        current = end

    return result