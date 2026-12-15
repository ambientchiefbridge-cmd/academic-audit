# Audit Report: Cardiovascular disease and mortality after breast cancer in postmenopausal women: Results from the Women's Health Initiative.

- Work ID: `nutr-pmc5608205`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0184174`
- PMCID: `PMC5608205`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5608205` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5608205&retmode=xml` (SHA-256: `e4ec4e609b5f62d51a690b67f0c20f18123c451ecf6904ed93b7f4966e363618`)

The paper reports a prospective Women's Health Initiative comparison of cardiovascular disease (CVD) events and death rates in postmenopausal women with incident invasive breast cancer against women without breast cancer, stratified by age at entry (50-59, 60-69, 70-79). Five tables were read from the canonical JATS XML: Table 1 (baseline characteristics by CVD status), Table 2 (survival status and causes of death at ages 70-79), Table 3 (age-specific rates with 95% CIs), Table 4 (hazard ratios by outcome for localized breast cancer at ages 70-79), and Table 5 (coronary heart disease hazard ratios by baseline risk factor). Table 1 gives a column total of 4,518 (3,981 + 178 + 359). The abstract's n = 4,340 with breast cancer equals 4,518 less the 178 women with CVD before diagnosis (derived). Supplementary tables and figure images were not used for any value in this report.

## Audited Claims & Verbatim Quotes

The audit tested the printed counts, percentages, and hazard ratios that the abstract and Tables 1, 2, and 4 rely on. Verbatim Table 2 text used for the survival check: "Alive 938 (80.6) 214 (68.6) 2 (33.3) 1,154 (77.9) Dead 226 (19.4) 98 (31.4) 4 (66.7) 328 (22.1)". Verbatim Table 2 text used for the causes-of-death check: "Breast Cancer 39 (17.3) 43 (43.9) 4 (100) 86 (26.2)". Verbatim Table 1 text used for the age check: "50-59 years 1,350 (33.9) 32 (18.0) 61 (17.0) 93 (17.3)". Verbatim Table 4 text used for the hazard ratio checks: "0.84 (0.70, 1.00)" (composite CVD, multivariable-adjusted) and "1.20 (1.04, 1.39)" (total mortality, multivariable-adjusted).

The abstract states that 79% of breast cancer cases at ages 70-79 were localized. The printed counts give 1,164 of 1,482 (78.5%, printed in Table 2), which rounds to 79 (derived). The abstract states that 17% of deaths were from breast cancer (39 of 226 localized deaths, 17.3%, derived) and that CVD was the leading cause (49 of 226, 21.7%, derived; printed as 22%).

## Deterministic Forensic Verification

Five checks were run and each returned REPRODUCED_CLEAN.

- chk-1 (contingency, Table 2 survival status by stage, 2 x 3 with margins): row totals 1,154 and 328, column totals 1,164, 312, and 6 reproduce exactly. All six printed column percentages reproduce at one decimal. Derived uncorrected Pearson chi-square is 27.47 (df 2, p = 1.08e-06). The paper prints no p-value for this table, so no p-decision comparison was made.
- chk-2 (contingency, Table 2 causes of death by stage, 5 x 3 with row totals): the five mutually exclusive cause rows (breast cancer 39, other major cancers 14, other cancer 26, total CVD 49, other causes 98) sum to 226, 98, and 4 by stage, and to 86, 22, 31, 63, and 126 across stages. All 15 printed cell percentages reproduce. Derived chi-square is 39.07 (df 8, p = 4.77e-06). The total CVD row equals its three printed sub-rows (21 + 9 + 19 = 49 for localized disease).
- chk-3 (contingency, Table 1 age group by CVD status, 3 x 3): column totals 3,981, 178, and 359 reproduce exactly, and all nine printed percentages reproduce at one decimal. Derived chi-square is 88.66 (df 4). The 3 x 2 comparison of no CVD against CVD after breast cancer (1,350, 1,908, 723 versus 61, 183, 115) gives a derived chi-square of 62.45 (df 2, p = 2.75e-14), consistent with the printed "< .0001" for that column pair.
- chk-4 (table_ratio_and_subgroup, log-scale CI midpoint): hazard ratio 0.84 with interval 0.70 to 1.00. The derived log-scale midpoint is 0.837. Under rounding of the printed values (each bound plus or minus 0.005), the midpoint lies between 0.832 and 0.842, which contains the printed 0.84. Derived Wald standard error is 0.091, asymmetry z is 0.044, and the derived two-sided Wald p is 0.055. No anomaly was raised.
- chk-5 (table_ratio_and_subgroup, log-scale CI midpoint): hazard ratio 1.20 with interval 1.04 to 1.39. The derived midpoint is 1.202, the rounding envelope is 1.197 to 1.207, asymmetry z is 0.026, and the derived Wald p is 0.014. No anomaly was raised.

The same midpoint test was applied to the other 40 hazard-ratio rows in Tables 4 and 5 (age-adjusted and multivariable-adjusted rows of Table 4, and both columns of Table 5). All passed, and the largest asymmetry z among them was 0.051. These rows were not entered as separate checks.

Table 4 event counts for localized disease at ages 70-79 agree with Table 2: 226 total deaths, 49 CVD deaths, 21 CHD deaths, and 39 breast cancer deaths. This agreement was recorded and not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces how the printed counts feed the reported hazard ratios: the Table 1 cohort, the Table 2 localized subgroup at ages 70-79 (1,164 women, 226 deaths), and the Table 4 hazard ratios derived from the same outcome counts. No printed value failed a check, so no counterfactual value was needed to reproduce a reported figure.

Sensitivity thresholds were derived from the kernel tolerance. For two-decimal ratios the half-unit is 0.005, and a row flags only when the derived and printed values differ by more than 2 x half-unit, or 0.01. For hazard ratio 0.84 the derived midpoint is 0.837, so the printed value would have to fall outside 0.827 to 0.847 to flag; it is 0.003 from the midpoint. For hazard ratio 1.20 the derived midpoint is 1.202, so the printed value would have to fall outside 1.192 to 1.212 to flag; it is 0.002 from the midpoint. The kernel's asymmetry branch also requires asymmetry z of at least 0.35, and the observed values were 0.044 and 0.026.

Rounding bounds for the table counts are zero, because all Table 2 and Table 1 values are integer counts. Percentages reproduce only at the stated one-decimal precision.

## Falsification Checks & Alternative Explanations

Each check cites the Methods sentence on the test used. Chi-square tests were used for categorical variables ("Chi-square tests were conducted to compare categorical variables"). Cox models were used for hazard ratios ("Cox models were conducted to estimate hazard ratios"). The hazard-ratio checks rely on Wald-type symmetry on the log scale, which is the standard form for the printed intervals.

Alternative explanations were considered for the discrepancies below, and none was counted as a finding.

1. Table 1 denominators differ by variable. Within the no-CVD column (header n = 3,981), the category counts sum to 3,972 for race, 3,950 for education, 3,946 for BMI, 3,931 for smoking, 3,947 for hypertension, 3,980 for diabetes, 3,770 for hypercholesterolemia, 3,806 for physical activity, and 3,977 for hormone therapy. The printed percentages reproduce on these block sums, not on 3,981. For example, 625 of 3,950 is 15.8%, while 625 of 3,981 is 15.7%. The paper does not state the missing counts in the table, so this is consistent with undisclosed missing data. It is recorded here and not counted.
2. Table 5 event totals vary by risk factor. The CHD event counts summed across categories are 194 (smoking), 195 (hypertension), 195 (diabetes), 184 (hypercholesterolemia), and 187 (physical activity), against a stated N of 4,518. The category N totals are likewise below 4,518. This pattern is consistent with per-variable missingness that is not disclosed, and it was not counted.
3. Abstract wording. "Only 17% died from breast cancer" describes 39 of 226 localized deaths (17.3%), a share of deaths, not of women. CVD (49 deaths, 21.7%) is the largest enumerated category, but "other causes" (98 deaths, 43.4%) is larger. These are wording observations.
4. Abstract wording on the composite CVD hazard ratio. The abstract describes 0.84 (0.70 to 1.00) as "a lower risk." The printed upper bound equals 1.00 and the derived two-sided Wald p is 0.055. The paper prints no p-value for this row, so no decision check was run. The wording is recorded and not counted.
5. Table 3 and Table 4 both report breast cancer death rates at ages 70-79 for localized disease (3.13 per 1,000 person-years, 1.37 to 7.27, and 3.16, 1.84 to 5.43). They use different adjustment schemes, so they are not expected to match, and the age-adjusted Table 4 values could not be recomputed.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers the five checks listed above and the 40 additional hazard-ratio rows described in this report. It does not cover the whole paper. Not recomputed: age-adjusted rates and their intervals in Tables 3 and 4, because person-years by age and the adjustment standardization are not printed; the Cox model estimates themselves, which need individual-level data; the proportional hazards assumption; and any value that depends on the supplementary tables (S4 and S5 are referenced but were not read). No figure image was read, and no value was taken from a figure. Derived p-values assume the Wald approximation on the log scale and are reported as approximations. The discrepancies in the falsification section were recorded without being counted, so the verdict does not depend on how they are weighed.
