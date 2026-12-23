"""Births per day by time and place from the e-Stat table 0003411915, with rokuyo labels and kinds of day, 2015-2024.
Usage (in the first version's environment): python -B build_data.py <repository> <out.csv>"""
import datetime as dt, sys
from pathlib import Path
import pandas as pd
repo, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve(); sys.path.insert(0, str(repo))
import jpholiday
from rokuyo import calc_rokuyo, get_lunar_date
r = pd.read_parquet(repo / "data" / "estat_raw.parquet"); n = lambda c: (r[c].astype(int) - 100) // 10
r = pd.DataFrame({"hour": n("@cat01"), "day": n("@cat02"), "month": n("@cat03"), "place": r["@cat04"], "year": r["@time"].str[:4].astype(int), "births": pd.to_numeric(r["$"], errors="coerce").fillna(0).astype(int)})
r = r[(r.day > 0) & (r.month > 0)]; r["date"] = pd.to_datetime(r[["year", "month", "day"]], errors="coerce"); assert r[r.date.isna()].births.sum() == 0; r = r.dropna(subset=["date"])
everyone = r[r.place == "000000"]; day = lambda x: x.groupby("date").births.sum()
c = pd.DataFrame({"births": day(everyone[everyone.hour == 0]), "daytime": day(everyone[everyone.hour.between(10, 17)]), "other_hours": day(everyone[everyone.hour.between(1, 9) | (everyone.hour > 17)])})  # hour codes start at 1 for 0:00
for name, code in (("hospital", "001100"), ("clinic", "001200"), ("midwifery", "001400")): c[name] = day(r[(r.place == code) & (r.hour == 0)])
c["unknown_hour"] = c.births - c.daytime - c.other_hours; d = [x.date() for x in c.index]; assert len(c) == 3653
c["rokuyo"] = [calc_rokuyo(x) for x in d]; ld = [get_lunar_date(x)[1] for x in d]; c["lunar_day"] = ld; c["lunar_month"] = [sum(1 for v in ld[1:i + 1] if v == 1) for i in range(len(ld))]
c["holiday"] = [int(jpholiday.is_holiday(x)) for x in d]; c["new_year"] = [int((x.month, x.day) in {(12, 29), (12, 30), (12, 31), (1, 1), (1, 2), (1, 3)}) for x in d]; c["obon"] = [int(x.month == 8 and 13 <= x.day <= 16) for x in d]
near = {x + dt.timedelta(days=k) for x in (y for y in (dt.date(2014, 12, 31) + dt.timedelta(days=i) for i in range(3656)) if jpholiday.is_holiday(y)) for k in (-1, 1)}
c["next_to_holiday"] = [int(x in near) for x in d]; c.to_csv(out); print(len(c), c[["births", "daytime", "other_hours", "unknown_hour", "hospital", "clinic", "midwifery"]].sum().to_dict())
