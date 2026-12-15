# Audit Report: Construction and Piloting of Attitude Towards Research Participation Scale for University Students

- Work ID: `educ-pmc8687690`
- Track: `education-policy`
- DOI: `10.2147/prbm.s333450`
- PMCID: `PMC8687690`
- Journal: Psychology Research and Behavior Management

## Target Work & Canonical Source Anchors

- `pmc_pmc8687690` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8687690&retmode=xml`

The target is a scale-development and validation article with three studies on university students in the Punjab region of Pakistan. Study I used exploratory factor analysis on 426 students (114 men and 312 women) and retained nine items on two factors. Study II reports a confirmatory factor analysis on 400 students (150 men and 250 women). Study III reports correlations with curiosity and religiosity on 162 students (71 men and 91 women). The canonical source is the PMC JATS XML anchor above. Figure 1 (the Study II measurement model) is an image and was not read numerically. The cached source contains no supplement.

## Audited Claims & Verbatim Quotes

The audit covered the test statistics and p values reported in the text and Table 3, the scale means and ranges in Table 2, and the correlation matrix in Table 3. Representative verbatim passages used as source locators:

- Study II model fit: "For two factors confirmatory factor analysis yielded a good model fit to the data [ χ 2 (22) = 59.65, p < 0.001, RMSEA = 0.06, CFI = 0.97, GFI = 0.97]."
- Study III correlations: "Table 3 shows the Pearson correlation between study variables."
- Study III sample: "which consisted of 162 students including both men (n = 71) and women (n = 91)"
- Table 2 descriptive line: "Positive ATRS 18.06 4.48 5-25 0.90"
- Table 3, positive attitude and negative attitude: "-0.56***"

## Deterministic Forensic Verification

Five checks were run. Printed values are the test statistics, degrees of freedom, p-value statements, sample sizes, and correlation coefficients. Derived values are the p values, t statistics, and matrix eigenvalues computed from those printed values.

- chk-1, Study II chi-square: chi-square(22) = 59.65 with p < 0.001 (printed). The recomputed two-sided p value is 2.5 x 10^-5 (derived), which is below 0.001, so the statement reproduces. The ratio of chi-square to degrees of freedom is 2.71 (derived), which matches the printed 2.71 in the text.
- chk-2, chk-3, chk-4, Study III correlations at n = 162 (df = 160): r = -0.56 with p < 0.001 gives t = -8.55 and p of about 9 x 10^-15 (derived). r = 0.40 with p < 0.001 gives t = 5.52 and p of about 1.3 x 10^-7 (derived). r = 0.25 with p < 0.05 gives t = 3.27 and p of about 0.0013 (derived). All three statements reproduce. The printed stars and text agree with the recomputed thresholds.
- chk-5, correlation matrix: the four-variable matrix from Table 3 with unit diagonal is positive semidefinite. Its smallest eigenvalue is 0.418 (derived). With correlations of this size the matrix is far from the boundary, so this check has little power to detect an error and is not counted as substantive.

Scale means were examined but not entered as checks. At n = 162 the granularity of a mean of integer totals is 1 / 162 = 0.0062 (derived), which is smaller than the 0.01 step of a two-decimal mean, so every two-decimal mean is feasible and a GRIM test cannot fail. The printed means 18.06, 7.96, 33.72 and 35.82 are therefore untested. The printed scale ranges are consistent with the item counts stated in the text: five positive items (5 to 25), four negative items (4 to 20), and nine SMPBS items on a 1 to 5 scale (theoretical range 9 to 45, printed observed range 18 to 45).

Scale-total arithmetic was also checked for the item counts: 20 items minus 2 removed minus 3 discarded gives 15 items entering factor analysis (derived), consistent with the text.

The overall verdict is REPRODUCED_CLEAN, resting on four substantive verified checks (chk-1 to chk-4). All four printed p statements are thresholds that the derived p values clear by a wide margin, so they confirm consistency between the printed statistics, the stated N, and the significance labels, not exact p values. The verdict covers only the checks listed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed p-value statements depend on the stated sample size of 162. Under the printed N the recomputed p values match the printed thresholds. The correlation statements depend on the printed N. The r = 0.25 statement with p < 0.05 would not reproduce at df = 40 (derived: t = 1.59 and p = 0.11), so the stated N of 162 is what makes that statement consistent. At df = 40 the r = 0.40 statement with p < 0.001 would also not reproduce (derived: p = 0.009), while the r = -0.56 statement would still reproduce (derived: p = 0.00012).

The RMSEA sensitivity is the one place where a printed value sits at a rounding edge. The printed RMSEA is 0.06. With chi-square 59.65, df 22, and N = 400, the recomputed RMSEA is 0.0655 using N - 1 in the denominator and 0.0654 using N (both derived). Both values round to 0.07 at two decimals. Under the N - 1 convention a printed 0.06 would require N of about 407 or more (derived). The difference from the rounding bound is 0.0005, which is under 0.2 of the last printed digit. It is therefore not counted.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the printed chi-square and correlation p values use a one-tailed test. The printed statements are upper bounds (p < 0.001, p < 0.05). One-tailed p values are half the two-sided values (derived), so they also satisfy the printed bounds and the decision does not change.

Alternative explanation 2: the scale means were computed from a different sample than the printed N of 162. The printed values cannot test this, because any two-decimal mean is feasible for n of 100 or more. The Study III sample description states n = 162.

Discrepancies seen but not counted, reported for the record:

- RMSEA. Printed 0.06 against a recomputed 0.0655 (derived). The difference from the rounding bound is 0.0005 and is below the counting threshold. Not counted.
- Percent of variance in Table 1. The printed eigenvalues 4.05 and 1.38 reproduce the printed percentages when divided by 9, the number of items shown in Table 1: 45.00 and 15.33 percent (derived), within the rounding of the eigenvalues (printed 44.99 and 15.34). The text states that exploratory factor analysis was run on 15 items. Divided by 15 the same eigenvalues would give 27.0 and 9.2 percent (derived). The printed percentages reproduce under the 9-item denominator, which is a plausible denominator because nine items were retained, so the mismatch disappears under that denominator. Not counted.
- Reliability values. The Instruments section gives Cronbach's alpha of 0.80 for the curiosity scale and 0.83 for the Short Muslim Practices and Beliefs scale, while Table 2 prints 0.87 and 0.86 for the N = 162 sample. The Instruments values are given in the descriptions of the published scales, alongside those scales' own model-fit indices, so they read as values from earlier validation samples rather than from this sample. The text does not state this explicitly. Not counted.
- Study II loadings. The text says loadings range from 0.63 to 0.81 and refers to Table 2, but Table 2 is the Study III descriptive table. The loadings appear only in Figure 1, which was not read. Not checked.
- Table 3 footnote. The footnote defines *** only, while a single asterisk appears in the table. Minor. Not counted.

## Limitations & Scope of Verdict

The verdict covers the printed test statistics, p-value statements, and the positive semidefiniteness of the Table 3 correlation matrix. It does not cover the scale means, which a GRIM test cannot assess at n = 162. It does not evaluate the factor structure. The exploratory factor analysis loadings in Table 1 cannot be recomputed because the 15-item correlation matrix is not printed. The CFA fit indices other than chi-square (CFI, GFI, and RMSEA) cannot be fully recomputed because the model and the baseline model are not printed; RMSEA was checked only as a discrepancy. The reliability coefficients cannot be recomputed without item-level data.

The sampling was convenience sampling in a single region of Pakistan. Those features bound the scope of any generalization, but they are not inputs to the checks. No supplement was present in the cached source, so no supplementary value was checked. Figure 1 values were not read from the image.
