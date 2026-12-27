# Audit Report: A model of disparities: risk factors associated with COVID-19 infection.

- Work ID: `psyc-pmc7387879`
- Track: `psych-behavior`
- DOI: `10.1186/s12939-020-01242-z`
- PMCID: `PMC7387879`
- Journal: International journal for equity in health

## Target Work & Canonical Source Anchors

- `pmc_pmc7387879` (`jats_xml`), the full-text JATS XML of the article.

The target is a retrospective study of patients tested for SARS-CoV-2 in the Providence Health System. Table 1 reports 34,503 tested patients: 2,578 tested positive and 31,925 tested negative. Table 2 reports the final multivariable logistic model as odds ratios, 95% confidence intervals and p-values. The methods name SAS EG and do not name a confidence-interval method. The supplementary covariate definitions referenced in the methods were not retrieved; no check depends on them.

## Audited Claims & Verbatim Quotes

Each quote below is the exact string returned by the verified source lookup. Each check in `proof.json` uses the quote shown for its row.

1. Table 1, gender rows: "Gender Female 21,209 59.6 1352 52.4 19,219 60.2 Male 13,924 40.4 1225 47.5 12,699 39.8 Education Education < 12 years".
2. Table 1 header: "Table 1 Study Participant Demographics and Characteristic Tested patients ( N = 34,503)".
3. Results text: "59.6% (21,209) were female, 12% (4183) were identified as non-white race, and 66% (22,610) had at least one comorbidity."
4. Results text: "Being employed (OR 1.85; 95% CI 1.39-2.46, p = 0.02), or retired (OR 2.06; 95% CI 1.54-2.76, p < 0.0001) was associated".
5. Table 2, Employment block: "Employed 1.85 [1.39-2.46] <.0001 Not Employed 1.41 [1.05-1.91] 0.024 Retired 2.06 [1.54-2.76] <.0001".
6. Table 2, Education block: "12 years 1.02 [1.01-1.14] 0.0435 Employment Student".
7. Table 2, Clinical diagnosis block: "Diagnosis of Kidney Disease 1.03 [1.01-2.3] 0.0385 Diagnosis of HIV/AIDS 1.43 [1.03-2.63] 0.0252".
8. Methods: "Missing data was recoded as unknown and included in the analysis."

## Deterministic Forensic Verification

Rows run: 84 count rows of Table 1, each with three printed percentages (positive, negative and total columns), giving 252 percentage cells. Each cell was recomputed from its count and the column denominator (34,503, 2,578 or 31,925) and compared with the printed value at the printed decimals. Only one cell failed, the female total. The partition blocks (age, employment, race, ethnicity, religious affiliation, relationship, language, body mass index, chronic conditions, polypharmacy, primary care affiliation, region and communal living) were summed against their column totals; all sum exactly except the gender block. Table 2: 68 odds-ratio rows were checked for point containment in the CI and for agreement between the CI and the p-value under half-unit rounding bounds. Text values that match table cells were checked as well.

Rows sealed: 6 kernel checks, all printed as discrepancies (FINDING_CONFIRMED). Rows not sealed are listed below with reasons.

Sealed checks:

- chk-1, supplement_conservation (gender). Female 21,209 plus male 13,924 is 35,133, which exceeds the printed N of 34,503 by 630. Gender is a two-level partition of tested patients, so the excess cannot be a footnoted subgroup.
- chk-2, contingency (female row). The printed positive and negative female counts (1,352 and 19,219) sum to 20,571, not the printed 21,209 (difference 638). 21,209/34,503 is 61.47%, not the printed 59.6%. The printed 59.6% reproduces from 20,571 (59.62%).
- chk-3, claim_consistency (Employed). The Results text prints p = 0.02 for the Employed odds ratio of 1.85 (CI 1.39-2.46). Table 2 prints <.0001 for the same row. The kernel found both the value and the qualifier different.
- chk-4, log-ratio CI midpoint (Education under 12 years). OR 1.02 with CI 1.01-1.14. The log-scale midpoint of the CI is 1.073 and the asymmetry z is 1.64. The printed p of 0.0435 corresponds to an upper limit near 1.04, not 1.14.
- chk-5, log-ratio CI midpoint (kidney disease). OR 1.03 with CI 1.01-2.3. The log-scale midpoint is 1.524 and the asymmetry z is 1.87. The printed p of 0.0385 corresponds to an interval near 1.002-1.059, so the printed upper limit 2.3 does not match.
- chk-6, log-ratio CI midpoint (HIV/AIDS). OR 1.43 with CI 1.03-2.63. The log-scale midpoint is 1.646 and the asymmetry z is 0.59. The printed p of 0.0252 corresponds to an interval near 1.05-1.96, so the printed upper limit 2.63 does not match.

Not sealed (no kernel tests the item, or the method is not stated). Values are computed from printed numbers and are not asserted as model output:

- Financial insecurity (OR 1.10, CI 1.01-1.25, printed p 0.0392). The Results text reports this association as p = 0.04. The Wald p implied by the printed CI is about 0.08 (rounding-bound range 0.055-0.109). The printed CI excludes 1 and the printed p is below 0.05, so the two agree on significance and the odds-ratio kernel, which tests that agreement, does not fail. The log midpoint of 1.124 is also within its tolerance. This is the most consequential unsealed item, because the association is presented as significant and the printed p is not consistent with the printed CI on the Wald scale. It should be checked against the model output.
- Other religious affiliation (OR 1.01, CI 0.77-1.24, printed p 0.1453). The implied p is 0.93 (rounding-bound range 0.90-0.97).
- Unknown religious affiliation (OR 1.10, CI 0.97-1.25, printed p 0.8752). The implied p is 0.14 (range 0.11-0.18), so the printed p looks like a typo for a value near 0.17. Not sealed because the intended value cannot be determined.
- Western Washington, 11.3% of tested patients (Results text, quoted: "Regional differences in infection risk were evident, with Southern California and the Western Washington having the highest infection rates (15.7 and 11.3% of tested patients)"). No table row carries that label. The nearest row, Puget Sound (704 of 6,273), gives 11.2%. Not sealed, because the region is not defined in the text.

Text values that reproduce from Table 1 counts: 22,610 with at least one comorbidity (34,503 minus 11,893 with none; 65.5%, printed as 66%); 4,183 non-white (12.1%, printed as 12%); 2,578 positive (7.5%) and 31,925 negative (92.5%); 924 (36%) and 240 (9%) of positive patients (35.8% and 9.3% of 2,578); 15.7% for Southern California (605 of 3,852); 4.3% for Oregon (454 of 10,486); 4.7% for Alaska (86 of 1,837).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the gender block, the female count that reproduces the printed 59.6% is 20,571 (59.62% of 34,503). The printed 21,209 would give 61.47% over the same denominator, and 59.6% would require a denominator of about 35,586, which is not the printed N. With 20,571 female and 13,924 male, the gender rows total 34,495, eight below 34,503. The methods say missing data were recoded as unknown and included, but no unknown-gender row is printed, so the eight are not explained in the text.

For the education row, a printed p of 0.0435 with OR 1.02 implies a log-scale standard error of about 0.0098 and a Wald interval of about 1.0006-1.0398. The printed upper limit of 1.14 implies a standard error of 0.0309 and a two-sided p of 0.52. For the kidney row, the printed p of 0.0385 implies a standard error of about 0.0143 and an interval of about 1.002-1.059; the printed upper limit of 2.3 implies a p of 0.89. The sensitivity question is which printed value is wrong. The paper does not say, and these checks do not decide it.

For the HIV/AIDS row, the printed p of 0.0252 implies a standard error of about 0.160 and an interval of about 1.05-1.96; the printed interval implies a standard error of 0.239 and a p of 0.13.

For the Employed row, the odds ratio and CI are the same in both places. The rounding bound on 0.02 is 0.015-0.025, and no value in that range satisfies p < 0.0001. The Wald p implied by the printed CI is below 0.0001 (z = 4.22).

## Falsification Checks & Alternative Explanations

- Gender (chk-1, chk-2). Alternatives checked: (a) the female count is a typo and the percentage is correct: this requires a denominator of about 35,586, which is not printed; (b) the female count is correct and the percentage is wrong: this would give 61.5%, which is not printed; (c) a different denominator: no other N is printed for the gender rows; (d) a footnoted exclusion: Table 1 has no footnote on gender, and the methods say missing data were included as unknown. None of these reproduces 21,209 with 13,924 and 59.6%.
- Employed p-value (chk-3). Alternatives checked: the adjacent Not Employed row prints 0.024, which rounds to 0.02, so the text value may have been taken from that row. Either way, the printed Employed p-value of <.0001 is not reproduced by the text value.
- Education, kidney and HIV/AIDS intervals (chk-4, chk-5, chk-6). Alternatives checked: a profile-likelihood, exact or Firth interval. The paper names SAS EG and a logistic model but no interval method. For the education row (n = 9,565 in Table 1), a profile interval would be close to symmetric on the log scale, so the method cannot account for the asymmetry. For the kidney row (65 patients, 6 positive), sparse data can produce asymmetric intervals, but the printed p of 0.0385 still fixes the curvature near the odds ratio, and an upper limit of 2.3 is not reachable under that curvature. The HIV/AIDS row (141 patients, 13 positive) is the closest call, since a sparse cell can give a mildly asymmetric interval; the paper names no such method, and the printed p of 0.0252 implies an upper limit near 1.96, not 2.63. A profile interval was not computed because patient-level data are not printed, so this reasoning is a bound, not a computed result.
- Missing data. Some Table 1 blocks print an unknown row, so the gender gap is not explained by a general missing-data convention in the table.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on six sealed checks. It is provisional: the checks use printed numbers only, and no patient-level data were analysed. The supplementary covariate definitions were not retrieved. The stepwise model selection cannot be reproduced from the printed results. The unsealed items above were not used in the verdict. The financial-insecurity row is the most consequential of them. The sealed items were judged not to change the direction of the printed associations; that is a judgment from the printed values, not a computed result. The paper's causal and policy conclusions are outside the scope of these checks.
