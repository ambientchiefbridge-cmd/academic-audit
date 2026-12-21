# Audit Report: Accuracy of emergency department triage using the Emergency Severity Index and independent predictors of under-triage and over-triage in Brazil: a retrospective cohort analysis.

- Work ID: `nutr-pmc5768578`
- Track: `nutrition-epi`
- DOI: `10.1186/s12245-017-0161-8`
- PMCID: `PMC5768578`
- Journal: International journal of emergency medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc5768578` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5768578&retmode=xml` (SHA-256: `3ab362b0b950a44e3bf969ef8bd977408f000cc44c0d807af4a07a69e1779222`)

The paper (Hinson et al., 2018) is a single-center retrospective cohort of adult emergency visits at a tertiary hospital in Porto Alegre, Brazil, between January 2013 and September 2015. It compares the Emergency Severity Index (ESI) assigned at arrival with the level assigned by treating physicians at the close of each visit. The Results report 96,071 visits. Precheck found three tables, two figures and no supplementary file, and no retraction or public scrutiny flag. All quotes and table cells below come from the cached canonical JATS XML and were pulled with `desk.py quote`.

## Audited Claims & Verbatim Quotes

The Results paragraph states: "Results A total of 96,071 unique adult patient visits were included in our analysis." The Methods define the three-tier grouping: "Prior to analysis, ESI triage scores were designated as high acuity (ESI level 1 or 2), moderate acuity (ESI level 3), or low acuity (ESI level 4 or 5)."

Table 1 prints the triage-level block as "ESI 1 272 (0.28) ESI 2 17,334 (18.04) ESI 3 47,207 (49.14) ESI 4 29,921 (31.14) ESI 5 1337 (1.39)" and the arrival-time block as "8 AM-12:59 PM 30,565 (31.82) 1 PM-4:59 PM 23,085 (24.03) 5 PM-8:59 PM 19,620 (20.42) 9 PM-12:59 AM 12,941 (13.47) 1 AM-7:59 AM 9860 (10.26)." Table 2 prints "N = 40,801 N = 31,258" and Table 3 prints "N = 17,606 N = 44,470" as the analysis group sizes.

The audited claims are: (a) the triage-level counts and their printed percentages in Table 1; (b) the arrival-time counts and percentages in Table 1; (c) the high-acuity and low-acuity analysis sizes in Tables 3 and 2 against the triage-level counts; and (d) the Results percentages (49.1, 32.5 and 18.3 percent for the three tiers, and 16,426 of 96,071 inaccurate), which were checked by hand arithmetic.

## Deterministic Forensic Verification

Four contingency checks were run and sealed as chk-1 through chk-4. Each returns REPRODUCED_CLEAN.

- chk-1: the five triage-level counts sum to 96,071. The printed percentages reproduce from the counts at that denominator to two decimals.
- chk-2: the five arrival-time counts sum to 96,071, and their printed percentages reproduce at that denominator.
- chk-3: the Table 3 high-acuity N of 17,606 equals ESI 1 (272) plus ESI 2 (17,334).
- chk-4: the Table 2 low-acuity N of 31,258 equals ESI 4 (29,921) plus ESI 5 (1,337).

Rows run: 4 count checks, all sealed. Rows released: 0.

Derived values, computed by hand and not counted as checks: the Results percentages reproduce (47,207 / 96,071 = 49.14; 31,258 / 96,071 = 32.53; 17,606 / 96,071 = 18.33). Table 2 moderate N of 40,801 equals 47,207 minus 6,406, and 6,406 / 47,207 = 13.57 percent, which matches the printed 13.6 percent over-triage figure. Table 3 moderate N of 44,470 equals 47,207 minus 2,737, and 2,737 / 47,207 = 5.80 percent, which matches the printed 5.8 percent under-triage figure. Those two subtractions are inferred from the analysis N values, so they were not counted. Applying the printed 18.4 percent to 31,258 gives about 5,751 low-acuity under-triage visits (rounding bounds 5,736 to 5,767), and 8.7 percent of 17,606 gives about 1,532 high-acuity over-triage visits (bounds 1,523 to 1,541). Together with the other derived counts these sum to 16,426, the printed total of inaccurate visits. That sum was reached by subtraction, so it is a consistency observation only.

Discrepancies recorded but not counted. In Table 1, the female and male counts sum to 95,723, and the three pain-score categories sum to 94,729, while the printed percentages use 96,071. No null row is printed for these variables in Table 1, although Tables 2 and 3 do print null categories. The gaps (348 and 1,342 visits) therefore cannot be tested, and they were not treated as findings.

Odds ratio and interval sweep. The log-scale midpoint kernel was run on all 203 odds ratio and confidence interval entries in Tables 2 and 3. Rows run: 203. Rows sealed individually: 0, because the sweep was used to scope the report and the four counted checks above carry the verdict. Rows passing: 202. Row flagged: Table 2, moderate column, Sex "Null (missing)" 0.21 (0.01 to 0.95). The kernel flags it under a symmetric-interval assumption (asymmetry z = 0.66). It passes when the interval method is treated as asymmetric. The paper does not state its interval method, so this row was not counted.

Significance stars. Stars are not p-values, so the kernel cannot test them. A Wald-approximate check on the 94 starred entries found 29 whose star level is one or two levels away from the approximate p. Eleven Table 2 entries have an interval that excludes 1 but no star, for example 1.24 (1.03 to 1.48) and 0.84 (0.71 to 0.99). Several entries have a lower bound of 1.00 at rounding (1.19 (1.00 to 1.41), 1.13 (1.00 to 1.27), 1.41 (1.00 to 1.94), 0.87 (0.76 to 1.00)); these are consistent at rounding and were not flagged. The star-level and missing-star items were not counted. Their significance decision is affected, so the reviewer should look at them.

Near thresholds: chk-1 ESI 3 percentage 49.14 reproduces at any denominator from 96,057 to 96,076; the printed denominator 96,071 sits inside that range. chk-2 arrival percentages reproduce only for denominators 96,059 to 96,071, so the printed denominator is at the upper edge of that interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Denominator sensitivity: the ten printed triage and arrival percentages reproduce together only at denominators from 96,070 to 96,076 (triage) and 96,059 to 96,071 (arrival). The intersection of those two ranges contains 96,071, which is the Results total. Substituting the denominator implied by the sex rows (95,723) would move the ESI 3 percentage to 49.32 percent, which does not match the printed 49.14 percent. The sex-row total is therefore not the denominator used for Table 1 percentages.

Single-visit sensitivity: one visit changes the ESI 3 percentage by about 0.002 points and the ESI 1 or 2 group percentage by about 0.006 points. At two decimals, the printed values are therefore sensitive to a count error of one or two visits in a single category, which is why the reproduction is informative.

Values in this report are labelled as follows. Printed values are read from the JATS table cells or quoted text. Derived values were computed for this audit from printed counts. No value was read off a figure image; Figures 1 and 2 were not used.

## Falsification Checks & Alternative Explanations

Alternative denominator. The sex-row sum (95,723) and the pain-row sum (94,729) were considered as possible denominators for Table 1. Neither reproduces the printed percentages (49.32 against 49.14 for ESI 3), so neither is the basis of the printed percentages.

Alternative grouping. The analysis sizes in Tables 2 and 3 could instead reflect exclusion of missing covariates. The methods state that missing data (sex, vital signs, pain score, chief complaint) were recorded as null and included in the regression. Under that statement, the moderate-acuity gaps (6,406 and 2,737) are not covariate missingness, and the arithmetic reading (the two models compare under-triage or over-triage against accurate triage) is the more consistent one. The paper does not state this explicitly, so the reading is an inference.

Alternative explanation for the missing null rows in Table 1. The table may omit null categories for brevity, which would explain the sex and pain gaps. The paper does not say so, so the gaps remain open rather than explained.

Alternative explanation for the star markers. The stars may follow a different test (for example, a chi-square with a continuity correction, or a Firth model) or a different interval method than the Wald approximation. The paper does not identify which test produced each star. This is why the star items were not counted.

Whole-row duplication was checked across Tables 1 to 3 and none was found.

## Limitations & Scope of Verdict

The verdict covers the printed contents of Table 1, the analysis group sizes in Tables 2 and 3, and the quoted Methods and Results sentences. No patient-level data, regression output, or supplement was available, so the odds ratios could not be re-estimated, and the sweep tested only the internal log-scale symmetry of each printed interval. The verdict REPRODUCED_CLEAN means that the four counted count checks reproduced within the kernel tolerance. It does not assess the causal or clinical interpretation of the odds ratios, the validity of the three-tier regrouping, or the accuracy of the physician reference standard. The sex and pain-score row totals and the star-marker items are open for reviewer attention and are not part of the counted verdict.
