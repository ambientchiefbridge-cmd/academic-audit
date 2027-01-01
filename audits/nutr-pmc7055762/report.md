# Audit Report: Longitudinal Risk Prediction of Chronic Kidney Disease in Diabetic Patients Using a Temporal-Enhanced Gradient Boosting Machine: Retrospective Cohort Study.

- Work ID: `nutr-pmc7055762`
- Track: `nutrition-epi`
- DOI: `10.2196/15510`
- PMCID: `PMC7055762`
- Journal: JMIR medical informatics

## Target Work & Canonical Source Anchors

- `pmc_pmc7055762` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7055762&retmode=xml` (SHA-256: `78b4a70fe1b1bcb1f69cfe7675a3822e63801496cf98b48ffecb8237a918661a`)

The paper is a retrospective cohort study of 14,039 adults with type 2 diabetes from a single institution's repository, using gradient boosting models to predict one-year diabetic kidney disease (DKD) risk at yearly landmark times after diabetes onset. The printed cohort description gives 14,039 patients with 4,785 (34.08%) DKD cases. Table 3 reports eligible patients, DKD cases, age, sex and race at each landmark; Table 4 compares the training set (n = 11,184) and testing set (n = 2,855) at each landmark. The figures are image-only in the cached source, and the Multimedia Appendix 1 feature list was not retrieved. The audit uses the JATS full text cached for this work; the audit checks printed counts and percentages, not the model outputs.

## Audited Claims & Verbatim Quotes

The audited claims are the printed percentages and p values of Tables 1, 3 and 4, and the cohort percentage in the Methods. Each check quotes the source table row it tests. Representative verbatim passages:

- Table 3, landmark 4 row: "4 3006 (73.09) 740 (25.73) 56 (12) 1480 (49.23) 1941 (64.57)" (the DKD percentage printed as 25.73).
- Table 3, landmark 0 row: "0 10,705 (76.25) 1673 (15.63) 58 (13) 5229 (48.84) 7221 (67.45)" (the sex percentage printed as 48.84).
- Table 4, sex row: "Sex (male), n (%) 0 4183 (49.07) 1046 (47.96) .98 1 3023 (48.96) 759 (48.01) .98" with the footnote "P value is based on two-sample t test for age and two-sample proportion test for the other comparisons."
- Table 4, race row: "Race (white), n (%) 0 5776 (67.76) 1445 (66.25) .97 ... 3 2123 (65.24) 548 (63.79) .95".
- Results: "found no significant differences (Table 4)".

Where a value is printed, it is quoted. Where a value is derived (the non-DKD, non-male and non-white counts in the Table 4 two-by-two tables, computed as eligible minus printed count), the binding uses a two-cell difference of two printed numbers. No derived value is asserted as printed.

## Deterministic Forensic Verification

The bundle contains 23 kernel checks. Ten reproduce within the kernel's printed-precision tolerance: Table 1 percentages (11 counts over N = 14,039), Table 3 eligible, DKD (landmarks 0 to 3), sex (landmarks 1 to 4) and race columns, and the five Table 4 DKD rows with their p values (chi-square without continuity correction, the named two-proportion test). Thirteen do not reproduce and are sealed as discrepancies:

1. Table 3, DKD, landmark 4: printed 25.73%; 740/3,006 = 24.62%. No whole-number count from the printed denominator 3,006 gives 25.73%. The value 25.73% is reproduced by 740/2,876, and 2,876 is not printed anywhere in the paper (kernel verdict CONTINGENCY_MARGIN_IMPOSSIBILITY).
2. Table 3, sex, landmark 0: printed 48.84%; 5,229/10,705 = 48.846%, which rounds half-up to 48.85%. The printed value matches truncation, not rounding. Difference 0.006 points, one unit in the second decimal.
3. Table 4, race, testing arm, landmark 3: printed 63.79%; 548/859 = 63.795%, which rounds to 63.80%. No integer denominator near 859 gives 63.79% from 548. Difference 0.005 points, again matching truncation.
4. Table 4, sex, all five landmarks (p values): printed 0.98, 0.98, 0.95, 0.98, 0.97; the named two-sample proportion test (chi-square without continuity correction) gives 0.353, 0.498, 0.068, 0.484, 0.470.
5. Table 4, race, all five landmarks (p values): printed 0.97, 0.97, 0.97, 0.95, 0.89; the same test gives 0.180, 0.307, 0.395, 0.429, 0.217.

The kernel returns CONTINGENCY_MARGIN_IMPOSSIBILITY for items 1 to 5, because none of the mismatched p values changes a significance decision; for the sex and race rows the printed and recomputed values are both above 0.05.

Counts as run by script after the final seal: 23 checks, 10 passed, 13 sealed as discrepancies. Printed percentages tested: 61 (11 in Table 1, 20 in Table 3, 30 in Table 4 arms); three miss (items 1 to 3). Printed p values tested: 15 in Table 4 (five DKD rows reproduce).

Rows near a threshold: the DKD p values at landmark 2 (printed 0.05, recomputed 0.045 under the named test; 0.050 under Yates) and at landmark 3 (printed 0.41, recomputed 0.412) sit at the rounding boundary and are within tolerance. The Table 1 percentages reproduce at printed precision.

Not sealed, with reasons:
- Table 4 age p values (0.98, 0.98, above 0.99, 0.96, 0.99). The footnote names a two-sample t test, but no t statistic is printed, so a kernel check cannot bind one. From the printed means, SDs and n, pooled t tests give two-sided p = 0.203, 0.405, 0.811, 0.144 and 0.269. These are derived values, not printed ones. The printed values are not reproduced by unadjusted tests.
- Text: "correct identification of 503 patients with DKD" at landmark 4. The year-4 testing set in Table 4 has 640 eligible patients and 154 DKD cases, so 503 true positives cannot come from that set; the population for the 503 figure is not stated. Unsealed: no printed denominator.
- Text: "15 common types of clinical observations". Table 1 lists 11 data domains. Unsealed: the text count and the table rows are different quantities.
- Text: Table 1 eligible features sum to 6,565, while the Results give 22,331 initial features less 15,707 excluded, or 6,624. Table 1 footnote a states that it does not include all distinct concepts, so the rows are not a partition. Unsealed.
- Text: AUROC described as "an increasing trend" over years 2 to 4, but the printed values are 0.83, 0.78 and 0.82. Unsealed: a description of a trend, not a kernel quantity.
- Figure 1 (cohort flow) and Figures 5 and 6 (AUROC, calibration) are image-only in the cached source; values read from them are not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each discrepancy the counterfactual is the value that reproduces the printed one. Item 1 would reproduce at a landmark-4 DKD denominator of 2,876 (740/2,876 = 25.73%). Item 2 would reproduce under truncation rather than rounding (5,229/10,705 truncated to two decimals is 48.84%). Item 3 has the same truncation pattern (548/859 truncated is 63.79%). For the p values in items 4 and 5, the one-sided and two-sided values are both reported below; neither tail reproduces the printed values (for example, sex landmark 0: two-sided 0.353, one-sided 0.177 or 0.823; the printed value 0.98 matches neither).

Sensitivity to the test: under the named test (chi-square without Yates correction), the sex and race p values are 0.07 to 0.50 and 0.18 to 0.43. Yates-corrected values are 0.07 to 0.52 and 0.19 to 0.45. Fisher exact values are 0.07 to 0.50 and 0.18 to 0.45. No standard form of the test reproduces the printed 0.89 to 0.98. One non-standard calculation does come close: dividing the difference in proportions by the pooled standard deviation without the sample-size term gives two-sided values of 0.982, 0.9847, 0.952, 0.979 and 0.974 for sex (derived), which round to all five printed values (0.98, 0.98, 0.95, 0.98, 0.97). The same calculation matches only the first race value (0.974, printed 0.97); the others are 0.977, 0.978, 0.976 and 0.956 against printed 0.97, 0.97, 0.95 and 0.89. For age it gives 0.976, 0.981, 0.994, 0.955 and 0.960 against printed 0.98, 0.98, above 0.99, 0.96 and 0.99. The paper does not describe such a calculation, and it is not a two-sample test, so this is an observation about a possible source and not an explanation. The paper names only the two-proportion test, so the named test is the one applied in the sealed checks.

Derived versus printed values: every count in Table 1, Table 3 and Table 4 eligible rows is printed. The non-DKD, non-male and non-white counts in the Table 4 two-by-two tables are derived by subtraction and are bound as differences of two printed numbers. Percentages, p values and denominators are printed. The 2,876 denominator in item 1 and the one-sided and two-sided p values are derived by the reviewer and are not printed in the paper.

## Falsification Checks & Alternative Explanations

For each discrepancy, the benign explanations were tested against the paper's stated methods:

- Denominator explanations. Table 3 has no missing-data footnote. The Methods describe missing values as handled inside the model, so no reduced denominator is stated. The Table 3 landmark-4 denominator that reproduces 25.73% (2,876) is not printed.
- Rounding. Items 2 and 3 differ from the printed value by 0.006 and 0.005 percentage points, respectively, and both match truncation. The kernel's half-unit tolerance is 0.005 at two decimals; item 2 lies outside it (0.0063 points) and item 3 lies just outside it (0.0051 points). Both are sealed.
- Test choice. The footnote names a two-sample t test for age and a two-sample proportion test for the other comparisons. Only the named proportion test is used for the sealed sex and race checks; Yates and Fisher forms are reported above for completeness and do not reproduce the printed p values.
- Multiple-comparison correction. Bonferroni correction across the five landmarks would give adjusted values of 1.00 for several rows, and it does not reproduce the landmark-3 sex value (raw 0.484 times 5 is 1.00, printed 0.98) or the landmark-2 sex value (raw 0.068 times 5 is 0.34, printed 0.95). No single standard correction applied to the whole table reproduces all ten printed values, so the correction is not treated as the explanation.
- Two-sided versus one-sided. Both tails were computed for item 4 and item 5; neither reproduces the printed p values.
- Age t tests. Pooled t tests give two-sided p values of 0.203, 0.405, 0.811, 0.144 and 0.269; Welch forms differ by no more than 0.006 at any landmark. They are reported as derived values only, because no t statistic is printed.

## Limitations & Scope of Verdict

The verdict covers the printed percentages and p values of Tables 1, 3 and 4, and the cohort percentage in the Methods. It does not cover the predictive model, its AUROC, AUPRC, sensitivity, specificity, calibration or the bootstrap intervals, none of which can be recomputed from printed tables. The Multimedia Appendix 1 feature list was not retrieved. Figure 1 and Figures 5 to 7 are image-only in the cached source, and values read from them are not used. The age t-test p values are not sealed because no t statistic is printed. The 503 true-positive figure in the Results and the "15 common types" statement are unsealed. The verdict makes no statement about the model's validity, generalizability or clinical use, and the paper's own limitations section is not evaluated.
