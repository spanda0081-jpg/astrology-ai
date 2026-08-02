import swisseph as swe
from datetime import datetime

from app.utils import get_rasi, get_nakshatra, get_house
from app.calculations.navamsa import get_navamsa
from app.calculations.dasha import get_birth_balance
from app.calculations.mahadasha import get_mahadasha_sequence
from app.calculations.antardasha import get_antardasha

PLANETS = {
    "Sun": swe.SUN,
    "Moon": swe.MOON,
    "Mars": swe.MARS,
    "Mercury": swe.MERCURY,
    "Jupiter": swe.JUPITER,
    "Venus": swe.VENUS,
    "Saturn": swe.SATURN,
    "Rahu": swe.MEAN_NODE,
}


def generate_horoscope(data):

    dt = datetime.strptime(
        f"{data.dob} {data.time}",
        "%Y-%m-%d %H:%M",
    )

    jd = swe.julday(
        dt.year,
        dt.month,
        dt.day,
        dt.hour + dt.minute / 60.0,
    )

    swe.set_sid_mode(swe.SIDM_LAHIRI)

    planets = {}

    for name, planet in PLANETS.items():
        pos = swe.calc_ut(jd, planet, swe.FLG_SIDEREAL)
        planets[name] = round(pos[0][0], 6)

    planets["Ketu"] = round((planets["Rahu"] + 180) % 360, 6)

    houses, ascmc = swe.houses_ex(
        jd,
        data.latitude,
        data.longitude,
        b'P',
        swe.FLG_SIDEREAL,
    )

    lagna = round(ascmc[0], 6)

    planet_data = {}

    for name, degree in planets.items():
        planet_data[name] = {
            "degree": degree,
            "house": get_house(degree, houses),
            "rasi": get_rasi(degree),
            "nakshatra": get_nakshatra(degree),
            "navamsa": get_navamsa(degree),
        }

    birth_balance = get_birth_balance(planets["Moon"])

    birth_dt = datetime.strptime(data.dob, "%Y-%m-%d")

    mahadasha = get_mahadasha_sequence(
        birth_balance["lord"],
        birth_dt,
    )

    antardasha = get_antardasha(
        birth_balance["lord"]
    )

    return {
        "status": "success",
        "julian_day": jd,
        "ayanamsa": round(swe.get_ayanamsa_ut(jd), 6),

        "lagna": {
            "degree": lagna,
            "house": 1,
            "rasi": get_rasi(lagna),
            "nakshatra": get_nakshatra(lagna),
            "navamsa": get_navamsa(lagna),
        },

        "houses": [round(x, 6) for x in houses],

        "planets": planet_data,

        "birth_balance": birth_balance,

        "mahadasha": mahadasha,

        "antardasha": antardasha,
    }