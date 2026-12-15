# Audit: nutr-pmc13386927

## Target Work & Canonical Source Anchors

The target is "Socioeconomic factors associated with chlamydia and gonorrhea positivity in the United States, 2022-2024," published in BMC Public Health in 2026 (DOI 10.1186/s12889-026-27715-4; PMCID PMC13386927). The canonical source is the PMC JATS full-text XML cached for this audit (source id pmc_pmc13386927, recorded in source_snapshot.json). Every printed number cited below was read from that XML. The study uses Truveta electronic health record data for chlamydia and gonorrhea tests on patients aged 15 to 44 years between January 2022 and April 2024. It reports 1,799,427 urogenital chlamydia tests and 1,795,115 urogenital gonorrhea tests, with overall positivity of 5.43 and 1.86 percent. Its main tables are Table 1 (positivity by specimen and sex), Table 2 (positivity by demographic and socioeconomic factor), and Table 3 (adjusted odds ratios from GEE models). The paper states that it used the chi-square test and GEE models, but no p value for either is printed. No supplement is listed in the source, and the two figures (Figures 1 and 2, positivity by education and age) were not read; no value in this audit comes from a figure image.

## Audited Claims & Verbatim Quotes

Three groups of printed claims were audited.

1. Table 2 counts and printed percentages for sex, age, calendar year, and specimen denominators in the Results text. Example printed row: "Male 340,658 (18.93) 8.72 (8.63-8.82) 330,298 (18.40) 5.24 (5.17-5.32)". The Results text states: "Of 1,816,191 chlamydia tests and 1,898,467 gonorrhea tests, 99.1% and 94.6% were with urogenital specimen."
2. Table 2 positivity by race/ethnicity, education, and recent eviction. The overall positivity for each infection should equal the count-weighted mean of its strata, because the strata partition all tests. Example printed row: "No college on record 1,033,522 (57.44) 5.47 (5.43-5.52) 1,017,929 (56.71) 2.05 (2.02-2.07)".
3. Table 3 adjusted odds ratios with 95% CIs for eight rows with wide intervals (widths of 0.19 to 0.77). Example printed row: "15-19 215,204 (11.96) 8.63 (8.25-9.02)".

The methods define positivity as "the total number of tests that were positive at the given specimen divided by the total number of tests that were either positive or negative for the given specimen," and state that GEE models were used to address correlated tests.

## Deterministic Forensic Verification

Rows run: 26. Rows sealed: 26 (the sealed count is confirmed by the verify output recorded with this bundle). Printed values come from the paper. Derived values are computed here: count sums, count-weighted means, percentages of counts, and log-scale midpoints of the Table 3 CIs.

Weighted-mean conservation of raw positivity (chk-1 to chk-12). For each infection and each split (sex, age, race and ethnicity, education, recent eviction, calendar year), the count-weighted mean of the printed stratum positivities was compared with the printed overall positivity. Every split's counts sum to the printed total (1,799,427 for chlamydia, 1,795,115 for gonorrhea), and every split reproduces the overall value within rounding.

- Chlamydia, sex: weighted mean 5.4278 percent against printed 5.43. Gap -0.0022 points.
- Chlamydia, age: 5.4244 against 5.43. Gap -0.0056.
- Chlamydia, race and ethnicity (eight categories including missing): 5.4251 against 5.43. Gap -0.0049.
- Chlamydia, education (five categories including missing): 5.4219 against 5.43. Gap -0.0081. This split sits near the kernel tolerance of 0.01 points.
- Chlamydia, recent eviction: 5.4279 against 5.43. Gap -0.0021.
- Chlamydia, calendar year: 5.4253 against 5.43. Gap -0.0047.
- Gonorrhea, sex: 1.8548 against 1.86. Gap -0.0052.
- Gonorrhea, age: 1.8578 against 1.86. Gap -0.0022.
- Gonorrhea, race and ethnicity: 1.8568 against 1.86. Gap -0.0032.
- Gonorrhea, education: 1.8595 against 1.86. Gap -0.0005.
- Gonorrhea, recent eviction: 1.8564 against 1.86. Gap -0.0036.
- Gonorrhea, calendar year: 1.8563 against 1.86. Gap -0.0037.

Count sums and printed count percentages (chk-13 to chk-18). Each row partitions the stated total, and each printed percentage reproduces at the printed precision.

- chk-13 and chk-14: chlamydia and gonorrhea by sex. Percentages 18.93, 80.98, 0.09 and 18.40, 81.51, 0.09 reproduce.
- chk-15 and chk-16: chlamydia and gonorrhea by age group (six categories). Printed percentages reproduce to two decimals.
- chk-17: Results specimen denominators for chlamydia, 1,799,427 plus 14,047 plus 2,717, equal to 1,816,191. The printed urogenital, pharyngeal, and rectal shares of 99.1, 0.8, and 0.1 percent reproduce (computed 99.08, 0.77, and 0.15).
- chk-18: the same reconciliation for gonorrhea, 1,795,115 plus 17,747 plus 85,605, equal to 1,898,467. The printed shares of 94.6, 0.9, and 4.5 percent reproduce (computed 94.56, 0.94, and 4.51).

Table 3 log-scale midpoints (chk-19 to chk-26). No p value is printed in Table 3, so these checks test only CI symmetry on the log scale and CI containment of the point estimate. All eight rows have CI widths above 0.05, so the symmetry test is not a containment-only test.

- chk-19 to chk-22, chlamydia: age 15-19 (8.63, 8.25 to 9.02), age 20-24 (5.80, 5.56 to 6.06), American Indian or Alaska Native (1.88, 1.73 to 2.04), and Native Hawaiian or Other Pacific Islander (2.41, 2.24 to 2.59).
- chk-23 to chk-26, gonorrhea: age 15-19 (2.97, 2.80 to 3.15), American Indian or Alaska Native (1.90, 1.63 to 2.20), Native Hawaiian or Other Pacific Islander (1.69, 1.46 to 1.96), and Black (3.22, 3.13 to 3.32).

Rows that sit near a threshold: chk-4 (education, chlamydia; gap -0.0081 against a tolerance of 0.01 points) and the gonorrhea education split (gap -0.0005, which is close to exact). No row failed the kernel tolerance.

Binomial CI consistency (derived, not counted as a check). The paper's positivity CIs match Wald intervals computed from the printed rate and test count to rounding. Examples: chlamydia overall Wald interval 5.397 to 5.463 against printed 5.39 to 5.46; chlamydia pharyngeal 1.159 to 1.541 against printed 1.16 to 1.54; gonorrhea overall 1.840 to 1.880 against printed 1.84 to 1.88. The lower chlamydia bound is consistent with the printed rate's rounding range. No kernel exists for this check, so it is recorded here only.

Discrepancies seen but not counted as findings:

- Table 1 male and female counts for the pharyngeal and rectal specimen rows do not sum to the overall count. Chlamydia pharyngeal is short by 48 (14,047 overall, 9,938 plus 4,061), chlamydia rectal by 25 (2,717 overall, 2,310 plus 382), gonorrhea pharyngeal by 55 (17,747 overall, 10,370 plus 7,322), and gonorrhea rectal by 65 (85,605 overall, 15,364 plus 70,176). Table 1 prints no missing-sex row for these specimens, so the gap is an undisclosed exclusion. It is not counted.
- Table 2, gonorrhea calendar year 2024 percentage is printed as "(14,34)". The value is 14.34 percent (257,409 of 1,795,115), so this is a formatting error only.
- Table 2, non-Hispanic White gonorrhea positivity is printed as "1.-6 (1.04-1.09)". The Results text gives 1.06 percent. The printed interval is consistent with the count of 735,968 only for a rate near 1.064 percent, which rounds to 1.06. This single-cell typo is contradicted by the text and is not counted.
- Table 2, the chlamydia no-eviction interval is printed as "4.83 (4.79-4.8)". Its upper bound is truncated; the Wald upper bound is 4.865, and the Results text gives 4.86. This printed-truncation pattern is not counted.
- Table 3, the gonorrhea adjusted OR for Non-Hispanic Asian is 0.47 (0.42-0.52). The Table 2 crude gonorrhea positivity for the same group is also 0.47 (0.42-0.52). The other values in the two rows differ, and the OR is internally symmetric on the log scale, so this is recorded without a finding.
- The paper says statistical significance was judged by non-overlap of CIs and that chi-square tests were run, but no test statistic or p value is printed. No nhst or contingency p check is therefore possible for Table 2.
- Table 3 reports a reference category ("referral") for each factor, so the reference rows are not estimates. Table 3 rows with narrow CIs (for example female sex, width 0.01) were not run, because a log-scale symmetry test on a narrow interval only tests containment.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram (diagrams/mechanism.svg) lays out the printed chain from socioeconomic factors to positivity to adjusted odds ratios. It describes printed associations only.

![Mechanism diagram for the printed associations](diagrams/mechanism.svg)

Sensitivity computed in this audit:

- Weighted-mean conservation tolerance. The kernel tolerance for each split is twice the half-unit of the printed proportion at four decimals, which is 0.0001 (0.01 percentage points). The largest observed gap is 0.0081 points (chlamydia, education). Under the rounding box of each printed stratum percentage (plus or minus 0.005 points), the chlamydia education weighted mean lies between 5.4169 and 5.4269 percent. The printed overall 5.43 carries its own rounding range of 5.425 to 5.435, and the two ranges overlap between 5.425 and 5.4269, so the conservation result holds under rounding.
- Denominator sensitivity. The untallied counts in the Table 1 pharyngeal and rectal rows (48, 25, 55, and 65 tests) are 0.34, 0.92, 0.31, and 0.08 percent of their respective overall counts, computed from the printed totals. If those tests were in a missing-sex category, the male plus female counts would reach the printed overall counts; the paper does not state this.
- Crude versus adjusted ORs. The crude gonorrhea positivity for education "4-year" is 0.66 percent against 2.05 percent for "No college," a crude ratio of 0.32 (computed). The printed adjusted OR for the same contrast is 0.40 (0.38 to 0.42), which is closer to 1 than the crude ratio. The Results text says the GEE adjusts for demographic variables, but the full adjustment set is not printed, so this comparison is descriptive only.

## Falsification Checks & Alternative Explanations

- Alternative for the weighted-mean splits. A conservation match holds for every split of both infections, which argues against a stratum-definition difference in the printed rates. The match does not test the positivity definition itself, which uses test-level counts after episode filtering.
- Alternative for the count checks. The printed percentages reproduce from the printed test totals. A denominator of episodes rather than tests would change them, but the paper states that positivity is computed on tests after episode filtering, and the printed totals are those test counts.
- Alternative for the Table 3 symmetry checks. GEE estimates with Wald CIs are symmetric on the log scale by construction, so the test is expected to pass. Asymmetric or robust-sandwich intervals would fail it. All eight rows pass, which is consistent with Wald intervals.
- Missing data. Each split keeps its missing category, so the conservation results hold regardless of how missing values were handled. The paper states that missing data are kept as a category in the chi-square tests. The effect of missing SEF data on the adjusted ORs is not tested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that the 26 rows reproduced from the printed tables and text within rounding. It does not assess the GEE model specification, its working correlation structure, the adjustment set, or the causal interpretation of the associations, and no p value or test statistic was printed for the chi-square or GEE results. The supplement is absent from the source and was not used. The Truveta data are not public, so the counts could not be compared with an independent source. The two figures were not read. Derived values in this report are count sums, count-weighted means, percentages of printed counts, Wald intervals from printed rates, and log-scale CI midpoints, each computed in the audit; none is a value read from a figure image.
