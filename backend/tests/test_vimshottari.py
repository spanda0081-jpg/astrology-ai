from datetime import datetime

from app.calculations.vimshottari import *

sequence = generate_mahadasha(
    "Rahu",
    datetime(2001, 7, 10, 12, 30),
    6.126137,
)

print()

for row in sequence:

    print(
        row["lord"],
        row["start"],
        "->",
        row["end"],
    )