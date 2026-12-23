"""Table and figure of the paper from results/results.json. Usage (from the repository root): python -I -B v3/report.py"""
import json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path(__file__).resolve().parent / "results"; D = json.loads((R / "results.json").read_text()); P, G, S = D["parts"], D["weekday_groups"], D["sensitivity"]
def table(name, head, rows): (R / name).write_text("\n".join("| " + " | ".join(r) + " |" for r in [head, ["---"] * len(head)] + rows) + "\n")
ROWS = [("Ordinary weekdays", P["ordinary_weekdays"]), ("Weekends and holidays", P["weekends_holidays"]), ("All days", P["all_days"]), ("Ordinary weekdays, 9:00 to 16:59", G["daytime"]), ("Ordinary weekdays, 17:00 to 8:59", G["other_hours"]),
        ("Ordinary weekdays, hospitals", G["hospital"]), ("Ordinary weekdays, clinics", G["clinic"]), ("Ordinary weekdays, midwifery homes", G["midwifery"]), ("Ordinary weekdays, 2015 to 2019", S["2015_2019"]),
        ("Ordinary weekdays, 2020 to 2024", S["2020_2024"]), ("Ordinary weekdays not next to a holiday", S["not_next_to_holiday"])]
table("table1.md", ["Days and births", "Days", "Births", "Taian against the other five days, ratio (95% CI)", "P"],
      [[n, format(r["days"], ","), format(r["births"], ","), "%.3f (%.3f to %.3f)" % (r["ratio"], *r["ci"]), "< 0.001" if r["p"] < 0.001 else "%.2f" % r["p"] if r["p"] >= 0.01 else "%.3f" % r["p"]] for n, r in ROWS])
ORDER = ["Sensho", "Tomobiki", "Senbu", "Butsumetsu", "Taian", "Shakku"]
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False}); fig, ax = plt.subplots(figsize=(5.4, 2.8)); ax.axhline(0, color="0.6", lw=0.8)
for i, n in enumerate(ORDER):
    v = D["each_label"][n]; y, lo, hi = (100 * (x - 1) for x in (v["ratio"], *v["ci"])); c = "#c0502d" if n == "Taian" else "0.4"; ax.plot([i, i], [lo, hi], color=c, lw=1.5); ax.plot(i, y, "o", color=c, ms=6)
ax.set_xticks(range(6), ORDER); ax.set_ylabel("Births against the\nother five days (%)"); fig.tight_layout(); fig.savefig(R / "figure1.png", dpi=200)
