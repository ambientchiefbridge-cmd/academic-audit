# Audit Report: Subsequent primary cancer incidence among cancer survivors in the United States, 1975-2019: An age-period-cohort analysis.

- Work ID: `clin-pmc13123941`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1005034`
- PMCID: `PMC13123941`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The article is a retrospective cohort study of subsequent primary cancers (SPCs) among people diagnosed with a first primary cancer from 1975 to 2019 in eight SEER registries (2024 submission), followed through December 2022. The analysis used age-period-cohort (APC) models fitted by weighted least squares with the Rosenberg method, in the NCI APC Web Tool and SEER*Stat. The article reports 3,363,683 survivors, 29,539,667 person-years and 510,340 SPCs.

The canonical source is the PMC JATS XML, `pmc_pmc13123941` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13123941&retmode=xml` (SHA-256: `34dcaa24923f8e1eaeda15a580abf26a37ee3c8671d0c4ef35055b804eb67d52`). The supplementary files S1 Table and S2 Table (APC input and output workbooks), the supplemental figures and the figure images were not retrieved, so no value printed only in those files, or read from a figure, is tested here.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The claims tested by a deterministic check are these.

1. Lung and bronchus survivors, female, 2015-2019 versus 1975-1979: "(IRR = 1.60, 95% CI [1.22, 2.09]; p < 0.001;". The Abstract gives the same values as "incidence rate ratio = 1.60, 95% CI [1.22, 2.09]; p < 0.001".
2. Breast survivors, female, 2015-2019 versus 1975-1979: "(IRR = 0.71, 95% CI [0.65, 0.78]; p < 0.001)."
3. Sex split of the sample: "The sample included 3,363,683 cancer survivors" and "comprising 1,646,256 women (49%) and 1,717,427 men (51%)."

Two further statements were compared with the rest of the article and are unsealed (see the verification section): "from 1975 to 2021 to examine age, calendar period, and birth cohort effects" (Author summary), set against "diagnosed with a first primary cancer between 1975 and 2019, followed through December 2022" (Methods); and "peaked at the 1925 and 1930 cohorts among men" (Results), set against "Cohort-specific SPC risks peaked in the 1935-1945 birth cohorts" (Discussion).

Table 1 (annual percent change, all sites and five index sites by sex) prints numbers with 95% CIs and p values. The female lung and bronchus row reads 1.12, 0.53 to 1.85, p < 0.001, and the text repeats it as "annual percent change = 1.12%, 95% CI [0.53%, 1.85%]".

## Deterministic Forensic Verification

Rows run: 3. Rows passed: 3. Rows sealed: 3. Each sealed check reproduces the printed value at the printed precision.

- chk-1 (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`, IRR 1.60, CI 1.22 to 2.09, p < 0.001). Computed: the log-scale midpoint of the CI is exp((ln 1.22 + ln 2.09) / 2) = 1.5968, which rounds to 1.60. Moving each printed limit by its half unit (0.005) gives a midpoint range of 1.592 to 1.602, which contains the printed 1.60. The implied standard error on the log scale is (ln 2.09 - ln 1.22) / 3.92 = 0.1373, giving z = 3.42 and a two-sided p of about 0.0006, which satisfies p < 0.001.
- chk-2 (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`, IRR 0.71, CI 0.65 to 0.78, p < 0.001). Computed: exp((ln 0.65 + ln 0.78) / 2) = 0.7120, which rounds to 0.71. Moving each printed limit by its half unit gives a midpoint range of 0.707 to 0.717, which contains the printed 0.71. The implied standard error is (ln 0.78 - ln 0.65) / 3.92 = 0.0465, giving z = -7.36 and a two-sided p far below 0.001. The text's "29% reduction" is 1 - 0.71 and matches.
- chk-3 (`contingency`, one row of two counts, with percentages). Computed: 1,646,256 + 1,717,427 = 3,363,683 exactly. 1,646,256 / 3,363,683 = 48.94%, which rounds to the printed 49. 1,717,427 / 3,363,683 = 51.06%, which rounds to the printed 51. Both computed percentages differ from the printed values by 0.06 points, inside the half unit of 0.5 at zero decimals.

Table 1 was checked by hand because its rows carry no counts. For each of the 12 printed rows, the midpoint of the interval was computed on the percent scale and on the log-ratio scale, and each printed p value was compared with a two-sided p implied by the interval under a normal approximation, across the rounding bounds of the printed values. Eleven of the 12 rows reproduce: the midpoint equals the printed estimate within rounding, and all 11 printed p values (<0.001 in seven rows, and 0.006, 0.004, 0.887 and 0.009) fall inside the computed ranges. The uterine corpus row (female, -0.01, CI -0.26 to 0.24) has no printed p, and its interval contains zero.

The female lung and bronchus row does not reproduce. Its printed estimate is 1.12, but the midpoint of its interval is 1.19 on the percent scale ((0.53 + 1.85) / 2) and 1.188% on the log-ratio scale. Moving each printed limit by its half unit keeps the midpoint between 1.18 and 1.19, which does not contain 1.12. The printed estimate lies inside its own interval, so this is not an out-of-interval error. Its distance to the lower limit is 0.59 and to the upper limit is 0.73, so it is not at the centre of the interval on either scale. This row is not sealed (see the falsification section).

Other counts in the text were added up. 235,099 women and 275,241 men with SPCs sum to 510,340 exactly. The five female index sites (539,378 + 174,523 + 152,731 + 117,545 + 68,199 = 1,052,376) are 63.9% of 1,646,256, which rounds to the printed 64%. The five male index sites (520,948 + 205,609 + 182,088 + 108,586 + 60,427 = 1,077,658) are 62.7% of 1,717,427, which rounds to the printed 63%. The Abstract figure of 3.36 million matches 3,363,683.

## Counterfactual Mechanism & Sensitivity Analysis

For the female lung and bronchus row, the printed estimate would sit at the centre of its interval if the interval were symmetric on the log-ratio scale or on the percent scale around the estimate. The centre computed from the printed limits is 1.19, and moving each printed limit by its half unit keeps it between 1.18 and 1.19. So the printed 1.12 is not the centre under either construction. The article gives no method for its intervals, so the article alone cannot show which construction was used, or which printed value would reproduce 1.12.

Rounding bounds for the sealed rows are stated with each check above. For chk-1 the midpoint range is 1.592 to 1.602, and for chk-2 it is 0.707 to 0.717; both contain the printed two-decimal value. For chk-3 the two percentages differ from the printed values by 0.06 points, inside the half unit at zero decimals.

The figure values (Fig 1 to Fig 4, and the melanoma statement of a 15% to 20% rise across the three most recent periods) were not read numerically, and no value from them is used in any verdict.

## Falsification Checks & Alternative Explanations

Alternative explanations for the female lung and bronchus row that the article does not rule out:

1. The interval may be built on a different scale, or by a different method (for example a delta-method or model-based interval), from the point estimate. The article says only "statistical uncertainty was quantified by 95% confidence intervals" and does not name the interval construction used by the NCI APC Web Tool, so the discrepancy is not deterministic. It is listed as unsealed, with the computed midpoint of 1.19 on both scales against the printed 1.12.
2. A rounding error in one printed limit. Moving each limit by its half unit keeps the midpoint between 1.18 and 1.19, so rounding does not explain the gap.

Not sealed, with the concrete reason for each:

- Female lung and bronchus APC 1.12 (CI 0.53 to 1.85): the interval construction is not stated, so the result is not deterministic (see above).
- Author summary period "from 1975 to 2021 to examine age, calendar period, and birth cohort effects": the Methods give diagnoses from 1975 to 2019 and follow-up through December 2022. The Author summary's 2021 may refer to the data period rather than the diagnosis period. The article does not state the registry data period explicitly, so the two values are not shown to be the same quantity. Listed as unsealed.
- Cohort peak: the Results give peaks at the 1925 and 1930 cohorts for men and at the 1935 cohort for women, while the Discussion and Abstract give "1935-1945" for cohorts overall. These are qualitative descriptions of a figure, not a printed statistic, and no kernel check tests them. Listed as unsealed.
- Fig 4A melanoma "15%-20% rise across the three most recent calendar periods": it comes from a figure and was not read numerically. Listed as unsealed.
- The five-site percentages (64% and 63%) were recomputed and reproduce, so they need no further check.

Estimates whose standard error is not printed were not given a deterministic check. Their printed p values were tested only against the interval under a normal approximation, as described above.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the three sealed checks. It does not cover the APC model outputs (cohort rate ratios, period rate ratios, local drifts, net drifts and longitudinal age curves), because the article reports these in figures and in supplementary workbooks that were not retrieved, and the APC estimates cannot be recomputed from the printed text. The two sealed rate-ratio checks test whether the printed interval and p value agree with each other, not the underlying model, since no test statistic is printed apart from the p value.

The female lung and bronchus annual percent change is listed as unsealed, and it is the one Table 1 row that does not sit at the midpoint of its interval. The article states no method for its intervals, so the result cannot be called a deterministic finding. The two text-against-text differences above are also unsealed and are listed with their quotes. The verdict reflects the three sealed checks and the hand recomputations described in the verification section.
