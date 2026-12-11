"""Every number in the text that the other scripts do not print: the tests added in the corrected version.

Writes results/correction_checks.json (name -> value, unrounded). Takes about ten minutes.
"""

import datetime
import json
import warnings
from pathlib import Path
from unittest.mock import patch

import jpholiday
import numpy as np
import statsmodels.api as sm
from scipy import stats
from statsmodels.stats.multitest import multipletests
from statsmodels.stats.sandwich_covariance import cov_hac
from statsmodels.stats.stattools import durbin_watson

import rokuyo
import sensitivity as se
from analysis import extract_rokuyo_results, fit_negative_binomial, prepare_model_data
from calendar_check import days_that_differ
from data_loader import add_calendar_labels, aggregate_daily, fetch_estat_raw, parse_estat_raw
from definitions import DAYTIME_HOURS, ROKUYO_REFERENCE
from model_variants import VARIANTS, holiday_split
from randomization import DAYS, NullModel, difference_test, lunar_table, random_starts, randomization_test
from randomization_check import HAC_LAGS, false_alarm_rates
from rokuyo import cross_check_with_lunardate

OUT = Path(__file__).parent / "results" / "correction_checks.json"
CHECK_SETS, CHECK_CALENDARS, CHECK_SEED = 10_000, 999, 5
CHECKED = ("primary", "hospital", "clinic", "midwifery", "weekday", "weekend")
DIFFERENCES = [("weekday", "weekend"), ("hospital", "midwifery"), ("daytime", "night"),
               ("weekday_daytime", "weekday_night"), ("2015_2019", "2020_2024")]


def day_sets(daily, hourly):
    """name -> (daily births, place)"""
    in_daytime = hourly["hour"].isin(DAYTIME_HOURS)
    daytime, night = (se._aggregate_and_label(hourly[k]) for k in (in_daytime, ~in_daytime))
    week, holiday = ~daily["is_weekend"], daily["date"].map(jpholiday.is_holiday)
    sets = {p: (daily, p) for p in ("hospital", "clinic", "midwifery")}
    for name, df in {"primary": daily, "weekday": daily[week], "weekend": daily[~week],
                     "weekday_not_holiday": daily[week & ~holiday],
                     "s1": daily[~daily["date"].isin(se._holiday_adjacent_dates(daily))],
                     "s2": daily[~daily["date"].isin(se._special_period_dates(daily))],
                     "daytime": daytime, "night": night,
                     "weekday_daytime": daytime[~daytime["is_weekend"]], "weekday_night": night[~night["is_weekend"]],
                     "2015_2019": daily[daily["year"] < 2020], "2020_2024": daily[daily["year"] >= 2020]}.items():
        sets[name] = (df, "total")
    return sets


def put_table(out, key, table):
    """the model's rate ratios, as analysis.extract_rokuyo_results gives them"""
    t = table[table["rokuyo"] != ROKUYO_REFERENCE].set_index("rokuyo")
    for name, r in t.iterrows():
        out.update({f"{key}.rr.{name}": r["RR"], f"{key}.lo.{name}": r["RR_lower"], f"{key}.hi.{name}": r["RR_upper"],
                    f"{key}.p.{name}": r["p_value"], f"{key}.holm.{name}": r["p_holm"]})
    out.update({f"{key}.fewer_pct_min": (1 - t["RR"].max()) * 100, f"{key}.fewer_pct_max": (1 - t["RR"].min()) * 100,
                f"{key}.rr_min": t["RR"].min(), f"{key}.rr_max": t["RR"].max(), f"{key}.holm_min": t["p_holm"].min(),
                f"{key}.holm_second": t["p_holm"].nsmallest(2).iloc[-1], f"{key}.holm_max": t["p_holm"].max()})


def hac(out, key, fit):
    """Newey-West standard errors (small-sample correction) with Holm's correction"""
    ix = [i for i, c in enumerate(fit.params.index) if c.startswith("rok_")]
    errors = np.sqrt(np.diag(cov_hac(fit, nlags=HAC_LAGS, use_correction=True)))[ix]
    holm = multipletests(2 * stats.norm.sf(np.abs(fit.params.values[ix] / errors)), method="holm")[1]
    for i, p in zip(ix, holm):
        out[f"hac.{key}.holm.{fit.params.index[i][4:]}"] = p
    out.update({f"hac.{key}.holm_min": holm.min(), f"hac.{key}.holm_max": holm.max()})


def data_and_calendar(out, raw, hourly, daily):
    subtotal = [raw[c] == "00100" for c in ("@cat01", "@cat02", "@cat03")]
    everything = raw[~subtotal[1] & ~subtotal[2] & subtotal[0] & (raw["@cat04"] == "000000")]["$"]
    total = daily[daily["birth_place"] == "total"]
    births = int(everything[~everything.isin(["-", "…", "x", ""])].astype(int).sum())
    out.update({"births.with_unknown_hour": births, "births.unknown_hour": births - int(total["births"].sum()),
                "calendar.days_different_from_ephem": days_that_differ(total["date"].min(), total["date"].max()),
                "weekday_holidays": int((total["date"].map(jpholiday.is_holiday) & ~total["is_weekend"]).sum())})
    out.update({f"births.{p}": int(b) for p, b in daily.groupby("birth_place")["births"].sum().items()})
    out.update({"cells.subtotals": len(raw) - len(hourly), "cells.kept": len(hourly),
                "cells.no_such_date": len(hourly) - len(daily) * hourly["hour"].nunique(),
                "cells.no_such_date_births": int(hourly["births"].sum() - daily["births"].sum())})
    chinese = [m["date"] for m in cross_check_with_lunardate(total["date"].min(), total["date"].max())]
    out.update({"chinese.days": len(chinese), "chinese.pct": 100 * len(chinese) / len(total),
                "chinese.months": sum(d - datetime.timedelta(days=1) not in chinese for d in chinese)})


def primary_model(out, daily):
    """likelihood ratio test against Poisson, residual correlation, precision, holidays"""
    subset, X = prepare_model_data(daily, "total")
    y, fit = subset["births"], fit_negative_binomial(daily, "total")
    chi2 = 2 * (fit.llf - sm.Poisson(y, X).fit(disp=False, maxiter=200).llf)
    mu = fit.predict(X)
    pearson = ((y - mu) / np.sqrt(mu + fit.params["alpha"] * mu ** 2)).to_numpy()
    out.update({"lr.chi2": chi2, "lr.p": stats.chi2.sf(chi2, 1), "dw": durbin_watson(pearson),
                "lag1": np.corrcoef(pearson[1:], pearson[:-1])[0, 1]})
    error = np.mean([fit.bse[f"rok_{n}"] for _, n in DAYS])
    for name, alpha in (("single", .05), ("holm", .05 / len(DAYS))):
        out[f"detectable_pct.{name}"] = 100 * (1 - np.exp(-error * (stats.norm.isf(alpha / 2) + stats.norm.ppf(.8))))
    hac(out, "primary", fit)
    subset, X = holiday_split(daily, "total")
    split = sm.NegativeBinomial(subset["births"], X, loglike_method="nb2").fit(disp=False, maxiter=200)
    put_table(out, "nb.holiday_split", extract_rokuyo_results(split))
    weekday, weekend = split.params["holiday"], split.params["holiday"] + split.params["holiday_weekend"]
    out.update({"holiday.weekday_fewer_pct": 100 * (1 - np.exp(weekday)),
                "holiday.weekend_fewer_pct": 100 * (1 - np.exp(weekend))})


def randomization(out, sets, lunar):
    starts = random_starts(lunar)
    nulls = {k: NullModel(df, place, lunar) for k, (df, place) in sets.items()}
    for k, null in nulls.items():
        out.update({f"rand.{k}.{name}": v for name, v in randomization_test(null, starts).items()})
    for a, b in DIFFERENCES:
        out.update({f"diff.{a}.{b}.{name}": v for name, v in difference_test(nulls[a], nulls[b], starts).items()})
    daily = sets["primary"][0]
    for design in VARIANTS:
        p = randomization_test(NullModel(daily, "total", lunar, design), starts)["smallest"]
        out[f"variant.{design.__name__}"] = p
    found = [v for k, v in out.items() if k.startswith("variant.")]
    out.update({"variants.n": len(found), "variants.min": min(found), "variants.max": max(found),
                "variants.above_05": sum(v > .05 for v in found)})
    for k in CHECKED:
        for kind in ("spectrum", "blocks"):
            rates = false_alarm_rates(nulls[k], starts[:CHECK_CALENDARS], CHECK_SETS, kind, CHECK_SEED)
            out.update({f"alarm_pct.{k}.{kind}.{name}": 100 * v for name, v in rates.items()})


def other_calendar_of_2017(out, hourly):
    """The main results with the labels that qreki, uncorrected, gives the 30 days of 2017 (some calendars had them)."""
    with patch.object(rokuyo, "LUNAR_MONTH_FIXES", []):
        daily = add_calendar_labels(aggregate_daily(hourly))
        sets = day_sets(daily, hourly)
        lunar = lunar_table(daily["date"])
    starts = random_starts(lunar)
    for k in ("primary", "midwifery", "s2", "weekday"):
        df, place = sets[k]
        put_table(out, f"nb2017.{k}", extract_rokuyo_results(fit_negative_binomial(df, place)))
        out[f"rand2017.{k}.smallest"] = randomization_test(NullModel(df, place, lunar), starts)["smallest"]


def main():
    warnings.filterwarnings("ignore", category=FutureWarning)
    raw = fetch_estat_raw()
    hourly = parse_estat_raw(raw)
    daily = add_calendar_labels(aggregate_daily(hourly))
    out = {}
    data_and_calendar(out, raw, hourly, daily)
    sets = day_sets(daily, hourly)
    for k, (df, place) in sets.items():
        fit = fit_negative_binomial(df, place)
        put_table(out, f"nb.{k}", extract_rokuyo_results(fit))
        out[f"nb.{k}.n"] = int(fit.nobs)
        if k == "weekday":
            hac(out, k, fit)
    primary_model(out, daily)
    randomization(out, sets, lunar_table(daily["date"]))
    other_calendar_of_2017(out, hourly)
    out = {k: v.item() if isinstance(v, np.generic) else v for k, v in out.items()}
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(out, indent=1) + "\n", encoding="utf-8")
    print(f"{len(out)} values -> {OUT}")


if __name__ == "__main__":
    main()
