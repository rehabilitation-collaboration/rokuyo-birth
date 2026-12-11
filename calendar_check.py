"""Japanese lunisolar calendar computed with PyEphem, independent of qreki, to check the rokuyo labels.

A lunar month begins on the day of the new moon, Japan time. Its number follows from the major solar term (a multiple
of 30 degrees of the sun's longitude) that falls inside it; a month without one is a leap month.
"""

import datetime
import math

import ephem

from rokuyo import calc_rokuyo_index

JAPAN = 9 * ephem.hour


def _day(t):
    return ephem.Date(t + JAPAN).datetime().date()


def _sun_longitude(t):
    sun = ephem.Sun(t)
    return math.degrees(ephem.Ecliptic(ephem.Equatorial(sun.g_ra, sun.g_dec, epoch=t), epoch=t).lon) % 360


def _solar_term(t, degrees):
    """The moment after t at which the sun reaches this longitude."""
    def gap(x):
        return (_sun_longitude(x) - degrees + 180) % 360 - 180
    low = float(t)
    while not gap(low) < 0 <= gap(low + 1):
        low += 1
    high = low + 1
    for _ in range(40):
        middle = (low + high) / 2
        low, high = (low, middle) if gap(middle) >= 0 else (middle, high)
    return high


def rokuyo_from_ephem(first: datetime.date, last: datetime.date) -> dict:
    """Date -> rokuyo index (0 = Taian)."""
    start, end = ephem.Date(f"{first.year - 1}/9/1"), ephem.Date(f"{last.year + 1}/4/1")
    moons, t = [], start
    while t < end:
        t = ephem.next_new_moon(t)
        moons.append(_day(t))
        t = ephem.Date(t + 1)
    terms, t, degrees = {}, start, 180
    while t < end:
        t = _solar_term(t, degrees)
        terms[_day(t)] = degrees
        degrees, t = (degrees + 30) % 360, t + 20
    out, number = {}, 0
    for a, b in zip(moons, moons[1:]):
        inside = [d for day, d in terms.items() if a <= day < b]
        number = (inside[0] // 30 + 1) % 12 + 1 if inside else number  # none: a leap month repeats the number
        for k in range((b - a).days):
            out[a + datetime.timedelta(days=k)] = (number + k + 1) % 6
    return {d: v for d, v in out.items() if first <= d <= last}


def days_that_differ(first: datetime.date, last: datetime.date) -> int:
    table = rokuyo_from_ephem(first, last)
    assert len(table) == (last - first).days + 1
    return sum(calc_rokuyo_index(d) != v for d, v in table.items())
