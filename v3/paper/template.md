# Births in Japan on Taian and other days of the six-day rokuyo calendar, 2015 to 2024

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

## Correction Notice

Date of this notice: {{notice_date|s}}.

This is a corrected and rewritten version of the paper first posted on SSRN on 13 July 2026 (abstract 7083658). The first version reported no significant difference over all days, and said that a difference appears only when deliveries can be scheduled, which it had not measured. Its method could miss real differences, because the P values of its main analysis were too large. A corrected version of 11 December 2026 added a test against random calendars and said that the result over all days depended on the method. The present version uses only that kind of test, and its main comparison is Taian against the other five days. The conclusion for all days has changed: after adjustment, births are {{more.all|pct1}}% more frequent on Taian (95% CI {{more.all_low|pct1}}% to {{more.all_high|pct1}}%). It drops the other models and the comparisons with weddings and other customs. Earlier versions are kept in the repository under the tags v1.0-as-posted and v2.0-corrected, and CORRECTIONS.md there lists the corrected items.

End of Notice.

## Abstract

Background: Rokuyo is a six-day cycle of lucky and unlucky days printed on many Japanese calendars. Taian is the luckiest day. We examined whether more children are born on Taian.

Methods: We used national numbers of births per day from 2015 to 2024 ({{births|n}} births). Births on Taian were compared with those on the other five days by Poisson regression with terms for day of week, each month and holidays. P values and confidence intervals came from {{random_calendars|n}} random calendars, in which the cycle started at a random day in each lunar month.

Results: On ordinary weekdays, births on Taian were {{more.weekday|pct1}}% more frequent than on the other days (95% CI {{more.low|pct1}}% to {{more.high|pct1}}%), and over all days {{more.all|pct1}}%. On weekends and holidays the ratio was {{parts.weekends_holidays.ratio|r3}} ({{parts.weekends_holidays.ci.0|r3}} to {{parts.weekends_holidays.ci.1|r3}}). On ordinary weekdays the ratio was {{weekday_groups.daytime.ratio|r3}} ({{weekday_groups.daytime.ci.0|r3}} to {{weekday_groups.daytime.ci.1|r3}}) from 9:00 to 16:59 and {{weekday_groups.other_hours.ratio|r3}} ({{weekday_groups.other_hours.ci.0|r3}} to {{weekday_groups.other_hours.ci.1|r3}}) at other hours.

Conclusions: On ordinary weekdays, slightly more children were born on Taian than on the other days, mainly in the daytime. This is what would be seen if a few planned deliveries were moved to a lucky day, but the data do not record how or why a delivery took place on a given day.

Keywords: rokuyo; Taian; births; day of the week; Japan.

## Introduction

Rokuyo gives each day one of six names. Within a month of the traditional lunar calendar they follow a fixed order: Sensho, Tomobiki, Senbu, Butsumetsu, Taian and Shakku. Each lunar month starts again at a set name. Taian is held to be lucky and Butsumetsu unlucky. At one Japanese hospital in 1992 to 1995, more patients were discharged alive on Taian (a mean of 25.8 per day) than on Butsumetsu (19.3) [1].

In Japan fewer children are born on weekends and holidays than on other days [2]. This suggests that the day of some births depends on the working days of hospitals. Families or hospitals could then also choose a lucky day.

The first version of this study addressed this question with methods that had errors [3]. Here we ask whether births are more frequent on Taian than on the other five days, and whether this differs between ordinary weekdays and other days and by time of day. We also give the ratio by place of birth.

## Methods

### Data

The Vital Statistics of Japan give the number of births by date, hour and place [4]. They count children with Japanese nationality born in Japan. We used all {{days|n}} days from 1 January 2015 to 31 December 2024. The hour was unknown for {{unknown_hour|n}} births, which are left out only of the analyses by time of day.

Rokuyo follows from the month and day of the traditional lunar calendar. We computed it with the program qreki. For the lunar month that began on 26 February 2017 the program was one day off, and we corrected it by the time of the new moon given by the National Astronomical Observatory of Japan [5]. A separate astronomical calculation gave the same names for all days.

### Comparison

Ordinary weekdays are Monday to Friday except national holidays, the New Year period (29 December to 3 January) and the Obon period (13 to 16 August). All other days are called weekends and holidays. For each group of days we fitted a Poisson regression of the daily number of births. It had terms for the day of the week and each month of each year. For groups with such days it also had terms for holidays on weekdays, holidays on weekends, each day of the New Year period, and Obon. Holidays within the last two periods had only the terms of those periods. The model had no rokuyo term. The ratio of births on Taian to births on the other five days was estimated by adding that term and taking one Newton step.

Births on neighbouring days are correlated, so the usual standard errors may be wrong for a six-day cycle. We therefore compared the real calendar with {{random_calendars|n}} random calendars. In these the six names ran in their usual order, but each of the {{lunar_months|n}} lunar months started at a random name. The P value is the share of calendars, counting the real one, with a log ratio at least as far from 0 as the real one. For the 95% confidence interval, the 97.5th and 2.5th percentiles of the random log ratios were subtracted from the real log ratio. The difference between two groups of days or hours was tested with the same random calendars.

For ordinary weekdays we also estimated the ratio for each of the other five names, and the ratio for Taian by time of day and in hospitals, clinics and midwifery homes. Daytime was 9:00 to 16:59, as in the earlier versions. Sensitivity analyses split the period into two halves and left out days next to a holiday. P values are not adjusted for the number of comparisons.

### Changes from earlier versions

The analyses were not registered. They were fixed in writing before they were run, but after the results of the earlier versions were known. The plan named least squares, which was replaced by Poisson regression before any result was seen. The version of 11 December 2026 had already compared Taian with the other five days by random calendars, as a secondary test (P < 0.001 on weekdays, 0.45 on weekends and 0.004 over all days). Its model had other terms and its weekdays included holidays, so its values differ from those here. Its main test, of the largest of five differences, gave P = 0.034 over all days. It also reported fewer births on Tomobiki in midwifery homes (P = 0.042), not tested again here. We made the comparison of Taian the main one because the question is about the lucky day, but we knew these results.

## Results

On ordinary weekdays there were {{mean_weekday_births|n}} births per day on average. Births on Taian were {{more.weekday|pct1}}% more frequent than on the other five days (ratio {{parts.ordinary_weekdays.ratio|r3}}, 95% CI {{parts.ordinary_weekdays.ci.0|r3}} to {{parts.ordinary_weekdays.ci.1|r3}}). On weekends and holidays there was no clear difference ({{parts.weekends_holidays.ratio|r3}}, {{parts.weekends_holidays.ci.0|r3}} to {{parts.weekends_holidays.ci.1|r3}}). The two ratios differed from each other (P {{weekdays_vs_weekends.p|peq}}). Over all days the ratio was {{parts.all_days.ratio|r3}} ({{parts.all_days.ci.0|r3}} to {{parts.all_days.ci.1|r3}}).

Taian was the only name with clearly more births than the other five (Figure 1). Shakku, Senbu and Butsumetsu had {{each_label.Senbu.ratio|less}} to {{each_label.Butsumetsu.ratio|less}}% fewer, partly because Taian is among the days with which they are compared.

The difference on Taian was larger from 9:00 to 16:59 than at other hours (P {{daytime_vs_other_hours.p|peq}} for the difference). It was similar in hospitals and clinics (Table 1). In midwifery homes, with few births, the interval was wide. The ratio was similar in both halves of the period and without days next to a holiday.

## Discussion

Slightly more children were born on Taian than on the other days, on ordinary weekdays and mainly during daytime hours. A smaller difference was also seen outside 9:00 to 16:59. The difference on ordinary weekdays is small. Applied to the mean number of births, it is about {{extra_births|n}} births in the whole country on a Taian that is an ordinary weekday.

This pattern is compatible with some planned deliveries being moved to Taian. However, the statistics record neither the kind of delivery nor the wishes of families and hospitals. Other explanations, such as the choice of the date in the birth report, cannot be tested with these data.

This study has four main limitations. First, it covers the whole country and cannot show who chose the day. Second, the split into ordinary weekdays and other days was made after earlier results were known. Third, the test assumes that no other cause of births follows the rokuyo cycle and that each lunar month started independently at any of the six names with equal chance, although the real calendar sets them. Fourth, births of children without Japanese nationality are not counted.

## Declarations

**Research conduct and use of AI:** Claude (Anthropic) wrote the code, ran the analyses and drafted the text of all versions under the direction of the author, who chose the topic and approved the work. The first version was prepared with Claude Opus 4.6 and the version of 11 December 2026 with Claude Opus 5.5, after audits by an OpenAI agent and by Claude. This version was prepared with Claude Opus 5.6. All versions were revised after comments from Claude and GPT models. None was peer reviewed. The author takes responsibility for the content.

**Ethics:** This study used only published numbers of births. No individual-level data were accessed. Under the Japanese Ethical Guidelines for Medical and Biological Research Involving Human Subjects (2021; partially amended in 2022, 2023 and 2026), research using only existing information that is not information relating to an individual is not subject to the Guidelines (Chapter 1, Part 3, 1.C(ii)) [6]. No ethics committee review was therefore sought. The study was conducted in accordance with the principles of the Declaration of Helsinki where applicable.

**Author contributions (CRediT):** Mizuki Shirai: Conceptualization, Methodology, Writing - review and editing.

**Conflict of interest:** The author declares no conflicts of interest per ICMJE guidelines.

**Funding:** This research received no external funding.

**Data and code availability:** The daily numbers, code and results of this version are in the v3 folder of https://github.com/rehabilitation-collaboration/rokuyo-birth. The original table is available from e-Stat [4].

## References

1. Hira K, Fukui T, Endoh A, Rahman M, Maekawa M. Influence of superstition on the date of hospital discharge and medical cost in Japan: retrospective and descriptive study. BMJ. 1998;317(7174):1680-1683. doi:10.1136/bmj.317.7174.1680
2. Sassa M, Kinoshita R, Murano Y, Shoji H, Yoneoka D. Holiday effect on childbirth: a population-based analysis of 21,869,652 birth records, 1979-2018. PLoS One. 2024;19(2):e0296403. doi:10.1371/journal.pone.0296403
3. Shirai M. First version of this article. SSRN; posted 13 July 2026. Abstract 7083658. Replaced by the present version.
4. Ministry of Health, Labour and Welfare. Vital Statistics of Japan: live births by month, day, hour and place of birth (in Japanese). e-Stat, table 0003411915. https://www.e-stat.go.jp/. Accessed 22 March 2026.
5. National Astronomical Observatory of Japan. Calendar for 2017 (in Japanese). 2016. https://eco.mtk.nao.ac.jp/koyomi/yoko/pdf/yoko2017.pdf. Accessed 11 December 2026.
6. Ministry of Education, Culture, Sports, Science and Technology; Ministry of Health, Labour and Welfare; Ministry of Economy, Trade and Industry. Ethical Guidelines for Medical and Biological Research Involving Human Subjects. 23 March 2021, partially amended on 10 March 2022, 27 March 2023 and 27 August 2026 (in Japanese). https://www.mhlw.go.jp/content/001743409.pdf

## Tables and figures

**Table 1.** Births on Taian relative to the other five rokuyo days. Births at home or elsewhere are not shown by place. CI, confidence interval.

[[Table 1: ../results/table1.md]]

**Figure 1.** Births on each rokuyo day relative to the other five, ordinary weekdays, with 95% confidence intervals. The days are in calendar order.

[[Figure 1: ../results/figure1.png]]
