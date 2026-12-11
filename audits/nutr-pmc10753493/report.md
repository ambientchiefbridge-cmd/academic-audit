# Audit Report: Association of vancomycin-induced acute kidney injury with trough versus AUC monitoring in patients receiving extended durations of therapy.

- Work ID: `nutr-pmc10753493`
- Track: `nutrition-epi`
- DOI: `10.1017/ash.2023.490`
- PMCID: `PMC10753493`
- Journal: Antimicrobial stewardship & healthcare epidemiology : ASHE

## Target Work & Canonical Source Anchors

The audited source is the PMC full-text JATS XML for PMC10753493, retrieved through the canonical eutils efetch endpoint (SHA-256 `ae7d44e35db5c5132e48f806353dcbae9e7482bb8495842e9ff01d5fbc7e2e5d`). The paper is a retrospective cohort of 582 adults receiving IV vancomycin, with 318 patients in a trough monitoring group and 264 in an AUC monitoring group. The median duration of therapy was 23 days. The paper reports three tables: Table 1 (baseline characteristics and comorbidities), Table 2 (primary and secondary outcomes), and Table 3 (a multivariable logistic regression for acute kidney injury). The Methods state the tests used: Student t or Mann-Whitney U for continuous variables, Pearson chi-square for categorical variables with five or more patients, and Fisher exact test for smaller categories. The JATS record carries no supplement files for this paper. Every number in this report is either printed in the paper, derived from printed numbers by the arithmetic stated beside it, or recomputed by the deterministic checks listed in the proof bundle.

## Audited Claims & Verbatim Quotes

The primary claim is that acute kidney injury occurred in 45.6 percent of the trough group and 28.4 percent of the AUC group (p less than 0.001). The Table 2 row that carries this claim reads, verbatim: "Acute kidney injury b 220 (37.8) 145 (45.6) 75 (28.4) <0.001". The regression claim is that AUC monitoring was associated with a lower incidence of AKI, with the abstract reporting "OR 0.46, 95% CI [0.31-0.69]".

Table 1 supplies two further claims that were recomputed. The gender row reads "(male) 339 (58.2) 187 (58.8) 152 (57.6) 0.765". The diabetes row reads "History of diabetes mellitus with complications b , d 65 (11.3) 20 (6.3) 45 (17.4) <0.001". The Table 1 footnote states "n = 576 for history of congestive heart failure, history of diabetes mellitus without complications, history of diabetes mellitus with complications, and history of stage 1 and 2 chronic kidney disease." The Methods sentence that fixes the test choice reads "Pearson's chi-square was used for categorical variables that included five or more patients."

## Deterministic Forensic Verification

Four checks were run. Checks 1 to 3 are contingency checks on printed 2x2 counts. Check 4 is a z-type nhst check on a statistic derived from the printed adjusted odds ratio interval.

Check 1 tested the AKI comparison with the table [[145, 173], [75, 189]], where 173 and 189 are the non-events derived by subtraction from the printed group sizes of 318 and 264. The printed percentages 45.6 and 28.4 were reproduced. The rounding intervals admit exactly one integer each: 45.6 percent of 318 gives an interval of 144.85 to 145.17, admitting only 145, and 28.4 percent of 264 gives 74.84 to 75.11, admitting only 75. The recomputed Pearson chi-square without continuity correction is 18.13 on 1 degree of freedom, p = 2.07e-05. With Yates correction it is 17.40, p = 3.03e-05. Both are below the printed bound of 0.001. The Table 2 row marginals are internally consistent: 145 plus 75 equals 220, and the stage counts 70 plus 34 plus 41 equal 145 and 42 plus 20 plus 13 equal 75.

Check 2 tested the gender row with the table [[187, 131], [152, 112]]. The printed percentages 58.8 and 57.6 were reproduced, and the admitted integer sets are 187 of 318 and 152 of 264. The recomputed chi-square is 0.0896 on 1 degree of freedom, p = 0.7647, which rounds to the printed 0.765.

Check 3 tested the diabetes-with-complications row. The printed 17.4 percent reproduces with an AUC denominator of 258, the value obtained from the footnote total of 576 minus the trough group of 318. With the column header value of 264, 45 of 264 gives 17.05 percent, which would print as 17.0 or 17.1, so the printed figure matches 258 and not the header. The recomputed chi-square is 17.70 on 1 degree of freedom, p = 2.59e-05.

Check 4 derived a z statistic from the printed CI. The standard error of ln(OR) is (ln 0.69 minus ln 0.31) divided by 3.92, which equals 0.2041. The magnitude of z is 3.80, two-sided p = 1.42e-04. This statistic is derived, not printed. Across the rounding bounds of the OR (0.455 to 0.465) and of the interval endpoints, the magnitude of z ranges from 3.64 to 3.97 and p from 7.1e-05 to 2.7e-04. All of these lie below 0.001.

The Table 2 mortality row (41 of 318 and 22 of 264, p = 0.078) was also recomputed by hand: the chi-square is 3.11 and p = 0.0780. It was not submitted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram draws the two printed AKI proportions as bars on a common scale of 455 pixels for 50 percent. The bar lengths are drawn from the printed percentages, so they are read from printed values and not from any figure image.

The counterfactual question for the AKI comparison is how much the conclusion depends on the chosen denominator. If the AUC group were treated as 258 patients rather than 264, the rate would be 75 of 258, or 29.1 percent, and the chi-square would be 16.48 with p = 4.91e-05. The conclusion of a difference below 0.001 is unchanged under this alternative. The printed 28.4 percent is, however, not reproduced under a denominator of 258, which indicates that the 264 denominator is the one used for the AKI row.

For the diabetes row the reverse holds. The printed 17.4 percent reproduces only with 258, so the comorbidity rows appear to use the footnote total. This is recorded as an observation. It does not change any printed p value that was checked, and it was not counted as a defect because the footnote states the reduced n for these rows.

The logistic regression check has a sensitivity range set by rounding. Across the admissible OR and endpoint values, the magnitude of z moves between 3.64 and 3.97. The printed bound p less than 0.001 holds across the full range. The adjusted model itself, with its covariates, cannot be recomputed from the printed summary, so the check verifies only the interval arithmetic.

## Falsification Checks & Alternative Explanations

The falsification step asked whether the matching of printed values could arise without the printed data being internally consistent. For each contingency check, the methods quote fixes the choice of Pearson chi-square for the categorical rows, and the Fisher exact test is reserved for small categories, which do not occur in the checked rows. Under the Pearson choice, the chi-square and p values were reproduced, so the printed tests are consistent with the stated method.

The second alternative explanation is that the AUC denominator differs across rows. The data are consistent with two denominators: 264 for the AKI and gender rows and 258 for the comorbidity rows. The footnote explains the comorbidity rows with n = 576 overall, which implies six patients missing from the AUC group for those variables. The Charlson stage counts in Table 1 sum to 576 overall, 318 in the trough group, and 258 in the AUC group, consistent with that footnote. This difference in denominators across rows is recorded as a discrepancy.

A third alternative is that the z statistic in check 4 matches by construction because it was derived from the same interval. This is acknowledged. The check confirms that the printed interval and the printed p value are arithmetically compatible on the log-odds scale. It does not confirm the adjusted estimate.

## Limitations & Scope of Verdict

The verdict covers the four checks listed in the proof bundle and nothing beyond them. The verdict does not evaluate the causal design, the confounding structure, the choice of covariates, or the backwards-elimination procedure used for Table 3. The Mann-Whitney and t-tests for continuous rows were not recomputed because the paper reports medians with IQR and means with SD without the underlying data. The ICU length of stay and total length of stay comparisons were not recomputed for the same reason. The adjusted model in Table 3 was not refit. No supplementary data were present in the JATS record. The verdict is limited to the arithmetic consistency of the printed tables and the abstract, and it applies to the cached PMC version retrieved for this audit.
