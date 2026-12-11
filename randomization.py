"""Calendar randomization test: is a rokuyo difference larger than a calendar without meaning would give?

Neighbouring days are alike (the residuals are autocorrelated), so the model's P values, which take the days as
independent, are wrong for a six-day cycle. Here the births stay as they are and the rokuyo calendar is made random:
in each lunar month the six labels run in their usual order, but the month starts at a random label. The same
statistics are computed for the real calendar and for N_CALENDARS random ones; P is the share of the calendars
(the real one included) with a statistic at least as large.

Each estimate is one Newton step from the negative binomial model without rokuyo.
"""

import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import stats

from analysis import prepare_model_data
from definitions import ROKUYO_NAMES, ROKUYO_REFERENCE
from rokuyo import get_lunar_date

N_CALENDARS = 99999
SEED = 20261211
DAYS = [(i, n) for i, n in ROKUYO_NAMES.items() if n != ROKUYO_REFERENCE]  # the five compared with Taian
MEAN = np.full(len(DAYS), 1 / len(DAYS))


def lunar_table(dates) -> pd.DataFrame:
    """Lunar day and running number of the lunar month for every date (consecutive days)."""
    dates = sorted(set(dates))
    day = np.array([get_lunar_date(d)[1] for d in dates])
    return pd.DataFrame({"day": day, "month": np.cumsum(day == 1)}, index=dates)


def random_starts(lunar: pd.DataFrame, n: int = N_CALENDARS, seed: int = SEED) -> np.ndarray:
    """n random calendars: the label on the day before the first of each lunar month."""
    return np.random.default_rng(seed).integers(0, 6, (n, lunar["month"].max() + 1))


class NullModel:
    """The paper's model without rokuyo for one set of days, ready to take any rokuyo calendar."""

    def __init__(self, df: pd.DataFrame, place: str, lunar: pd.DataFrame, design=prepare_model_data):
        subset, X = design(df, place)
        subset = subset.sort_values("date")
        X = X.loc[subset.index, [c for c in X if not c.startswith("rok_")]]
        y = subset["births"].to_numpy(float)
        model = sm.NegativeBinomial(y, X, loglike_method="nb2")
        fit = model.fit(disp=False, maxiter=500)
        if not fit.mle_retvals["converged"]:
            fit = model.fit(disp=False, maxiter=500, method="bfgs", start_params=fit.params, gtol=1e-4)
        if not fit.mle_retvals["converged"]:
            raise RuntimeError("the model without rokuyo did not converge")
        mu = fit.predict(X).to_numpy()
        self.sw = np.sqrt(mu / (1 + fit.params["alpha"] * mu))
        self.A = np.linalg.qr(X.to_numpy() * self.sw[:, None])[0]
        self.k = X.shape[1]
        self.r = self.project((y - mu) / mu * self.sw)
        self.labels = subset["rokuyo_index"].to_numpy()
        self.dates = subset["date"].to_numpy()
        self.day = lunar["day"].loc[self.dates].to_numpy()
        self.month = lunar["month"].loc[self.dates].to_numpy()

    def project(self, v):
        """Take out everything the other covariates explain."""
        return v - self.A @ (self.A.T @ v)

    def random_labels(self, starts):
        return (starts[self.month] + self.day) % 6

    def effects(self, labels, r=None):
        """Log rate ratios against Taian (5, or 5 x sets if r is a matrix), their covariance and the dummies."""
        R = self.project((labels[:, None] == np.array([i for i, _ in DAYS])) * self.sw[:, None])
        V = np.linalg.inv(R.T @ R)
        return V @ (R.T @ (self.r if r is None else r)), V, R


def statistics(b, V):
    """|z| of the five comparisons with Taian, the joint Wald statistic, |z| of Taian against the five together."""
    return np.abs(b) / np.sqrt(np.diag(V)), b @ np.linalg.solve(V, b), abs(MEAN @ b) / np.sqrt(MEAN @ V @ MEAN)


def share(real, random):
    return (1 + np.sum(np.asarray(random) >= real - 1e-12, axis=0)) / (len(random) + 1)


def step_down(z, zs):
    """Westfall-Young step-down P values of the five comparisons: the counterpart of Holm's correction."""
    order, p, last = np.argsort(-z), np.empty(len(z)), 0.0
    for k, j in enumerate(order):
        last = p[j] = max(last, share(z[j], zs[:, order[k:]].max(axis=1)))
    return p


def randomization_test(null: NullModel, starts: np.ndarray) -> dict:
    """P values of one set of days. 'smallest' is the planned question: does any of the five days differ from Taian?"""
    b, V, _ = null.effects(null.labels)
    z, w, c = statistics(b, V)
    draws = [null.effects(null.random_labels(s))[:2] for s in starts]
    zs, ws, cs = (np.array(x) for x in zip(*(statistics(*d) for d in draws)))
    p = step_down(z, zs)
    model_p = 2 * stats.norm.sf(zs)
    out = {"smallest": p.min(), "joint": share(w, ws), "taian_vs_rest": share(c, cs),
           "taian_vs_rest_rr": np.exp(MEAN @ b),
           "false_alarms_model_holm": np.mean(model_p.min(axis=1) * len(DAYS) < .05)}
    sd = np.std([d[0] for d in draws], axis=0)
    for j, (_, name) in enumerate(DAYS):
        out.update({f"rr.{name}": np.exp(b[j]), f"p.{name}": p[j], f"se_model.{name}": np.sqrt(V[j, j]),
                    f"sd_random.{name}": sd[j]})
    return {k: float(v) for k, v in out.items()}


def difference_test(one: NullModel, two: NullModel, starts: np.ndarray) -> dict:
    """Do two sets of days (or places) differ in their rokuyo rate ratios? The same random calendar is given to both."""
    def stat(la, lb):
        (ba, Va, _), (bb, Vb, _) = one.effects(la), two.effects(lb)
        z, w, c = statistics(ba - bb, Va + Vb)
        return z.max(), w, c, ba - bb
    real = stat(one.labels, two.labels)
    draws = [stat(one.random_labels(s), two.random_labels(s)) for s in starts]
    p = [share(real[k], np.array([d[k] for d in draws])) for k in range(3)]
    return {"smallest": float(p[0]), "joint": float(p[1]), "taian_vs_rest": float(p[2]),
            "ratio_of_rr": float(np.exp(MEAN @ real[3]))}
