# Audit Report: Understanding Drivers of Coronavirus Disease 2019 (COVID-19) Racial Disparities: A Population-Level Analysis of COVID-19 Testing Among Black and White Populations.

- Work ID: `appl-pmc7799327`
- Track: `applied-econ`
- DOI: `10.1093/cid/ciaa1848`
- PMCID: `PMC7799327`
- Journal: Clinical Infectious Diseases

## Target Work & Canonical Source Anchors

- `pmc_pmc7799327` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7799327&retmode=xml`

The study analyzes all SARS-CoV-2 PCR and antigen tests reported to the Missouri State Department of Health and Senior Services between 14 March and 15 September 2020, across 7 counties in the St Louis region and 4 counties in the Kansas City region. The unit of analysis for the Lorenz curves and regressions is the zip code. The cached JATS XML contains three table elements (Table 1, testing characteristics; Table 2, Gini coefficients and Hoover indices; Table 3, mixed-effects Poisson risk ratios) and the Methods and Results text. Figure images and the supplementary tables were not used for any recomputed number.

## Audited Claims & Verbatim Quotes

The Results report that Black individuals had lower testing per diagnosed case, and that Black race is associated with an adjusted risk ratio of 1.60 for testing positive. Table 1 prints the positive-case counts and percentages by race and by region. Table 3 prints the unadjusted and adjusted risk ratios with 95 percent confidence intervals.

The five checks in `proof.json` cover the Table 1 race-specific positive-case percentages (chk-1), the Table 1 region-specific positive-case percentages (chk-2), the adjusted Black risk ratio of 1.60 (chk-3), the adjusted long-term-care risk ratio of 0.79 (chk-4) and the unadjusted Black risk ratio of 1.55 (chk-5). Each source locator is a verbatim extract produced by `desk.py quote` from the cached XML.

## Deterministic Forensic Verification

Printed values are counts, percentages, risk ratios and confidence bounds read from the XML. Derived values were computed by hand and in Python.

Table 1 race percentages (chk-1). The Black positive count of 15,916 over 89,695 tests is 17.74 percent, which rounds to the printed 17.7. The White positive count of 29,841 over 273,058 is 10.93 percent, which rounds to the printed 10.9. The race denominators sum to 389,113, and adding the printed race-missing count of 545,816 gives 934,929, which equals the overall number of tests.

Table 1 region percentages (chk-2). The St Louis positive count of 47,896 over 606,725 tests is 7.894 percent (printed 7.9). The Kansas City count of 25,666 over 328,204 is 7.820 percent (printed 7.8). The two region totals sum to 934,929 tests and 73,562 positive cases, which match the printed overall column.

Age and time sums (derived, not a formal check). The seven printed age-category counts sum to 932,070, which equals the overall 934,929 tests minus the printed age-missing count of 2,859. The two time-period counts (210,056 and 724,873) sum to 934,929. The county percentages in the St Louis column use the 828,904 tests that have a county recorded (934,929 minus 106,025 missing); for example 261,075 over 828,904 is 31.50 percent, which rounds to the printed 31.5.

Table 3 ratio midpoints (chk-3, chk-4, chk-5). For a symmetric interval on the log scale, the point estimate is the geometric midpoint of the bounds. The adjusted Black interval 1.52 to 1.69 gives a midpoint of 1.6027 (printed 1.60). The unadjusted Black interval 1.52 to 1.58 gives 1.5497 (printed 1.55). The adjusted long-term-care interval 0.66 to 0.94 gives 0.7877 (printed 0.79). Allowing each printed bound to vary by half a unit in its last printed decimal, the midpoint ranges are 1.5977 to 1.6078, 1.5447 to 1.5547 and 0.7826 to 0.7927. Each printed point estimate lies inside its rounding interval, so the three checks are consistent with a symmetric interval.

The printed unadjusted interval for insurance coverage, 1.22 (1.20 to 1.23), gives a symmetric midpoint of 1.2149 with a rounding range of 1.2099 to 1.2199. The printed 1.22 is reachable only at the upper edge of the rounding range, so this row is consistent with rounding but not comfortably so. It was not counted as a check because the interval method is not disclosed and the value sits at a rounding boundary.

Discrepancies recorded but not counted:

- Figure 2 legend. The dashed reference line is described as the share of testing "accounting for 50% of hospitalizations". The analysis uses tests and diagnosed cases, and no hospitalization data are reported.
- Figure 3 caption. The gap measure is defined as tests needed "to achieve 30 tests per diagnosed case". The Methods define the adequate level as 20 tests per diagnosed case.
- Age reference group. The Results describe the comparison as "age 24–49"; Table 3 uses 25 to 49 years.
- Typesetting. Table 1 prints the St Louis county count as "26 1075" and the early-period median denominator as "20 7557"; both appear to be spacing or typesetting errors.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts and risk ratio bounds to the recomputed values. The denominator sensitivity for the race percentages shows that the printed 17.7 percent depends on the non-missing race denominator. Dividing the Black positive count by the overall 934,929 tests would give 9.6 percent, which does not match the printed value. The region percentages use the printed regional test totals of 606,725 and 328,204 as denominators. Dividing the same positive counts by the overall 934,929 tests would give 5.1 percent for St Louis and 2.7 percent for Kansas City, which do not match the printed values.

The interval checks are sensitive to rounding only at the second decimal. The rounding ranges above show that a midpoint shift of about 0.005 would be needed to change any conclusion about the printed point estimates.

## Falsification Checks & Alternative Explanations

For the count checks, the governing statement is the Table 1 footnote that lists the missing values for each variable. The race percentages in chk-1 reproduce only when race-missing records are excluded from the denominator, which is the alternative explanation that the check tests. The region percentages in chk-2 use the printed regional test totals, which include records with missing race, so the footnote exclusion does not apply to them.

For the ratio checks, the governing statement is the Methods description of the mixed-effects Poisson regression with zip code as a random effect. The symmetric-midpoint test would flag an asymmetric interval method if the midpoint fell outside the rounding range of the printed estimate. None of the three ratios that were checked falls outside its range. The insurance-coverage row is not counted, for the reason given above.

The Figure 3 target of 30 tests per case is a presentation discrepancy against the Methods value of 20, and it does not change any printed number in the tables. It was not used to build a check.

## Limitations & Scope of Verdict

The audit recomputes the printed counts, the percentages derived from them, and the log-scale midpoints of three risk ratio intervals. It does not recompute the Gini coefficients, the Hoover indices or the Lorenz-curve statistics in Table 2 and the Results, because zip-code level counts are not printed. The Kruskal-Wallis tests, the zip-code bubble plots and the age-by-race interaction P values are not recomputed for the same reason. The verdict does not address causal interpretation, the adequacy of the WHO testing benchmark, or the imputation model, which is described in the Methods but whose inputs are not printed.

The REPRODUCED_CLEAN verdict is scoped to the five checks listed in `proof.json`. The discrepancies above are recorded for reviewer decision and were not counted as defects.
