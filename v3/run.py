"""Births on Taian against the other rokuyo days, Japan 2015-2024. Reads v3/data/daily.csv; writes v3/results/results.json.
Usage (from the repository root): python -I -B v3/run.py"""
import json
from pathlib import Path
import numpy as np, pandas as pd
D = Path(__file__).resolve().parent; N, SEED = 20_000, 20261224; NAMES = ["Taian", "Shakku", "Sensho", "Tomobiki", "Senbu", "Butsumetsu"]
d = pd.read_csv(D / "data" / "daily.csv", parse_dates=["date"]); d["label"] = d.rokuyo.map({n: i for i, n in enumerate(NAMES)}); d["dow"] = d.date.dt.dayofweek; d["ym"] = d.date.dt.year * 12 + d.date.dt.month
starts = np.random.default_rng(SEED).integers(0, 6, (N, d.lunar_month.max() + 1))
assert d.groupby("lunar_month").apply(lambda x: ((x.label - x.lunar_day) % 6).nunique() == 1).all()  # labels run in order within each lunar month
weekday = (d.dow < 5) & (d.holiday + d.new_year + d.obon == 0); PARTS = {"ordinary_weekdays": weekday, "weekends_holidays": ~weekday, "all_days": weekday | True}
def dummies(v): return pd.get_dummies(pd.Categorical(v), drop_first=True, dtype=float).values

class Days:
    """Poisson model of the daily number without rokuyo; then one step gives the log ratio of one label to the other five."""
    def __init__(self, keep, col="births"):
        s = d[keep]; y = s[col].values.astype(float); kinds = np.where(s.new_year == 1, s.date.dt.strftime("%m%d"), np.where(s.obon == 1, "obon", np.where(s.holiday == 1, np.where(s.dow < 5, "holiday", "weekend holiday"), "")))
        X = np.column_stack([np.ones(len(s)), dummies(s.dow), dummies(s.ym), dummies(kinds)]); b = np.linalg.lstsq(X, np.log(y + 0.5), rcond=None)[0]
        for _ in range(100):
            mu = np.exp(X @ b); w = np.sqrt(mu)[:, None]; new = np.linalg.lstsq(X * w, (X @ b + (y - mu) / mu) * w[:, 0], rcond=None)[0]; done = np.abs(X @ (new - b)).max() < 1e-10; b = new
            if done: break
        else: raise RuntimeError("no convergence")
        mu = np.exp(X @ b); self.w = np.sqrt(mu); u, sv, _ = np.linalg.svd(X * self.w[:, None], full_matrices=False); self.A = u[:, sv > sv[0] * 1e-10]
        r = (y - mu) / mu * self.w; self.r = r - self.A @ (self.A.T @ r); self.s, self.n, self.total = s, len(s), int(y.sum())
        self.null = {}
    def step(self, L):
        R = L * self.w[:, None]; R = R - self.A @ (self.A.T @ R); return (self.r @ R) / (R * R).sum(0)
    def real(self, k): return self.step((self.s.label.values == k).astype(float)[:, None])[0]
    def random(self, k=0):
        if k not in self.null:
            lab = (starts[:, self.s.lunar_month.values] + self.s.lunar_day.values) % 6
            self.null[k] = np.concatenate([self.step((lab[i:i + 2000] == k).T.astype(float)) for i in range(0, N, 2000)])
        return self.null[k]
def out(b, z):
    lo, hi = np.percentile(z, [2.5, 97.5]); return {"ratio": np.exp(b), "ci": [np.exp(b - hi), np.exp(b - lo)], "p": (1 + (np.abs(z) >= abs(b) - 1e-12).sum()) / (len(z) + 1)}
def taian(m): return {**out(m.real(0), m.random()), "days": m.n, "taian_days": int((m.s.label == 0).sum()), "births": m.total}
def gap(a, b): return out(a.real(0) - b.real(0), a.random() - b.random())
M = {k: Days(v) for k, v in PARTS.items()}; R = {"days": len(d), "births": int(d.births.sum()), "unknown_hour": int(d.unknown_hour.sum()), "random_calendars": N, "lunar_months": int(d.lunar_month.max() + 1)}
R["parts"] = {k: taian(m) for k, m in M.items()}; R["weekdays_vs_weekends"] = gap(M["ordinary_weekdays"], M["weekends_holidays"])
R["each_label"] = {n: out(M["ordinary_weekdays"].real(i), M["ordinary_weekdays"].random(i)) for i, n in enumerate(NAMES)}
S = {c: Days(weekday, c) for c in ("daytime", "other_hours", "hospital", "clinic", "midwifery")}; R["weekday_groups"] = {c: taian(m) for c, m in S.items()}; R["daytime_vs_other_hours"] = gap(S["daytime"], S["other_hours"])
y = d.date.dt.year; R["sensitivity"] = {"2015_2019": taian(Days(weekday & (y < 2020))), "2020_2024": taian(Days(weekday & (y >= 2020))), "not_next_to_holiday": taian(Days(weekday & (d.next_to_holiday == 0)))}
R["mean_weekday_births"] = M["ordinary_weekdays"].total / M["ordinary_weekdays"].n
(D / "results" / "results.json").write_text(json.dumps(R, indent=1, default=float) + "\n")
print("wrote", D / "results" / "results.json")
