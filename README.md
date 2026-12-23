# Rokuyo and Daily Birth Patterns in Japan

A Negative Binomial Regression Analysis of 8.5 Million Births (2015–2024)

**Corrected and rewritten (December 2026).** The present version of the paper, its data, code and results are in [`v3/`](v3/README.md), and [`CORRECTIONS.md`](CORRECTIONS.md) lists what was corrected. The version first posted on SSRN (abstract 7083658) is kept under the tag `v1.0-as-posted`, and the corrected version of 11 December 2026 under `v2.0-corrected`.

Everything below this notice, and the files outside `v3/` other than `CORRECTIONS.md`, belong to those earlier versions and are kept unchanged for the record.

## Overview

This repository contains the analysis code and the manuscript of a study of rokuyo (六曜), the six-day auspiciousness cycle printed on Japanese calendars: do more babies arrive on Taian (大安), the most auspicious day, than on the other five days?

## Key Findings

- After adjustment for day of week, holidays, month, and year, births on the five other rokuyo days were 1.1–1.5% fewer than on Taian on weekdays; on weekends no difference was detected
- Averaged over all days, the difference was below 1%. The negative binomial regression did not detect it; a test that compares the real calendar with random ones did, so the result over all days depends on the method
- The reason is unknown: the data do not record the mode of delivery, and births on one of the five days (Tomobiki) were significantly fewer than on Taian in midwifery homes too, where no cesarean sections are performed

## Data

Daily births by hour and birth place from the vital statistics of Japan (e-Stat, statistical table ID 0003411915). The data are public but not included here. The first script downloads them through the e-Stat API, which needs a free application ID (https://www.e-stat.go.jp/api/): put it in a file named `.env` as `ESTAT_API_APPID=...`.

## How to Reproduce

Python 3.14.3 and the packages in `requirements.txt` (qreki, the Japanese lunar calendar, is installed from GitHub):

```
pip install -r requirements.txt
python data_loader.py          # downloads the data -> data/estat_raw.parquet
python exploratory.py          # descriptive statistics -> results/descriptive_stats.txt
python analysis.py             # primary and subgroup analyses -> results/main_analysis.txt
python sensitivity.py          # sensitivity analyses -> results/sensitivity.txt
python correction_checks.py    # the other numbers in the text (ten minutes) -> results/correction_checks.json
python tables.py               # results/tables.md, results/tables.tex
python plots.py                # Figures 1 to 4
python generate_pdf.py         # output/manuscript.pdf
python -m pytest tests
```

## Files

```
rokuyo.py, calendar_check.py               rokuyo labels, and a check of them with an independent calendar
randomization.py, randomization_check.py   calendar randomization test, and its false alarm rate
model_variants.py                          other ways of writing the calendar terms of the model
results/                                   output of the scripts
manuscript.md, output/manuscript.pdf       the paper
LITERATURE.md                              working notes made before the original posting
```
