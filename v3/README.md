# v3: analysis of the rewritten version

This folder holds the data, the analysis and the paper of the present version. The scripts, tables and figures outside `v3/`,
and `manuscript.md` at the top of the repository, belong to the earlier versions.

## Run

From the repository root, with Python 3.14 and the packages in `v3/requirements.txt`:

```
python -I -B v3/run.py &&
python -I -B v3/report.py &&
python -I v3/paper/build.py
```

`run.py` writes `results/results.json`. `report.py` makes the table and the figure. `paper/build.py` fills the numbers into
`paper/template.md` and writes the manuscript and its PDF.

## Data

`data/daily.csv` has one row per day from 2015 to 2024: births in total, from 9:00 to 16:59, at other hours, with unknown hour,
and by place; the rokuyo name; the lunar month (numbered from the first day) and day; and marks for holidays, New Year, Obon and
days next to a holiday. `build_data.py` made it from the e-Stat table 0003411915 of the Vital Statistics, which
`data_loader.py` downloads, with the packages in the `requirements.txt` at the top of the repository.
