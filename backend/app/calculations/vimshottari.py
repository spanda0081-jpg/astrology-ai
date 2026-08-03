from datetime import timedelta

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


def get_dasha_sequence(parent_lord, parent_start, parent_years):

    result = []

    current = parent_start

    index = DASHA_ORDER.index(parent_lord)

    for i in range(9):

        lord = DASHA_ORDER[(index + i) % 9]

        years = (parent_years * DASHA_YEARS[lord]) / 120

        end = current + timedelta(days=years * 365.2425)

        result.append({
            "lord": lord,
            "years": years,
            "start": current,
            "end": end,
        })

        current = end

    return result


def get_running(sequence, current_date):

    for row in sequence:

        if row["start"] <= current_date < row["end"]:
            return row

    return None