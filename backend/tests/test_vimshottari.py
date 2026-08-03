from datetime import datetime
from app.calculations.vimshottari import (
    get_dasha_sequence,
    get_running,
)


def get_current_mahadasha(mahadasha_list):

    now = datetime.now()

    for row in mahadasha_list:

        start = datetime.strptime(row["start"], "%Y-%m-%d")
        end = datetime.strptime(row["end"], "%Y-%m-%d")

        if start <= now < end:
            return row

    return None


# ----------------------------
# Test Antardasha Sequence
# ----------------------------

sequence = get_dasha_sequence(
    "Rahu",
    datetime(2001, 7, 10),
    6.126137,
)

print("===== SEQUENCE =====")

for row in sequence:
    print(row)

print("\n===== RUNNING =====")

running = get_running(
    sequence,
    datetime.now(),
)

print(running)


# ----------------------------
# Test Mahadasha
# ----------------------------

mahadasha = [
    {
        "lord": "Rahu",
        "years": 6.126137,
        "start": "2001-07-10",
        "end": "2007-08-26",
    },
    {
        "lord": "Jupiter",
        "years": 16,
        "start": "2007-08-26",
        "end": "2023-08-25",
    },
    {
        "lord": "Saturn",
        "years": 19,
        "start": "2023-08-25",
        "end": "2042-08-25",
    },
]

print("\n===== CURRENT MAHADASHA =====")

current = get_current_mahadasha(mahadasha)

print(current)