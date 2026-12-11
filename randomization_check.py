"""Does each test ring in 5% of data sets without a rokuyo effect? Artificial births, the real calendar.

The artificial residuals start from the real ones with the estimated rokuyo differences taken out, and are made in
two ways that keep neighbouring days as alike as they are in the real data:
  spectrum  normal random numbers with the smoothed spectrum of the real residuals (same autocorrelation)
  blocks    the real residuals, each stretch of eight weeks taken from the same season of another year
The real calendar is close to a pure wave of 5.7 days, so it feels the strength of only a few frequencies. Both ways
draw that strength anew; keeping the one value that happened to be observed would bend the rates.
"""

import datetime

import numpy as np
from scipy import stats

from randomization import DAYS, NullModel

HAC_LAGS = 7
WEEK = datetime.timedelta(days=7)
BLOCK_DAYS = 56
SMOOTH = 61  # frequencies averaged: about 0.008 cycles per day on either side


def spectrum_residuals(r, n, rng):
    power = np.abs(np.fft.rfft(r)) ** 2
    half = SMOOTH // 2
    around = np.pad(power, half, mode="reflect")
    smooth = np.convolve(around, np.full(SMOOTH, 1 / SMOOTH), "valid")
    noise = np.fft.rfft(rng.standard_normal((n, len(r))), axis=1) / np.sqrt(len(r))
    return np.fft.irfft(noise * np.sqrt(smooth), len(r), axis=1).T


def same_weekday(date, year, known):
    """The date of another year closest to this one with the same day of the week."""
    there = datetime.date(year, date.month, min(date.day, 28) if date.month == 2 else date.day)
    there += datetime.timedelta(days=(date.weekday() - there.weekday() + 3) % 7 - 3)
    return next(d for d in (there, there + WEEK, there - WEEK) if d in known)


def block_residuals(dates, r, n, rng):
    row = {d: i for i, d in enumerate(dates)}
    years = sorted({d.year for d in dates})
    table = np.array([[row[same_weekday(d, y, row)] for d in dates] for y in years])
    own = np.array([d.year - years[0] for d in dates])
    block = np.array([(d - dates[0]).days // BLOCK_DAYS for d in dates])
    out = np.empty((len(r), n))
    for s in range(n):
        step = rng.integers(1, len(years), block[-1] + 1)[block]
        out[:, s] = r[table[(own + step) % len(years), np.arange(len(r))]]
    return out


def hac_holm_rate(null, b, V, R, E):
    """Newey-West (7 lags, small-sample correction) with Holm's correction, one data set per column of E."""
    n, hits = len(E), 0
    for s in range(E.shape[1]):
        S = R * (E[:, s] - R @ b[:, s])[:, None]
        M = S.T @ S
        for lag in range(1, HAC_LAGS + 1):
            G = S[lag:].T @ S[:-lag]
            M += (1 - lag / (HAC_LAGS + 1)) * (G + G.T)
        se = np.sqrt(np.diag(V @ M @ V) * n / (n - null.k - len(DAYS)))
        hits += 2 * stats.norm.sf(np.abs(b[:, s] / se).max()) * len(DAYS) < .05
    return hits / E.shape[1]


def false_alarm_rates(null: NullModel, starts, n_sets: int, kind: str, seed: int) -> dict:
    rng = np.random.default_rng(seed)
    b, V, R = null.effects(null.labels)
    r = null.r - R @ b
    observed = (np.abs(b) / np.sqrt(np.diag(V))).max()
    E = spectrum_residuals(r, n_sets, rng) if kind == "spectrum" else block_residuals(null.dates, r, n_sets, rng)
    E = null.project(E)

    def largest(labels):
        b, V, R = null.effects(labels, E)
        return (np.abs(b) / np.sqrt(np.diag(V))[:, None]).max(axis=0), b, V, R
    real, b, V, R = largest(null.labels)
    count = np.ones(n_sets)
    for s in starts:
        count += largest(null.random_labels(s))[0] >= real
    return {"randomization": float(np.mean(count / (len(starts) + 1) <= .05)),
            "model_holm": float(np.mean(2 * stats.norm.sf(real) * len(DAYS) < .05)),
            "hac_holm": float(hac_holm_rate(null, b, V, R, E)),
            "as_large_as_real": float(np.mean(real >= observed))}
