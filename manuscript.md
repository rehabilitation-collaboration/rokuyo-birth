# Rokuyo and Daily Birth Patterns in Japan: A Negative Binomial Regression Analysis of 8.5 Million Births (2015–2024)

**Running title:** Rokuyo and birth patterns in Japan

**Mizuki Shirai, MHS**

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

**Corresponding author:** Mizuki Shirai, rehabilitation.collaboration@gmail.com

**ORCID:** 0009-0005-3615-0670

## Abstract

**Background:** Rokuyo is a six-day auspiciousness cycle deeply embedded in Japanese culture, with documented effects on behaviors such as hospital discharge timing and wedding scheduling. While auspicious-day preferences have been linked to cesarean section rates in Taiwan and to birth timing in China, no study has examined whether rokuyo affects daily birth patterns in Japan.

**Methods:** We conducted a retrospective ecological study using national vital statistics from Japan's e-Stat system (2015–2024; 8,547,321 births with a known hour of birth across 3,653 days). Negative binomial regression estimated rate ratios (RR) for each rokuyo day relative to Taian (most auspicious), adjusting for day-of-week, national holidays, month, and year trend. Subgroup analyses stratified by birth place (hospital, clinic, midwifery home). Five sensitivity analyses excluded holiday-adjacent days or special periods (New Year, Golden Week, Obon) and examined weekdays and weekends, daytime and nighttime, and two 5-year blocks. Holm correction was applied for multiple comparisons. Because simulations suggested that the regression P-values were too large (except in midwifery homes), this corrected version adds a test, chosen after the original results were known, that compares the real rokuyo calendar with 99,999 random ones.

**Results:** Over all days, the five other rokuyo days had 0.7–0.9% fewer births than Taian (RR 0.991–0.993). The regression detected no difference (corrected P=0.17–0.24), but the randomization test did (P=0.034 for the largest of the five differences). On weekdays all five differences (1.1–1.5%; 95% confidence intervals [CIs] spanning 0.1–2.5%) were significant in both tests (all corrected P<0.03); on weekends none was detected (RR 1.001–1.005; 95% CIs spanning 0.991–1.016). Over all days, the regression also found differences when holiday-adjacent days or special periods were excluded. On weekdays the differences were larger for daytime births (1.7–2.3%) than for nighttime births (0.6–0.8%; P=0.001). In midwifery homes, where cesarean sections are not performed, births on Tomobiki were 4.2% fewer than on Taian (corrected P=0.048). Day-of-week effects were far larger (Sunday RR=0.647 vs. Monday).

**Conclusions:** On weekdays, after adjustment for day of week, holidays, month, and year, slightly more births occur on Taian than on the other rokuyo days (a difference of 1.1–1.5%); on weekends, no difference was detected. Averaged over all days, the difference is below 1%, and whether it is detected depends on the method. This is compatible with some deliveries being scheduled on Taian, but the mode of delivery was not measured, and births on one of the five days (Tomobiki) were fewer in midwifery homes too, so the reason remains unknown. The difference is much smaller than those reported for hospital discharges (34% more on Taian than on Butsumetsu) or weddings.

**Keywords:** rokuyo, six-day calendar, birth timing, Japan, superstition, negative binomial regression, cultural beliefs

---

## Correction Notice

This is a corrected version, prepared on December 11, 2026, of the paper first posted on SSRN on July 13, 2026 (abstract ID 7083658). The original version is preserved in the public repository under the tag v1.0-as-posted. The labels C01 to C32 number the individual corrections. Except for numbers taken or calculated from other sources, the numbers in this version are computed from the e-Stat data with the scripts in the public repository.

**Conclusions.** The original version concluded that rokuyo had no significant effect over all days and that the weekday effect was "detectable only when scheduled deliveries are possible". The conclusion is now that slightly more births occur on Taian on weekdays, that the result over all days depends on the method, and that the reason is unknown. The original version warned that its P-values might be too small; simulations suggest that they are too large, except in midwifery homes, and a test that is less affected has been added (C01). It also stated that the non-significant result was robust to HAC standard errors, under which one difference is in fact significant (C02). Its abstract left out two sensitivity analyses that found significant differences over all days (C03); one of them had been dismissed as unreliable because of a convergence warning, although its estimates were sound (C04). It inferred a mechanism, scheduled deliveries, that was not measured (C05); it stated without a test that the difference disappeared on weekends, at nighttime, and in midwifery homes (C06); it described the weekday difference as masked by day-of-week variation, for which the primary analysis already adjusts (C07); it attributed the small size of the difference to the medical management of childbirth without evidence (C08); and it overstated the precision of the primary analysis (C09).

**Data and computation.** The rokuyo labels of 30 days in 2017 were wrong (C10); with them corrected, one difference in midwifery homes and three in analysis S2 become significant. The discrepancies from the Chinese calendar, cited as support for the labels, were described as lying near lunar month boundaries but fill whole lunar months (C11). One day that S1 should have excluded was included (C12). The text did not say that the weekdays in S3 include public holidays (C13), or that the holiday effect differs between weekdays and weekends (C14). The dataset was called complete although births at an unknown hour and births of foreign nationals are not in it (C15); the records dropped in parsing were subtotals, not zero counts (C16); the totals by birth place (C17) and two values that had been rounded twice (C18) were wrong. Negative binomial regression was not chosen because of the likelihood ratio test, and the code for that test and for the HAC standard errors was not in the repository, which now contains it (C19). The year was centered at 2020, not 2019.5 (C20); the statsmodels version was wrong (C21); the source of qreki and the application ID needed for the data were not mentioned (C22); and Tables 1–3 were missing from the paper (C23).

**Sources and declarations.** The share of weddings on Butsumetsu was another company's figure for marriage registrations (C24), and the resulting percentages contradicted each other (C25); two effects were placed between extremes that they exceed (C26). Results of [3] that do not fit the proposed mechanism were left out (C27). The cost in [6], the Ghost Month difference in [9], and the statement that [1] was the largest analysis were wrong (C28); the explanation of the difference from Taiwan contradicted [9] (C29); and the figure attributed to [8] and the cesarean rates could not be traced to the sources named (C30). The studies from Taiwan, cited for an effect on birth timing, measured cesarean rates, and the decrease in births in 1966 was misquoted from [11]. The ethics statement cited a provision that does not exist (C31), the disclosure of AI use named the wrong model and omitted AI reviews (C32), and the author contributions did not say which parts were produced by Claude.

End of Correction Notice

---

## Introduction

Daily birth counts in Japan are not uniformly distributed across the calendar. Sassa et al. (2024) examined 21.9 million birth records from 1979 to 2018 and demonstrated pronounced day-of-week patterns: births peak on Tuesday through Friday and drop sharply on weekends and public holidays [1]. Morita et al. (2002) reported similar findings for 1998, showing that maternity homes—where cesarean sections and drugs to induce labor are not used—exhibited no day-of-week variation, suggesting that the weekly cycle reflects medical scheduling rather than biological labor rhythms [2]. Takahashi et al. (2014) extended these observations to a 30-year series (1981–2010): the weekday–weekend gap became more distinct in hospitals, whereas in clinics births on Sundays and holidays rose slightly after the mid-1990s. Births on specific dates such as April 1 (school-year entry cutoff) were unusually few, for which the authors considered false reporting of birth dates as well as avoidance of medical intervention [3, 4].

Rokuyo (六曜) is a six-day auspiciousness cycle that has been integrated into the Japanese calendar since the Edo period. The cycle assigns each day one of six labels: Taian (大安, "great peace," the most auspicious), Tomobiki (友引, "friend-pulling"), Sensho (先勝, "first win"), Senbu (先負, "first loss"), Shakku (赤口, "red mouth"), and Butsumetsu (仏滅, "Buddha's death," the most inauspicious). These labels are determined by the lunar calendar: (lunar month + lunar day) mod 6, cycling every six days with resets at lunar month boundaries. Despite its origins in Chinese divination, rokuyo has no extant practice in modern China and is unique to Japanese culture. A 2023 survey by NEXER and Saihokaku found that approximately half (47.7%) of Japanese adults consider rokuyo in daily life, with a higher proportion (59.3%) considering it when scheduling ceremonies [5]. This cultural awareness is reflected in measurable behavior: Hira et al. (1998) demonstrated that hospital discharge rates at Kyoto University Hospital were 34% higher on Taian than on Butsumetsu (25.8 vs. 19.3 discharges/day), with an estimated excess cost of ¥7.4 million a year [6]. In nationwide surveys of newlyweds for 2022–2024, 5.8–9.6% of those who held a ceremony reported that it was on Butsumetsu [7], that is, 7.5–12.0% of those who reported its rokuyo, against 16.7% under a uniform distribution.

The possibility that auspicious-day preferences influence birth timing has been studied in other East Asian contexts. Lo (2003) found that cesarean sections in Taiwan were significantly more likely on auspicious days [8]. Lin et al. (2006) showed that cesarean rates in Taiwan during Ghost Month (the seventh lunar month) were about 3.3 percentage points below the monthly mean (2.4 after adjustment), with the effect concentrated among younger women who had greater discretion over delivery mode [9]. Most directly relevant, Huang et al. (2020) found a 3.9% excess in daily births on numerologically auspicious days in Guangdong Province, China, driven primarily by cesarean sections [10].

Japan itself provides a historical precedent for superstition-driven birth-count changes at an extreme scale. Kaku (1975) documented that the Hinoeuma year of 1966 (Fire Horse, 丙午)—believed to produce women of dangerous temperament—saw a decrease of about 463,000 births, a sharp departure from the trend, due partly to contraception and partly to induced abortion [11]; births were 25% fewer than in the previous year [17]. The superstition has also been studied among Japanese in California and Hawaii [12]. This event demonstrates that Japanese reproductive behavior is responsive to calendar-based beliefs, although the Hinoeuma cycle (once per 60 years) is fundamentally different in periodicity from rokuyo (every 6 days).

Despite the documented influence of rokuyo on other health-related behaviors and the reported effects of auspicious-day beliefs on deliveries in other East Asian populations, no study has examined whether rokuyo affects daily birth patterns in Japan. This study addresses that gap using 10 years of national vital statistics data, with a particular focus on distinguishing scheduled from unscheduled deliveries through stratification by birth place and time of day.

---

## Methods

### Study Design

We conducted a retrospective ecological study using population-level birth data from Japan's national vital statistics system to test whether daily birth counts differ across the six rokuyo days.

### Data Source

Data were obtained from the Japanese Ministry of Health, Labour and Welfare Population Dynamics Statistics (保管統計表 出生7, statistical table ID 0003411915) via the e-Stat API. The dataset covers January 1, 2015 to December 31, 2024 (10 years, 3,653 days) and contains daily birth counts stratified by birth place (hospital, clinic [診療所], midwifery home [助産所], home, and other) and hour of birth (0–23). It counts births of Japanese nationals. Births at an unknown hour are not in the hourly cells, so 2,104 of the 8,549,425 births are left out. All data are publicly available and fully aggregated; no individual-level records were accessed. The raw dataset comprised 624,000 records. Of these, 88,320 were subtotals over hours, days or months and were dropped. The remaining 535,680 cells, zero counts included, were aggregated to 21,918 daily observations (3,653 days × the five birth places and their total), except for 9,648 cells for dates that do not exist, all without births.

### Rokuyo Calculation

Each date was assigned a rokuyo label using the Japanese traditional calendar (旧暦). The solar-to-lunar conversion was performed using the qreki algorithm, which implements the Japanese lunisolar calendar system (as distinct from the Chinese agricultural calendar). The rokuyo index was calculated as (lunar month + lunar day) mod 6, mapped to Taian (0), Shakku (1), Sensho (2), Tomobiki (3), Senbu (4), and Butsumetsu (5). qreki starts one lunar month a day late (the new moon of February 26, 2017 fell two minutes before midnight, Japan time [14]); we corrected the labels of those 30 days (February 26 to March 27, 2017). Both versions of these labels had circulated before the corrected one prevailed in 2016 [16], so the main analyses were also run with the uncorrected labels. The corrected labels agree on all 3,653 days with a calendar computed independently with PyEphem. They differ from the Chinese calendar of the Python lunardate library on 119 days (3.26%), which make up four whole lunar months.

### Statistical Analysis

The primary analysis used negative binomial regression to model daily birth counts:

> log(E[births_d]) = β₀ + β_rokuyo × Rokuyo(d) + β_dow × DOW(d) + β_holiday × Holiday(d) + β_month × Month(d) + β_year × Year(d)

where Rokuyo(d) was represented by five dummy variables (reference: Taian), DOW(d) by six dummy variables (reference: Monday), Holiday(d) was a binary indicator for national holidays (defined by the Japanese national holiday law; weekends were captured by DOW dummies), Month(d) by 11 dummy variables (reference: January), and Year(d) as a centered linear trend (centered at 2020). Negative binomial regression was planned from the start; a likelihood ratio test against Poisson regression, run later, confirmed overdispersion (P<0.001). The covariate set follows established precedent from prior studies of Japanese birth patterns [1–3]. All tests were two-sided. Statistical significance was set at α = 0.05. The Durbin-Watson statistic was computed on Pearson residuals to assess temporal autocorrelation.

Rate ratios (RR = exp(β)) with 95% confidence intervals were calculated for each rokuyo day relative to Taian. Holm correction was applied independently within each analysis to the five pairwise rokuyo comparisons (reference: Taian) to control the family-wise error rate. No a priori power calculation was performed. With the standard errors of the primary analysis, a single comparison detects a difference with a probability of 80% only if it is at least 1.2% (1.5% at the strictest Holm threshold).

### Calendar Randomization Test

The regression treats days as independent, but the residuals of neighboring days are correlated. This version therefore adds a test, chosen after the original results were known. The births stay as they are, and the rokuyo calendar is made random: in each lunar month the six labels run in their usual order, but start at a random label. The five comparisons with Taian are computed for the real calendar and for 99,999 random ones (one Newton step from the regression without rokuyo). P is the share of all these calendars in which the largest of the five standardized differences is at least as large as in the real calendar; a step-down procedure on the same statistic gives corrected P-values for single days. Two other statistics are tested in the same way: the five differences jointly, and Taian against the average of the five other days (Table 4). To compare two groups of days or places, the same calendars are given to both. For all days, for each birth place, and for weekdays and weekends, the share of false alarms among the five comparisons with Taian was measured, with the same one-step estimates, in 10,000 artificial data sets without rokuyo differences, made in two ways: normal residuals with the smoothed spectrum of the real residuals, and real residuals taken in eight-week stretches from other years.

### Subgroup Analysis

Planned subgroup analyses were repeated separately for three birth place categories: hospitals (病院), clinics (診療所), and midwifery homes (助産所). Midwifery homes serve as a negative control because cesarean sections cannot be performed in these facilities, eliminating scheduled surgical delivery as a potential mechanism for rokuyo-driven birth timing.

### Sensitivity Analyses

Five planned sensitivity analyses assessed the robustness of the primary findings:

1. **Holiday-adjacent exclusion (S1):** Removed days within ±1 day of a national holiday (N=3,203 remaining days) to eliminate potential confounding by holiday-adjacent scheduling shifts.
2. **Special period exclusion (S2):** Removed New Year (December 29–January 3), Golden Week (April 29–May 5), and Obon (August 13–16) (N=3,483 remaining days).
3. **Weekday/weekend stratification (S3):** Separate models for weekdays only (Monday–Friday, N=2,609 days) and weekends only (Saturday–Sunday, N=1,044 days). The weekdays include 146 public holidays; in this version, a model without them was also fitted.
4. **Daytime/nighttime stratification (S4):** Births during 9:00–16:59 (proxy for scheduled deliveries) versus all other hours, aggregated to daily totals; in this version also for weekdays only.
5. **Temporal trend (S5):** Separate models for 2015–2019 (N=1,826 days) and 2020–2024 (N=1,827 days).

### Ethical Considerations

This study used exclusively publicly available, fully aggregated population-level data from the e-Stat system. No individual-level data were accessed. Under the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022 and 2023), research utilizing only existing information that is not information relating to an individual is not subject to the Guidelines (Chapter 1, Part 3, 1.C(ii)). Therefore, ethics committee review was not required, and no institutional review board approval or waiver was sought. This study was conducted in accordance with the principles of the Declaration of Helsinki where applicable to research using aggregate data.

### Software

All analyses were performed using Python 3.14.3 with pandas 3.0.1, NumPy 2.4.3, SciPy 1.17.1, statsmodels 0.14.6, qreki 0.6.1 (https://github.com/fgshun/qreki_py, commit b42abe2), jpholiday 1.0.3, and matplotlib 3.10.8; downloading the data from the e-Stat API requires a free application ID. Analysis code is available at https://github.com/rehabilitation-collaboration/rokuyo-birth.

---

## Results

### Study Population

The dataset comprised 8,547,321 live births over 3,653 days (January 1, 2015 to December 31, 2024), with a mean of 2,339.8 births per day (standard deviation [SD] 535.9; range 1,063–3,679). Each rokuyo day occurred 607–611 times over the study period, confirming near-uniform distribution (expected: 609 each).

### Descriptive Statistics

Mean daily births showed minimal variation across rokuyo days: Taian 2,346.1, Senbu 2,350.5, Tomobiki 2,343.0, Butsumetsu 2,337.5, Sensho 2,337.3, and Shakku 2,324.5 (Table 1, Figure 1). Before adjustment, the mean was thus highest on Senbu rather than Taian. The maximum difference from the Taian mean was 0.92% (Shakku), compared with a 68.4% range across days of the week (Tuesday 2,732.8 vs. Sunday 1,622.9). In the rokuyo × day-of-week heatmap (Figure 2), day-of-week variation dominated the data structure.

By birth place, the variation was similarly small in hospitals (mean 1,258.7–1,276.1/day; total 4,634,369 births) and clinics (1,050.0–1,058.4/day; total 3,854,137 births). Midwifery homes had substantially lower volumes (mean 12.4–12.9/day; total 46,304 births).

### Primary Analysis

Negative binomial regression of total daily births showed no statistically significant rokuyo difference after Holm correction (Table 2, Figure 3). The rate ratios were between 0.991 and 0.993 relative to Taian, that is, 0.7–0.9% fewer births, with Holm-corrected P-values ranging from 0.17 to 0.24. The model converged normally with mild overdispersion (negative binomial [NB] dispersion α=0.0056; likelihood ratio test vs. Poisson: χ²=33,128, df=1, P<0.001; AIC=48,257; BIC=48,418; log-likelihood=−24,102). The Durbin-Watson statistic for Pearson residuals was 1.16, indicating positive temporal autocorrelation.

This autocorrelation appears to make the regression P-values too large. In the artificial data without rokuyo differences, some Holm-corrected P fell below 0.05 in only 0.9% and 0.4% of the data sets (for the two ways of making them), and with Newey-West heteroscedasticity- and autocorrelation-consistent (HAC) standard errors (7 lags) in 2.4% and 1.6%; the randomization test came closest to 5% (5.4% and 3.8%). The regression P-values also appeared too large in hospitals, in clinics, on weekdays, and on weekends (false alarms in 0.2–2.9%), but about right in midwifery homes (3.7% and 4.8%). By the randomization test, the largest of the five differences was significant (P=0.034): births were fewer than on Taian on Shakku (corrected P=0.034). Sensho was at the limit of significance (P=0.051), and the other three days did not differ detectably (P=0.07–0.08). With HAC standard errors, only Shakku was significant (Holm P=0.037). This evidence is not strong: a randomization test of the five differences jointly gave P=0.10, whereas one of Taian against the five other days together gave P=0.004; and under six other ways of modeling year, season, and holidays, P for the largest difference ranged from 0.002 to 0.070 and exceeded 0.05 in two.

In contrast, day-of-week effects were far larger: the Tuesday peak (RR=1.090, 95% CI 1.079–1.100; P<0.001) represented a +9.0% deviation from Monday, compared to a maximum rokuyo deviation of 0.9%, while Sunday births were 35.3% lower (RR=0.647, 95% CI 0.641–0.653; P<0.001). The national holiday effect was RR=0.715 (0.707–0.724; P<0.001), an average of a 34.2% reduction on weekdays and 5.0% on weekends; in a regression with separate terms for the two, Senbu differed from Taian (Holm P=0.041).

### Subgroup Analysis by Birth Place

In hospitals, births were fewer on Shakku (RR=0.989, uncorrected P=0.035) and Sensho (RR=0.990, P=0.045) than on Taian, but not after Holm correction (all Holm P>0.17); the randomization test gave P=0.036 for the largest difference (Table 2). Clinic births showed a uniform pattern with RRs of 0.992–0.993 (all Holm P>0.35; randomization P=0.088 for the largest difference, but P=0.005 for Taian against the other days together). In midwifery homes—the negative control—births on Tomobiki were fewer than on Taian (RR=0.958; Holm P=0.048; randomization P=0.042); the other four days did not differ significantly (all Holm P>0.21). The estimates are imprecise (mean 12.7 births/day), and no difference between midwifery homes and hospitals was detected (P=0.15), so the negative control does not show that rokuyo differences are absent where cesarean sections are not performed.

### Sensitivity Analyses

Table 3 shows the sensitivity analyses.

**Weekday/weekend stratification (S3):** On weekdays, all rokuyo days showed significantly fewer births than Taian (RR 0.985–0.989, 95% CIs spanning 0.975–0.999; all Holm-corrected P<0.03), also with HAC standard errors (all Holm P<0.022) and in the randomization test (P=0.001 for the largest difference). Without the 146 weekday holidays, Tomobiki was no longer significant in the regression (Holm P=0.051; the other four, P<0.03). On weekends, no rokuyo difference was detected (RR 1.001–1.005, 95% CIs spanning 0.991–1.016; all Holm P=1.0). The weekday and weekend differences differed from each other for the largest of the five (P=0.026) and for Taian against the other days together (P=0.003), but not jointly (P=0.10). The weekday differences are larger than those over all days because the latter include the weekends, on which no difference was found.

**Holiday-adjacent exclusion (S1):** After removing days within ±1 of national holidays, all rokuyo days showed significantly fewer births than Taian, with weekends included (RR 0.987–0.991; all Holm P<0.02).

**Special period exclusion (S2):** After removing New Year, Golden Week, and Obon, four rokuyo days showed significantly fewer births than Taian, with weekends included (RR 0.990–0.992; Holm P=0.036–0.042); the fifth was Sensho (Holm P=0.056).

**Daytime/nighttime stratification (S4):** Over all days, neither daytime births (9:00–16:59) nor nighttime births differed significantly in the regression (Holm P>0.08 and P=1.0); in the randomization test, daytime births did (P=0.028; nighttime P=0.36), but the two did not differ detectably for the largest difference (P=0.055) or jointly (P=0.17), only for Taian against the other days together (P=0.016). On weekdays, the differences were 1.7–2.3% for daytime births (all Holm P<0.02) and 0.6–0.8% for nighttime births (all Holm P>0.23; randomization P=0.067 for the largest difference, P=0.19 jointly, and P=0.008 for Taian against the other days together), and larger for daytime births (P=0.001).

**Temporal trend (S5):** Neither the 2015–2019 nor 2020–2024 period showed significant rokuyo differences independently in the regression (all Holm P>0.22; randomization P=0.38 and P=0.048), and the two periods did not differ detectably (P=0.65; Figure 4).

**Uncorrected labels of 2017:** With the uncorrected labels for the 30 days of 2017, the results were similar over all days (randomization P=0.044) and on weekdays (all Holm P<0.03), but Tomobiki in midwifery homes was no longer significant (Holm P=0.080), and in S2 only Senbu was (Holm P=0.038).

---

## Discussion

### Principal Findings

This study found slightly more births on Taian, the most auspicious day of the Japanese six-day calendar, than on the other rokuyo days after adjustment for day of week, holidays, month, and year. On weekdays the difference was 1.1–1.5%, found by the planned regression and by the randomization test alike; on weekends no difference was found. Averaged over all days, the difference was below 1%. There the planned regression, which appears conservative in these data, found no significant difference, and the randomization test found one, so whether a difference is detected depends on the method. For nighttime births on weekdays, only the comparison of Taian with the five other days together was significant. In midwifery homes, births were significantly fewer on Tomobiki alone.

### Interpretation

Some fraction of scheduled deliveries may be timed to coincide with auspicious days. The weekday difference (about 1–1.5%) is, however, substantially smaller than those observed in other domains. Hira et al. (1998) found a 34% increase in hospital discharges on Taian relative to Butsumetsu [6], and ceremonies on Butsumetsu were 28–55% fewer than expected in wedding surveys [7]. The unpredictability of labor onset, clinical indications for delivery timing, and the limited flexibility of operating room schedules may explain the smaller difference in births, but we did not examine the reason.

### Comparison with East Asian Studies

The rokuyo difference on weekdays (RR≈0.985–0.989) is smaller than the 3.9% excess of births on auspicious days that Huang et al. (2020) found in Guangdong, China, driven primarily by cesarean sections [10]. The studies in Taiwan measured cesarean rates rather than numbers of births, so their results—cesarean sections more likely on auspicious days [8] and less frequent in Ghost Month [9]—cannot be compared directly in size.

If such preferences do affect births less in Japan than elsewhere in East Asia, two factors may contribute. First, the cesarean section rate in Japan (21.6% of deliveries in 2020 [15]) is lower than in Taiwan (a mean of 34.6% in 1997–2003 [9]), which may limit the scope for choosing the day of birth. Second, rokuyo is a rotating six-day cycle with relatively weak normative pressure compared to the Chinese zodiac or Ghost Month—the latter involves a belief that it is dangerous to be in hospital or have surgery during that month [9].

### Scheduled Deliveries as a Possible Pathway

Scheduled deliveries, that is, inductions and cesarean sections timed with rokuyo in mind, would fit two findings: the difference was found on weekdays and not on weekends, and on weekdays it was larger for daytime births. This remains a conjecture, because the e-Stat data do not record whether a delivery was scheduled, and other observations do not point the same way. In midwifery homes, where neither cesarean sections nor drugs to induce labor are used [2], births on Tomobiki were significantly fewer than on Taian (4.2%); on the five days together they were 2.2% fewer, although not significantly so (randomization P=0.078), compared with 0.9% in hospitals. Deliveries can also be scheduled on weekends: in clinics, births on Saturdays are distributed over the day much as on weekdays [2]. Finally, Takahashi et al. (2014) found that the weekday–weekend gap became more distinct in hospitals but not in clinics. They suggested that some birth dates had been adjusted through medical intervention to meet mothers' wishes, but considered cesarean sections chosen for the date to be extremely rare and suggested that, since the mid-1990s, mothers had mostly avoided intervention on particular dates [3].

### The Rokuyo Effect in Historical Context

Superstition-related differences in Japan vary widely in size: 1.1–1.5% for births by rokuyo on weekdays, a 25% decline in births in the Hinoeuma (Fire Horse) year of 1966 [17], 34% for hospital discharge [6], and 28–55% for weddings [7]. Part of this range may reflect how freely the date can be chosen, but we did not examine this.

### Strengths and Limitations

This study has several strengths. First, it uses nationwide data on over 8.5 million births across 10 years. Second, the negative binomial regression framework simultaneously adjusts for the major confounders of day-of-week, holiday, month, and year. Third, the stratified analyses (weekday/weekend, daytime/nighttime, birth place) provide insight beyond a simple association test. Fourth, the rokuyo labels agree on every day with a calendar computed independently.

Several limitations should be noted. First, this is an ecological study; we cannot identify which individual births were deliberately scheduled based on rokuyo considerations. Individual-level survey data linking rokuyo beliefs to delivery preferences would provide stronger evidence. Second, the data cover 2015–2024 only; extending to earlier decades (1980–2014) would increase power and enable secular trend analysis over a longer period. Third, we cannot directly distinguish elective cesarean sections from medically indicated ones, as the e-Stat data do not include delivery mode. The birth-place stratification (midwifery home as negative control) only partially addresses this limitation, because the daily counts there are small. Fourth, the randomization test was added, and the weekday analysis made central, after the results were known; neither has been confirmed in other data. Fifth, the result over all days depends on how holidays and seasons are modeled (see Primary Analysis). Sixth, we did not have data on the reasons for cesarean section scheduling, and cannot exclude the possibility that rokuyo preferences operate through informal conversations between patients and physicians that are not captured in administrative data. Seventh, the e-Stat data are national aggregates with no regional stratification; regional variation in rokuyo adherence (e.g., urban vs. rural areas) and hospital-level differences in scheduling practices could not be examined. Eighth, the temporal autocorrelation of the residuals (Durbin-Watson statistic 1.16) appears to make the regression P-values conservative for the six-day cycle rather than anti-conservative, except in midwifery homes, although this was checked only with one-step estimates; the randomization test, in turn, is not exact (false alarms in the artificial data ranged from 1.1% on weekends to 6.2% in midwifery homes) and was not checked in the other analyses.

### Public Health Implications

Our findings suggest that rokuyo beliefs, while culturally significant, do not materially alter the distribution of births across the calendar. The 1.1–1.5% weekday difference is too small to affect obstetric resource allocation or staffing. This contrasts with the substantial day-of-week effect (Sunday births 35% lower than Monday), which has direct implications for weekend obstetric staffing, and the holiday effect (34.2% reduction on weekdays), which affects holiday coverage planning. Whether rokuyo leads to medically unnecessary interventions cannot be judged from these data, which do not include the mode of delivery.

---

## References

[1] Sassa M, Kinoshita R, Murano Y, Shoji H, Yoneoka D. Holiday effect on childbirth: A population-based analysis of 21,869,652 birth records, 1979–2018. PLoS One. 2024;19(2):e0296403. doi:10.1371/journal.pone.0296403

[2] Morita N, Matsushima N, Ogata N, Saeki K, Ishibashi M, Komukai H, Matsuda R, Kurumatani N. Nationwide description of live Japanese births by day of the week, hour, and location. J Epidemiol. 2002;12(4):330–335. doi:10.2188/jea.12.330

[3] Takahashi M, Nishina M, Ohta A. The effect of determining birthdays by social factors such as maternal preference on the distribution in the number of daily live births. Nihon Koshu Eisei Zasshi. 2014;61(1):16–29.

[4] Takahashi M. The distinctive characteristics of the hourly distribution of live births on specific days in Japan. Environ Health Prev Med. 2016;21:501–522. doi:10.1007/s12199-016-0560-0

[5] NEXER and Saihokaku (Mie Heian-kaku). Survey on rokuyo awareness in ceremonial planning [Internet]. PR Times. 2023 [cited 2026 Mar 22]. Available from: https://prtimes.jp/main/html/rd/p/000000869.000044800.html

[6] Hira K, Fukui T, Endoh A, Rahman M, Maekawa M. Influence of superstition on the date of hospital discharge and medical cost in Japan: retrospective and descriptive study. BMJ. 1998;317(7174):1680–1683. doi:10.1136/bmj.317.7174.1680

[7] Recruit Co., Ltd. Zexy Kekkon Trend Chosa (Zexy Wedding Trend Survey) 2022, 2023, and 2024, national estimates [Internet]. [cited 2026 Dec 11]. Available from: https://souken.zexy.net/data/trend2022/XY_MT22_report_06shutoken.pdf, https://souken.zexy.net/data/trend2023/XY_MT23_report_06shutoken.pdf, and https://souken.zexy.net/data/trend2024/XY_MT24_report_06shutoken.pdf (in Japanese)

[8] Lo JC. Patients' attitudes vs. physicians' determination: implications for cesarean sections. Soc Sci Med. 2003;57(1):91–96. doi:10.1016/S0277-9536(02)00301-5

[9] Lin HC, Xirasagar S, Tung YC. Impact of a cultural belief about ghost month on delivery mode in Taiwan. J Epidemiol Community Health. 2006;60(6):522–526. doi:10.1136/jech.2005.041475

[10] Huang C, Ma X, Zhang S, Zhao Q. Numerological preferences, timing of births and the long-term effect on schooling. J Popul Econ. 2020;33(2):531–554. doi:10.1007/s00148-019-00758-1

[11] Kaku K. Increased induced abortion rate in 1966, an aspect of a Japanese folk superstition. Ann Hum Biol. 1975;2(2):111–115. doi:10.1080/03014467500000651

[12] Kaku K, Matsumoto YS. Influence of a folk superstition on fertility of Japanese in California and Hawaii, 1966. Am J Public Health. 1975;65(2):170–174. doi:10.2105/ajph.65.2.170

[13] Ministry of Health, Labour and Welfare. Population Dynamics Statistics [Internet]. Tokyo: e-Stat; [cited 2026 Mar 22]. Available from: https://www.e-stat.go.jp/

[14] National Astronomical Observatory of Japan. Reki Yoko 2017 [Internet]. 2016 [cited 2026 Dec 11]. Available from: https://eco.mtk.nao.ac.jp/koyomi/yoko/pdf/yoko2017.pdf (in Japanese)

[15] Ministry of Health, Labour and Welfare. Shusanki Iryo no Taisei Kochiku ni Kakaru Shishin (guidelines on the perinatal care system) [Internet]. [cited 2026 Dec 11]. Available from: https://www.mhlw.go.jp/content/10800000/001118039.pdf (in Japanese)

[16] Yuasa Y. 2017-nen no rokuyo (rokki) mondai (Two different views of rokuyo (or rokki) in the year 2017). Saitama Gakuen Daigaku Kiyo (Ningen Gakubu Hen). (16):159–166 [Internet]. 2017 [cited 2026 Dec 11]. Available from: https://saigaku.repo.nii.ac.jp/records/478 (in Japanese)

[17] Konya T. The growing superstition of time in modern Japan. Japanese Sociological Review. 1982;33(2):57–73. doi:10.4057/jsr.33.2_57 (in Japanese)

---

## Acknowledgments

The original version was drafted by Claude (Anthropic, Claude Opus 4.6) under the author's direction; Claude also wrote the statistical code and reviewed the literature. Before posting, it was reviewed three times by Claude models and once by a GPT model (OpenAI). This corrected version started from a reproducibility audit of the original by an OpenAI agent and was prepared with Claude (Anthropic, Claude Opus 5.5), used through Claude Code: under the author's direction, Claude checked the original version, wrote and ran the added analyses, and drafted the corrections. Drafts of this version were reviewed by Claude and by OpenAI's GPT models. The interpretations and final editorial decisions of the original version were made by the human author; in this version, the author decided the revised conclusions. References were checked against PubMed and publisher databases, and web-based sources by direct URL access; any errors remain the responsibility of the author.

## Author Contributions (CRediT)

**Mizuki Shirai:** Conceptualization, Methodology, Supervision, Project Administration, Writing – Review & Editing. The software, the analysis, the figures and the first drafts were produced by Claude under the author's direction (see Acknowledgments).

## Conflict of Interest

The author declares no conflicts of interest per ICMJE guidelines.

## Funding

This research received no external funding.

## Data Availability

All data used in this study are publicly available from the Japanese e-Stat system (https://www.e-stat.go.jp/, statistical table ID 0003411915) [13]. Analysis code is available at https://github.com/rehabilitation-collaboration/rokuyo-birth.

## Tables

**Table 1.** Mean (SD) daily births by rokuyo and birth place, 2015–2024.

| Rokuyo | Days | Total | Hospital | Clinic | Midwifery home |
|---|---|---|---|---|---|
| Taian | 609 | 2,346.1 (546.4) | 1,271.5 (339.1) | 1,058.4 (214.9) | 12.9 (4.7) |
| Shakku | 608 | 2,324.5 (522.7) | 1,258.7 (325.2) | 1,050.0 (205.6) | 12.5 (4.8) |
| Sensho | 611 | 2,337.3 (533.3) | 1,266.7 (335.1) | 1,054.5 (205.8) | 12.6 (4.7) |
| Tomobiki | 608 | 2,343.0 (548.6) | 1,272.0 (342.0) | 1,055.2 (212.6) | 12.4 (4.5) |
| Senbu | 607 | 2,350.5 (537.4) | 1,276.1 (333.8) | 1,058.0 (209.8) | 12.9 (4.7) |
| Butsumetsu | 610 | 2,337.5 (528.2) | 1,266.9 (329.2) | 1,054.4 (206.3) | 12.8 (4.9) |

**Table 2.** Rate ratios of daily births relative to Taian by birth place. The 95% CIs and the Holm-corrected P-values are from the negative binomial regression; the last column gives the corrected P-values of the calendar randomization test.

| Birth place | Rokuyo | RR (95% CI) | Holm P | Randomization P |
|---|---|---|---|---|
| Total | Shakku | 0.991 (0.982–0.999) | 0.167 | 0.034 |
| Total | Sensho | 0.991 (0.983–1.000) | 0.193 | 0.051 |
| Total | Tomobiki | 0.992 (0.984–1.001) | 0.238 | 0.074 |
| Total | Senbu | 0.993 (0.984–1.002) | 0.238 | 0.083 |
| Total | Butsumetsu | 0.993 (0.984–1.002) | 0.238 | 0.083 |
| Hospital | Shakku | 0.989 (0.979–0.999) | 0.173 | 0.036 |
| Hospital | Sensho | 0.990 (0.980–1.000) | 0.179 | 0.047 |
| Hospital | Tomobiki | 0.992 (0.982–1.002) | 0.362 | 0.133 |
| Hospital | Senbu | 0.993 (0.982–1.003) | 0.362 | 0.133 |
| Hospital | Butsumetsu | 0.993 (0.983–1.003) | 0.362 | 0.133 |
| Clinic | Shakku | 0.992 (0.984–1.001) | 0.352 | 0.088 |
| Clinic | Sensho | 0.993 (0.985–1.001) | 0.352 | 0.106 |
| Clinic | Tomobiki | 0.993 (0.985–1.001) | 0.352 | 0.106 |
| Clinic | Senbu | 0.993 (0.985–1.001) | 0.352 | 0.106 |
| Clinic | Butsumetsu | 0.993 (0.985–1.001) | 0.352 | 0.106 |
| Midwifery home | Shakku | 0.969 (0.938–1.001) | 0.220 | 0.167 |
| Midwifery home | Sensho | 0.977 (0.946–1.009) | 0.473 | 0.352 |
| Midwifery home | Tomobiki | 0.958 (0.928–0.990) | 0.048 | 0.042 |
| Midwifery home | Senbu | 0.997 (0.965–1.029) | 0.940 | 0.830 |
| Midwifery home | Butsumetsu | 0.988 (0.957–1.020) | 0.940 | 0.685 |

**Table 3.** Sensitivity analyses: rate ratios relative to Taian from the negative binomial regression, with the smallest Holm-corrected P-value (Holm P) and the P-value of the randomization test for the largest difference (Rand. P). The 95% CIs are in results/correction_checks.json of the public repository. \* Holm-corrected P<0.05.

| Analysis | Days | Shakku | Sensho | Tomobiki | Senbu | Butsumetsu | Holm P | Rand. P |
|---|---|---|---|---|---|---|---|---|
| S1: holidays ±1 day excluded | 3,203 | 0.987\* | 0.990\* | 0.991\* | 0.989\* | 0.988\* | 0.004 | <0.001 |
| S2: special periods excluded | 3,483 | 0.991\* | 0.993 | 0.992\* | 0.990\* | 0.991\* | 0.036 | 0.005 |
| S3: weekdays | 2,609 | 0.985\* | 0.986\* | 0.989\* | 0.985\* | 0.985\* | 0.010 | 0.001 |
| S3: weekdays, no holidays | 2,463 | 0.985\* | 0.986\* | 0.990 | 0.987\* | 0.985\* | 0.017 | 0.002 |
| S3: weekends | 1,044 | 1.003 | 1.003 | 1.003 | 1.001 | 1.005 | 1.000 | 0.719 |
| S4: daytime | 3,653 | 0.985 | 0.987 | 0.989 | 0.991 | 0.989 | 0.086 | 0.028 |
| S4: nighttime | 3,653 | 0.997 | 0.997 | 0.996 | 0.996 | 0.998 | 1.000 | 0.359 |
| S4: weekdays, daytime | 2,609 | 0.978\* | 0.980\* | 0.983\* | 0.979\* | 0.977\* | 0.004 | <0.001 |
| S4: weekdays, nighttime | 2,609 | 0.994 | 0.994 | 0.994 | 0.992 | 0.993 | 0.233 | 0.067 |
| S5: 2015–2019 | 1,826 | 0.993 | 0.995 | 0.995 | 0.996 | 0.994 | 0.950 | 0.381 |
| S5: 2020–2024 | 1,827 | 0.988 | 0.987 | 0.992 | 0.990 | 0.990 | 0.223 | 0.048 |

**Table 4.** P-values of the calendar randomization test for three statistics: the largest of the five differences from Taian (the main one, also in Table 3), the five differences jointly, and Taian against the average of the five other days.

| Analysis | Largest difference | Five jointly | Taian vs. the rest |
|---|---|---|---|
| All days | 0.034 | 0.104 | 0.004 |
| Hospital | 0.036 | 0.117 | 0.007 |
| Clinic | 0.088 | 0.165 | 0.005 |
| Midwifery home | 0.042 | 0.073 | 0.078 |
| S1: holidays ±1 day excluded | <0.001 | 0.001 | <0.001 |
| S2: special periods excluded | 0.005 | 0.010 | <0.001 |
| S3: weekdays | 0.001 | 0.002 | <0.001 |
| S3: weekdays, no holidays | 0.002 | 0.004 | <0.001 |
| S3: weekends | 0.719 | 0.928 | 0.445 |
| S4: daytime | 0.028 | 0.096 | 0.005 |
| S4: nighttime | 0.359 | 0.587 | 0.074 |
| S4: weekdays, daytime | <0.001 | <0.001 | <0.001 |
| S4: weekdays, nighttime | 0.067 | 0.188 | 0.008 |
| S5: 2015–2019 | 0.381 | 0.735 | 0.140 |
| S5: 2020–2024 | 0.048 | 0.144 | 0.008 |

## Figure Legends

**Figure 1.** Mean daily births by rokuyo, stratified by birth place (2015–2024): total, hospital, clinic, and midwifery home. Error bars represent standard errors of the mean. Dashed horizontal line indicates the Taian mean.

![Figure 1](results/fig1_rokuyo_barplot.png)

**Figure 2.** Heatmap of mean daily births by rokuyo (rows) and day of week (columns) for total births (2015–2024). Day-of-week variation dominates the pattern.

![Figure 2](results/fig2_rokuyo_dow_heatmap.png)

**Figure 3.** Forest plot of rokuyo rate ratios (95% CI) from negative binomial regression, stratified by birth place. Reference: Taian. Dashed vertical line at RR=1.0.

![Figure 3](results/fig3_forest_plot.png)

**Figure 4.** Rokuyo rate ratios by 5-year blocks (2015–2019 vs. 2020–2024). The two periods did not differ detectably.

![Figure 4](results/fig4_temporal_trend.png)
