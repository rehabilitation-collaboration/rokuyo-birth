"""Other ways of writing the calendar terms of the primary model, to see whether the result depends on them."""

import datetime

import jpholiday
import pandas as pd
import patsy

from analysis import prepare_model_data

NEAR_HOLIDAYS = [(12, 28), (12, 29), (12, 30), (12, 31), (1, 2), (1, 3), (1, 4),
                 (8, 12), (8, 13), (8, 14), (8, 15), (8, 16)]


def _without_months(X):
    return X.drop(columns=[c for c in X if c[0] == "m" and c[1:].isdigit()])


def holiday_split(df, place):
    """Separate coefficients for public holidays on weekdays and on weekends."""
    subset, X = prepare_model_data(df, place)
    X["holiday_weekend"] = X["holiday"] * subset["is_weekend"]
    return subset, X


def yearly_levels(df, place):
    """One effect for each year instead of a linear trend."""
    subset, X = prepare_model_data(df, place)
    years = pd.get_dummies(subset["year"], prefix="y", dtype=float).iloc[:, 1:]
    return subset, pd.concat([X.drop(columns=["year_c"]), years], axis=1)


def monthly_levels(df, place):
    """One effect for each of the 120 months."""
    subset, X = prepare_model_data(df, place)
    months = pd.get_dummies(subset["year"] * 100 + subset["month"], prefix="ym", dtype=float).iloc[:, 1:]
    return subset, pd.concat([_without_months(X).drop(columns=["year_c"]), months], axis=1)


def months_by_weekday(df, place):
    """Month effects that differ between the days of the week."""
    subset, X = prepare_model_data(df, place)
    months = [c for c in X if c[0] == "m" and c[1:].isdigit()]
    days = [c for c in X if c.startswith("dow_")]
    return subset, pd.concat([X] + [(X[m] * X[d]).rename(f"{m}_{d}") for m in months for d in days], axis=1)


def smooth_season(df, place):
    """A smooth curve over the year instead of month effects."""
    subset, X = prepare_model_data(df, place)
    day = subset["date"].map(lambda d: d.timetuple().tm_yday).to_numpy(float)
    curve = patsy.dmatrix("cc(day, df=20) - 1", {"day": day}, return_type="dataframe").iloc[:, 1:]
    curve.index = subset.index
    return subset, pd.concat([_without_months(X), curve], axis=1)


def special_days(df, place):
    """Separate effects for days around New Year and Obon, working days in Golden Week, and days next to holidays."""
    subset, X = prepare_model_data(df, place)
    dates, one = subset["date"], datetime.timedelta(days=1)
    off = dates.map(jpholiday.is_holiday)
    extra = {f"on_{m:02d}{d:02d}": (subset["month"] == m) & (subset["day"] == d) for m, d in NEAR_HOLIDAYS}
    extra["golden_week"] = dates.map(lambda d: (4, 28) <= (d.month, d.day) <= (5, 7)) & ~off
    extra["after_holiday"] = dates.map(lambda d: jpholiday.is_holiday(d - one)) & ~off
    extra["before_holiday"] = dates.map(lambda d: jpholiday.is_holiday(d + one)) & ~off
    return subset, pd.concat([X, pd.DataFrame(extra).astype(float)], axis=1)


VARIANTS = [holiday_split, yearly_levels, monthly_levels, months_by_weekday, smooth_season, special_days]
