# Audit Report: Receiving coupons and discounts for nicotine pouches is associated with current use of nicotine pouches among United States adults: Results from the population assessment of tobacco and health (PATH) study wave 7 (2022-2023).

- Work ID: `nutr-pmc12356447`
- Track: `nutrition-epi`
- DOI: `10.1016/j.dadr.2025.100370`
- PMCID: `PMC12356447`
- Journal: Drug and alcohol dependence reports

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of adult respondents in wave 7 (2022 to 2023) of the Population Assessment of Tobacco and Health (PATH) Study. Its main association is between receiving nicotine pouch coupons or discounts in the past 12 months and past-30-day nicotine pouch use. The article was published in Drug and alcohol dependence reports under DOI 10.1016/j.dadr.2025.100370. The cached editorial metadata records receipt on 2025-03-22, acceptance on 2025-08-04, and publication on 2025-08-06.

The canonical source is the PMC JATS XML record listed below, with its SHA-256 digest taken from the snapshot file. The cached full text contains two tables and no figures. The methods describe a public dataset of N = 29,780 and a complete-case regression sample of N = 27,712, while the Table 1 text describes a total analytic sample of N = 29,890. Precheck counted one supplement file. Precheck found no retracted references, no trial registration identifiers, and no linked code repositories. The citation-integrity lookup returned HTTP 429, so reference-level retraction status was not checked. The supplement file was not opened in this audit.

- Source `pmc_pmc12356447` (jats_xml): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12356447&retmode=xml, SHA-256 `4c74ff68d52035ce12953a192be19217fad81df61dfab440c41f33e59c8183ca`

## Audited Claims & Verbatim Quotes

The audit covers the adjusted binomial logistic regression reported in Table 2 and the methods sentence that describes it. The methods sentence is quoted from the article as: "We then conducted an adjusted binomial logistic regression model on the past-30-day use of nicotine pouches by past-12-month receiving discounts or coupons". The source locator for that sentence is recorded in `proof.json`.

Four printed odds-ratio rows were checked. Each row was extracted with `desk.py quote` from the Table 2 locator:

- Past-12-month receipt of coupons or discounts, "Any": 33.85 (19.13, 59.92), printed p "< 0.001".
- Age 25 to 44 years: 0.76 (0.58, 0.99), printed p 0.041.
- Lesbian, gay, bisexual, or other identity: 0.90 (0.61, 1.34), printed p 0.608.
- Annual household income, $50,000 or more: 1.00 (0.76, 1.33), printed p 0.983.

Table 1 reports sample characteristics with unweighted counts and weighted row percentages. It was used only for a derived cross-check and for the discrepancy list below.

## Deterministic Forensic Verification

Each odds-ratio row was run through the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode with two decimals, ratio kind OR, and the printed p-value. All four runs returned REPRODUCED_CLEAN with no anomalies. The kernel compares the ratio with the geometric midpoint of its interval, and it compares the printed p-value with a Wald p-value derived from the interval width on the log scale.

The values below are printed unless marked as derived. Geometric midpoints and rounding ranges are derived by the audit.

- Any coupon receipt: printed 33.85; geometric midpoint of the printed bounds 33.86; kernel point Wald p 1.0e-15. Rounding-bounded Wald p range 1.1e-33 to 1.2e-33. Printed p is below 0.001, which is consistent with this range.
- Age 25 to 44: printed 0.76; geometric midpoint 0.7578; kernel point Wald p 0.0442, which differs from the printed 0.041. The rounding-bounded range is 0.0345 to 0.0555, and the printed 0.041 lies inside it.
- Lesbian, gay, bisexual, or other identity: printed 0.90; geometric midpoint 0.9041; kernel point Wald p 0.5997. The rounding-bounded range is 0.5748 to 0.6243, and the printed 0.608 lies inside it.
- Household income, $50,000 or more: printed 1.00; geometric midpoint 1.0054. Allowing 0.005 on each interval bound, the feasible midpoint range is 1.000 to 1.011, which contains 1.00. Kernel point Wald p 1.0; rounding-bounded range 0.9715 to 1.0000, and the printed 0.983 lies inside it.

A derived cross-check on Table 1, which is not a kernel verdict, combines the printed row shares. Using the printed 99.7 percent and 0.3 percent for the coupon categories and the printed 0.7 percent and 22.9 percent positive shares within each category, the derived overall positive share is 0.77 percent. The printed header reports 0.8 percent, so the two agree within rounding.

Count discrepancies in Table 1 were recorded but not counted. The "None" coupon row lists a total of 29,501, while its printed components sum to 29,478. The positive column for coupon receipt sums to 371, while the header and the age rows give 375. The positive counts for income (366) and sexual identity (371) differ again. The age-row total sums to 29,778, which is larger than the printed header total of 29,379. The article gives four different sample sizes: N = 29,780 for the public dataset, N = 29,890 for the Table 1 analytic sample, N = 27,712 for the complete-case regression sample, and the unweighted n = 29,379 in the Table 1 header. The age-row total of 29,778 is also not identical to any of these values. None of these differences is explained in the article.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the reconstruction path used for every check. A printed ratio and its interval determine a geometric midpoint on the log scale, and the interval width determines a Wald standard error. The kernel then converts the printed ratio into a Wald p-value and compares it with the printed p-value.

No counterfactual value was needed to reproduce any printed figure. The sensitivity test is the rounding range. For the age 25 to 44 row, the Wald p-value at the point estimate is 0.0442, while the printed p is 0.041. The printed value is still reproduced because the feasible range from rounding the ratio and both bounds runs from 0.0345 to 0.0555. A mismatch of this size would only be treated as a defect if the printed value fell outside that range.

## Falsification Checks & Alternative Explanations

Each check cites the verbatim methods sentence as its methods quote, as required for a REPRODUCED_CLEAN verdict. The Wald reconstruction uses the interval width on the log scale. The article's own tests use Fay BRR replicate-weight variance, so the implied standard errors here are not the article's standard errors. The age row's printed p-value sits inside the rounding range, which is the test applied here.

The methods state that the regression used a complete-case approach, which gives a regression sample of N = 27,712, and that variance was estimated with Fay (0.3) adjusted balanced repeated replication. Complete-case deletion is a benign explanation for the varying positive counts across Table 1 variables (366 to 375), and a typographical error is an equally plausible explanation for the header and total mismatches. The audit cannot distinguish these from the printed values. Because the article's standard errors come from replicate weights, the Wald reconstruction used here is an approximation of the article's own variance and a passing kernel result is a consistency test, not a replication of the replicate-weight standard errors.

The derived Table 1 prevalence check agrees with the printed header, so the weighting of the percentages does not appear to be the source of the count discrepancies. The percentages in the Any row, 77.1 and 22.9, differ from the unweighted ratio of 98 to 36 out of 134, which is expected when survey weights are applied.

## Limitations & Scope of Verdict

The verdict covers four odds-ratio rows from Table 2 and the derived Table 1 prevalence cross-check. It does not cover the Rao-Scott chi-square p-values in Table 1, which cannot be recomputed from printed unweighted counts and weighted percentages without the design information. It does not cover the replicate-weight standard errors, which the article attributes to Fay BRR and which cannot be recomputed from the printed values, or the supplement file listed by precheck. The regression sample size of N = 27,712 is stated in the methods text but is not printed in Table 2. The citation-integrity lookup failed with HTTP 429, so no reference-level checks were run.

No figure was present in the cached full text, and no value in this audit was read from an image. Every number in this report is printed in the article, derived by the audit from printed values, or a rounding bound computed by the audit. The count discrepancies in Table 1 are recorded and were not counted as defects. The REPRODUCED_CLEAN verdict is limited to the checked values.
