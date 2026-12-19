# Audit Report: Comparison of Machine Learning Methods With Traditional Models for Use of Administrative Claims With Electronic Medical Records to Predict Heart Failure Outcomes

- Work ID: `nutr-pmc6991258`
- Track: `nutrition-epi`
- DOI: `10.1001/jamanetworkopen.2019.18962`
- PMCID: `PMC6991258`
- Journal: JAMA Network Open

## Target Work & Canonical Source Anchors

- `pmc_pmc6991258` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6991258&retmode=xml` (SHA-256: `fc78271847baf7e0a86c662cda405cae51bcfd926549a0204296e36d6aad7cb7`)

The target is a prognostic study of 9502 Medicare-enrolled patients with heart failure from two health care provider networks in Boston, Massachusetts. It compares logistic regression, LASSO, CART, random forest and gradient boosting models with and without electronic medical record variables, for four outcomes. The cached JATS XML is the canonical source for every number below. The cached editorial metadata records receipt on 2019-08-20, acceptance on 2019-11-14 and publication on 2020-01-10. The article prints three tables and two figures. Precheck found no trial identifiers, no funding groups, and no retracted references. The Crossref update records in the cache are empty. The reference-level citation screen returned HTTP 429 (Too Many Requests) and checked zero references, so citation integrity is not assessed in this bundle.

## Audited Claims & Verbatim Quotes

The Table 1 header reads "Training (n = 6113)", "Testing (n = 3389)" and "Total (N = 9502)". The Methods state: "Distributions of all predictor variables were reported for training and testing data separately." The Abstract states the study included "9502 Medicare-enrolled patients with HF from 2 health care provider networks in Boston, Massachusetts." The Table 1 race block reads "Race/ethnicity White 5571 (91.1) 2853 (84.2) 8424 (88.7) 21.1", with the Black and Other rows following.

Three claims were tested. First, the training and testing counts in each mutually exclusive category block sum to the printed group sizes and to the printed totals. Second, each printed count and percentage pair reproduces its group denominator at one decimal. Third, the raw means in the claims-based section of Table 1 are consistent with the training and testing means under weighting by group size. Table 2 and Table 3 report C statistics, confidence intervals, Brier scores, and DeLong p values. Those values depend on patient-level predictions that are not printed, so they were not recomputed.

## Deterministic Forensic Verification

Table 1 has 75 rows that report a count with a percentage in each of the training, testing and total columns. Those 75 rows contain 225 printed cells. Every one of the 225 printed percentages reproduces from its printed count and denominator (6113 for training, 3389 for testing, 9502 for total) within the one-decimal rounding interval. The 11 rows reported as mean (SD) values, and the Left-ventricular assist device row, whose training cell is printed as a bare zero, were excluded from the percentage count.

Eight mutually exclusive category blocks were checked with the contingency kernel: Race/ethnicity (3 rows), HF class (claims based) (5 rows), No. of prior HF hospitalizations (3 rows), Total No. of HF medication classes (6 rows), BMI (5 rows), B-type natriuretic peptide quartile (5 rows), HF class (3 rows), and No. of prior all-cause hospitalizations (3 rows). That is 33 rows and 8 checks. In all 8 blocks the training column sums to 6113, the testing column sums to 3389, each row sums to its printed total, and all 99 printed percentages in those blocks reproduce. All 8 checks were sealed as REPRODUCED_CLEAN. The remaining 42 count rows are multi-select items, not partitions, so no sum was asserted for them. The Standardized Difference column was not recomputed because the paper does not state the formula for categorical rows.

Raw means were checked by weighting training and testing means by group size against the printed total. The claims-based means, computed from the printed rounding intervals, are:

- Age, y: the group means imply a total of 77.6433 (interval 77.1433 to 78.1433) under full-N weighting; the printed total is 78 (rounding interval 77.5 to 78.5). Consistent: yes.
- No. of medications used: the group means imply a total of 8.5264 (interval 8.5214 to 8.5314) under full-N weighting; the printed total is 8.53 (rounding interval 8.525 to 8.535). Consistent: yes.
- Cardiologist office visits: the group means imply a total of 0.7935 (interval 0.7885 to 0.7985) under full-N weighting; the printed total is 0.79 (rounding interval 0.785 to 0.795). Consistent: yes.
- Any physician office visits: the group means imply a total of 8.3481 (interval 8.3431 to 8.3531) under full-N weighting; the printed total is 8.35 (rounding interval 8.345 to 8.355). Consistent: yes.
- Frailty score: the group means imply a total of 0.21 (interval 0.205 to 0.215) under full-N weighting; the printed total is 0.21 (rounding interval 0.205 to 0.215). Consistent: yes.

The socioeconomic status index does not conform. Training mean 58.40 and testing mean 57.78 imply a total of 58.1789 (interval 58.1739 to 58.1839), while the printed total is 58.01 (rounding interval 58.005 to 58.015). The gap between the implied interval and the printed interval is 0.1589 points. This gap is below the 0.2-point tolerance, so it is listed here as a discrepancy and left out of the checks in proof.json. The printed total would match the group means only if the training weight were 0.371; the actual weight is 0.6433. Rows not tested: the laboratory means (EF, BUN, creatinine, sodium, potassium) were not checked, because the number of patients with each laboratory value is not printed, and the BMI and BNP blocks show that the EMR section has missing categories, so the full-N weighting assumption does not hold for those rows.

Rows that sit near a rounding threshold (a printed percentage within 0.01 point of a half-unit boundary, still reproducing): Men (te), White (tot), Black (te), Other (te), Diastolic (te), Rheumatic or hypertensive (tr), >1 (te), Cohort entry diagnosis in outpatient claims (te), Mineralocorticoid receptor antagonists (tr), Hydralazine (tot), Loop diuretics (te), Nitrates (te), Potassium-sparing diuretics (tr), Thiazide diuretics (te), 0 (te), 2 (te), 3 (te), 5 (tr), 5 (te), Cardiomyopathy (tr), Cardiomyopathy (tot), Implantable cardioverter-defibrillator (tot), Depression (tr), Diabetic nephropathy (tr), Diabetic nephropathy (tot), Hyperlipidemia (te), Hypotension (te), Obesity (te), Other dysrhythmias (tr), Psychosis (te), Renal dysfunction (tot), Rheumatic heart disease (tot), Stable angina (tot), 0 (tr), 1 (tr), >1 (te), Healthy, 18-25 (te), Not recorded (tot), Highest (tr), Highest (tot), Second (te), Third (tr), Third (tot), Lowest (tr).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation path: the training count (6113) and testing count (3389) sum to the printed total (9502), and each printed percentage divides a count by its group denominator. All printed values in the eight counted blocks were taken as printed. The socioeconomic status discrepancy is the only raw-mean conflict in the table. Under full-N weighting the printed total of 58.01 would require a training weight of 0.371 instead of the actual 0.6433. No count in the table was altered to produce this result. The values were computed from the printed means and printed group sizes only. Printed values, derived values, and values read from a figure are distinguished as follows: all counts, percentages, means and CIs above are printed values; the sums, weighted means, implied intervals and weights are derived values; no value was read from a figure image.

## Falsification Checks & Alternative Explanations

Benign alternatives were considered for the socioeconomic status discrepancy. A different denominator for that mean (for example, patients with a non-missing socioeconomic index) would change the weights and could account for part of the gap. The paper does not disclose per-variable denominators, so this alternative cannot be tested from the article. The gap is nonetheless inside the 0.2-point tolerance, so the discrepancy stays out of the checks in proof.json.

For the percentage checks, the printed group denominators were the simplest explanation and reproduced every printed value. No alternative denominator was needed to reproduce a count or percentage. Multi-select rows were not summed because they are not partitions.

The contingency checks are margin and percentage reconciliations only. They include no p values, because the paper prints no p value for Table 1 comparisons. The Table 1 standardized differences were not recomputed because the paper does not state the formula for categorical variables, so no alternative formula was tested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the eight Table 1 partition-block checks listed in proof.json, all of which reproduced. It does not assess the predictive performance claims. The C statistics, confidence intervals, DeLong p values and Brier scores in Table 2 and Table 3 were not recomputed because the patient-level predictions and outcome data are not in the bundle. The Table 2 and Table 3 confidence-interval containment was not counted as substantive. The supplement was not examined, and the reference-level citation screen returned no results because the source service rate-limited the request. The verdict is limited to the arithmetic of the printed tables and makes no claim about the validity of the study design or the reported model comparisons.
