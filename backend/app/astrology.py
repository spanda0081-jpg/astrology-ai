import swisseph as swe
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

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

    # -------------------------
    # Local Time
    # -------------------------

    local_dt = datetime.strptime(
        f"{data.dob} {data.time}",
        "%Y-%m-%d %H:%M",
    ).replace(
        tzinfo=ZoneInfo(data.timezone)
    )

    # -------------------------
    # UTC Conversion
    # -------------------------

    utc_dt = local_dt.astimezone(timezone.utc)

    # -------------------------
    # Julian Day
    # -------------------------

    jd = swe.julday(
        utc_dt.year,
        utc_dt.month,
        utc_dt.day,
        utc_dt.hour
        + utc_dt.minute / 60.0
        + utc_dt.second / 3600.0,
    )

    # -------------------------
    # Lahiri Ayanamsa
    # -------------------------

    swe.set_sid_mode(swe.SIDM_LAHIRI)

    # -------------------------
    # Planet Positions
    # -------------------------

    planets = {}

    for name, planet in PLANETS.items():
        pos = swe.calc_ut(
            jd,
            planet,
            swe.FLG_SIDEREAL,
        )

        planets[name] = round(pos[0][0], 6)

    # -------------------------
    # Ketu
    # -------------------------

    planets["Ketu"] = round(
        (planets["Rahu"] + 180) % 360,
        6,
    )

    # -------------------------
    # Houses & Lagna
    # -------------------------

    houses, ascmc = swe.houses_ex(
        jd,
        data.latitude,
        data.longitude,
        b'P',
        swe.FLG_SIDEREAL,
    )

    lagna = round(ascmc[0], 6)

    # -------------------------
    # Planet Details
    # -------------------------

    planet_data = {}

    for name, degree in planets.items():
        planet_data[name] = {
            "degree": degree,
            "house": get_house(degree, houses),
            "rasi": get_rasi(degree),
            "nakshatra": get_nakshatra(degree),
            "navamsa": get_navamsa(degree),
        }

    # -------------------------
    # Dasha
    # -------------------------

    birth_balance = get_birth_balance(
        planets["Moon"]
    )

    # Use birth date and time
    birth_dt = local_dt.replace(tzinfo=None)

    mahadasha = get_mahadasha_sequence(
        birth_balance["lord"],
        birth_dt,
        birth_balance["balance_years"],
    )

    antardasha = get_antardasha(
        birth_balance["lord"],
        birth_dt,
        birth_balance["balance_years"],
    )

    # -------------------------
    # Final Response
    # -------------------------

    return {
        "status": "success",

        "julian_day": jd,

        "ayanamsa": round(
            swe.get_ayanamsa_ut(jd),
            6,
        ),

        "lagna": {
            "degree": lagna,
            "house": 1,
            "rasi": get_rasi(lagna),
            "nakshatra": get_nakshatra(lagna),
            "navamsa": get_navamsa(lagna),
        },

        "houses": [
            round(x, 6)
            for x in houses
        ],

        "planets": planet_data,

        "birth_balance": birth_balance,

        "mahadasha": mahadasha,

        "antardasha": antardasha,
    }