# Audit Report: Concurrent Antidepressant Use and Metastasis Risk Among Women Receiving Tamoxifen for Breast Cancer: A Real-World Cohort Study.

- Work ID: `appl-pmc13626258`
- Track: `applied-econ`
- PMCID: `PMC13626258`
- Journal: Psycho-oncology (2026)

## Target Work & Canonical Source Anchors

The audited article is a 2026 Psycho-oncology cohort study of women receiving tamoxifen for breast cancer in the Merative MarketScan claims databases. It compares women who filled antidepressant prescriptions concurrently with tamoxifen against tamoxifen-only users, using time-dependent Cox models for metastasis risk. The analytical cohort is 14,771 women, of whom 4780 were concurrent users and 9991 were nonusers, as stated in the abstract and Results. The canonical source is the PubMed Central JATS XML for PMC13626258, cached locally with its full-text file, media manifest and S3 manifest.

Precheck found two tables, two figures, one supplementary file and no code repository. No retraction, expression of concern or prior-scrutiny notice was flagged. The JATS was the only source used. The figure images were not digitized, and the supplementary file was not parsed.

Table 1 gives baseline characteristics by concurrent use, with counts and column percentages for categorical variables, mean and SD for age and Charlson index, and median (IQR) for time to initiation and time on tamoxifen. Table 2 gives unadjusted and adjusted hazard ratios (HR) with 95% confidence intervals and p-values for exposure, exposure duration and CYP2D6 inhibition degree, in three models. The adjusted model b HR for concurrent antidepressant use is 0.99 (0.81 to 1.21), p = 0.9469.

## Audited Claims & Verbatim Quotes

The abstract's Results sentence reads "Among 14,771 women (mean age: 51 ± 10 years), 4780 (32.4%) used tamoxifen concurrently with an antidepressant." The metastasis sentence reads "During follow-up, 443 patients (3.0%) developed metastasis: 161 of 4780 concurrent users (3.4%) versus 282 of 9991 nonusers (2.8%)." The Results cohort sentence reads "14,771 patients met the inclusion criteria and comprised the analytical cohort." The Table 1 header reads "Total ( N = 14,771) Yes ( n = 4780) No ( n = 9991)."

The three Table 1 splits quoted for the checks are the insurance-type block ("Commercial 4013 (84.0%) 8557 (85.6%) 12,570 (85.1%) Medicaid 543 (11.4%) 694 (6.9%) 1237 (8.4%) Medicare 224 (4.7%) 740 (7.4%) 964 (6.5%)"), the age-group block ("Age group < 35 108 (2.3%) 223 (2.2%) 331 (2.2%) 35-44 1003 (21.0%) ...") and the region block ("Region South 2088 (43.7%) 3874 (38.8%) 5962 (40.4%) ... Unknown 544 (11.4%) 713 (7.1%) 1257 (8.5%)").

## Deterministic Forensic Verification

Five contingency checks were run with the contingency kernel. Each check takes printed cell counts, printed row totals, and printed column denominators, and recomputes the row and column sums and each printed percentage at the printed number of decimals.

Table 1 insurance type (three rows, two columns): the Yes column (4780) and No column (9991) reconcile to the row totals 12,570, 1,237 and 964. The six printed column percentages reproduce: 84.0, 11.4 and 4.7 for Yes; 85.6, 6.9 and 7.4 for No.

Table 1 age group (five rows, two columns): row totals 331, 2,986, 7,299, 3,092 and 1,063 reconcile to the column totals 4,780 and 9,991. All ten printed column percentages reproduce, for example 108 of 4780 gives 2.3 and 810 of 9991 gives 8.1.

Table 1 region (five rows, two columns): row totals 5,962, 2,895, 2,559, 2,098 and 1,257 reconcile to the column totals. All ten printed column percentages reproduce, for example 2,088 of 4780 gives 43.7 and 713 of 9991 gives 7.1.

Abstract concurrent-use figure: 4780 of 14,771 gives 32.36, which rounds to the printed 32.4. The two cell counts 4780 and 9991 sum to 14,771.

Results metastasis counts: 161 of 4780 gives 3.37 (printed 3.4); 282 of 9991 gives 2.82 (printed 2.8); 443 of 14,771 gives 2.9993 (printed 3.0). The two group counts sum to the printed 443.

Sibling-variable rule: the three Table 1 splits are sibling variables of the same table, and all three were run. None failed, so there is no failing sibling to list. The total-column percentages (for example 40.4 for the total South row) were not used in any check. Counts: five checks run, five sealed.

The Table 2 hazard ratios (21 cells across unadjusted, adjusted model a and adjusted model b) were not sealed. A Wald p-value was reconstructed outside the kernel from each printed interval on the log scale, with each printed HR and interval endpoint shifted by half a unit in the last printed digit. Every printed p-value lies inside its reconstructed band, so no discrepancy is recorded from that comparison.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram shows the path each check takes: printed counts and denominators give exact percentages, the exact percentages are rounded to the printed decimal, and the rounded values are compared with the printed values.

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity is low because the printed counts are exact integers and the denominators are printed. For each percentage the exact value lies within a few hundredths of a point of the printed value, which is inside half a unit in the last printed digit. No rounding band changes a verdict. The most sensitive printed value in the five checks is the abstract's 32.4 percent, whose exact value 32.36 is 0.04 from the rounding boundary at 32.35; it still rounds to 32.4.

## Falsification Checks & Alternative Explanations

No discrepancy was found in any of the five sealed checks. Observations recorded without counting:

1. Table 2, unadjusted model, Strong inhibition: HR 0.42 (0.18 to 1.02), printed p = 0.0559. The Wald p reconstructed from the printed interval is 0.0499. The full rounding band (0.0428 to 0.0578) contains the printed value, but the point estimate sits at the 0.05 boundary. The same row in adjusted model a (printed p = 0.0566) and adjusted model b (printed p = 0.0326, HR 0.38) shows the same pattern. These are near-threshold rows and were not counted.
2. Table 2, Mixed c row, unadjusted model: HR 1.39 (1.04 to 1.87), printed p = 0.0271. The reconstructed point p is 0.0278 and the band is 0.0243 to 0.0317, which contains the printed value.
3. The Results text states that concurrent use was "not significantly associated with metastasis risk (HR = 0.99; 95% CI: 0.81-1.21)." This matches Table 2, adjusted model b, and the printed p of 0.9469 is inside the reconstructed band.

Alternative explanations for the near-threshold rows: the Cox models are described as time-dependent and stratified, so the printed p-values may use a robust or stratified variance that the Wald reconstruction does not capture. The reconstruction is therefore approximate for every Table 2 cell, and no Table 2 verdict is made here.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on five substantive contingency checks, covering the printed counts and percentages in Table 1 (three splits), the abstract's concurrent-use figure and the Results metastasis counts. The verdict does not evaluate the Cox models, the hazard ratios in Table 2 beyond the reconstructed Wald comparison, the stratification scheme, the CYP2D6 inhibitor classification, the claims-based exposure and outcome definitions, the metastasis ascertainment in claims, or the causal reading of the associations. The MarketScan microdata were not available, so no count was re-derived from patient-level records. The figure images and the single supplementary file were not read. The Table 1 total-column percentages were not used. The verdict applies only to the printed counts, denominators and percentages named above.
