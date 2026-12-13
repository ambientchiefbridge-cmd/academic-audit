# Audit Report: Economic opportunity, health behaviours, and health outcomes in the USA: a population-based cross-sectional study.

- Work ID: `appl-pmc5947845`
- Track: `applied-econ`
- DOI: see the work metadata in `proof.json`
- PMCID: `PMC5947845`
- Journal: The Lancet Public Health (2016)

## Target Work & Canonical Source Anchors

The target is a 2016 cross-sectional study that relates county-level absolute upward mobility to individual self-reported health, health behaviours, and risk factors in the United States. The regression results are in Table 2, which covers self-reported health, physical health days, and mental health days, and in Table 3, which covers ever smoking, body-mass index, and HIV risk behaviours. Table 1 reports descriptive means for the same outcomes.

The canonical source is the PMC JATS full-text XML, listed in the anchor block of the proof bundle with its SHA-256 digest. The full text also contains one figure, which was not read as data in this audit. The supplement that the precheck located was not retrieved, so no value from the appendix is used.

All sample sizes and coefficients used below are printed values. Derived values are labelled as derived. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

Table 2 reports, for each outcome and model, a coefficient, a 95% confidence interval written as a parenthesised pair, and a p value. The table footnote states that data are n (95% CI) unless otherwise specified. The methods sentence states that all models were estimated using ordinary least squares. The three rows selected for recomputation are the demographic-adjusted self-reported health estimate, and the demographic-adjusted and socioeconomic-status-adjusted mental health days estimates.

The printed cells are as follows. Self-reported overall health, demographic-adjusted: 0.0085 with interval 0.003 to 0.014 and p = 0.002. Mental health days, demographic-adjusted: -0.053 with interval -0.088 to -0.018 and p = 0.0033. Mental health days, socioeconomic-status-adjusted: -0.034 with interval -0.068 to -0.001 and p = 0.045.

The quote tool located each cell in the JATS table, and the verbatim source locators are recorded in the proof bundle.

## Deterministic Forensic Verification

Three p-value checks were run. For each, the audit derived a z statistic from the printed coefficient and the printed interval, using the normal approximation z = coefficient / SE with SE = (upper minus lower) / (2 x 1.96). The derived two-sided p value was then compared with the printed p value using the nhst verifier.

For the demographic-adjusted self-reported health estimate, the derived z is 3.0290 and the derived p is 0.00245. The printed p is 0.002. Over the rounding bounds of the coefficient and interval endpoints, the derived p lies between 0.0008 and 0.0058, which contains the printed value.

For the demographic-adjusted mental health days estimate, the derived z is 2.9679 and the derived p is 0.00300. The printed p is 0.0033. Over the rounding bounds the derived p lies between 0.0024 and 0.0037, which contains the printed value.

For the socioeconomic-status-adjusted mental health days estimate, the derived z is 1.9892 and the derived p is 0.04668. The printed p is 0.045. Over the rounding bounds the derived p lies between 0.0405 and 0.0535, which contains the printed value. The derived p and the printed p are both below 0.05, so the significance decision is the same.

The check results are recorded as reproduced within rounding. The verdict rests on three substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram is a schematic of the audit procedure. It contains no data.

For each counted check, the counterfactual is the printed p value that the derived interval would have produced. For the demographic-adjusted self-reported health estimate the derived p is 0.00245, so a printed value of 0.002 is the rounded value of that derived p and the same decision holds. For the mental health days estimates the derived p values are 0.00300 and 0.04668. The printed 0.045 for the socioeconomic-status-adjusted estimate lies inside the rounding bounds given above. The significance decision does not change across the rounding bounds in any of the three rows.

Several printed cells in Tables 2 and 3 were compared against the coefficients using the scale factor printed in the Table 2 footnote, a change of 14.5 across the 10th to 90th percentile range. For most rows the printed change cells equal 14.5 times the printed coefficient within rounding. The exception is the demographic-adjusted ever-smoking row, discussed below.

## Falsification Checks & Alternative Explanations

Each check carries the methods sentence that defines the estimation method, which is the statement that all models were estimated using ordinary least squares. The checks use the normal approximation, which assumes the printed interval is a symmetric 95% interval around the printed coefficient. That assumption holds for each of the three counted rows, because each printed coefficient lies at the midpoint of its interval within rounding.

Several discrepancies were observed and are recorded without being counted as findings.

First, the unadjusted self-reported health estimate is printed as 0.0070 with interval -0.011 to 0.003 and p < 0.001. The printed coefficient lies outside its own printed interval, and the interval implies a derived p of 0.050, with rounding bounds from 0.0335 to 0.0693, which does not match the printed p below 0.001. The printed change cell (0.10) and percentage cell (3.7 percent) both agree with the positive coefficient. If the interval were printed as 0.003 to 0.011, its midpoint would be 0.0070 and the derived p would be 0.0006, which matches the printed p. The discrepancy is therefore consistent with a single-cell typo in the interval, and it is not counted.

Second, the socioeconomic-status-adjusted self-reported health estimate is printed as 0.0042 with interval -0.009 to 0.0003. The interval midpoint is -0.00435, which has the opposite sign from the printed coefficient. The printed change cell (0.06) and percentage cell (2.25 percent) agree with the positive coefficient. The printed p of 0.070 is consistent with the interval, with derived bounds from 0.0569 to 0.0986. The sign discrepancy is recorded and not counted.

Third, the demographic-adjusted ever-smoking row in Table 3 has coefficient -0.0044 with interval -0.0067 to -0.0020. Multiplying the coefficient by 14.5 and expressing it in percentage points gives -6.38 points, with rounding bounds from -6.45 to -6.31. The printed change cell is -5.7 points, and the printed percentage of mean is -13.9 percent, which is close to -5.7 divided by 41.3, or -13.8 percent. The unadjusted (-2.8 points) and socioeconomic-status-adjusted (-3.8 points) ever-smoking rows reproduce the same scale factor within rounding. No kernel check in the verifier set covers change or percentage-of-mean cells, so this row is recorded as an unresolved discrepancy rather than a counted check. The paper states that these models use a probit link with a marginal effect, and it does not state how the change cell is computed for those models. A nonlinear computation would be a plausible alternative, but it is not printed and was not reconstructed.

Fourth, several percentage-of-mean cells do not match the Table 1 means. For the demographic-adjusted physical health days estimate, the printed change of -0.53 days is -0.5365 on the unrounded scale, which is -21.1 percent of the Table 1 mean of 2.54. The printed value is -19.6 percent, which would correspond to a denominator near 2.74. For the HIV risk behaviour rows, the Table 1 mean is 5.7 percent. The unadjusted row implies -43.2 percent against a printed -41 percent, and the socioeconomic-status-adjusted row implies -35.6 percent against a printed -33 percent. The implied denominators differ between these rows, so no single alternative denominator reproduces them. The regression-sample means are not printed, so these discrepancies are recorded and not counted.

## Limitations & Scope of Verdict

The verdict covers three printed p values in Table 2 and the arithmetic that links them to their printed intervals. It does not evaluate the model specification, the choice of covariates, the survey weighting, or the causal interpretation of the estimates.

The p values were recomputed with a normal approximation, because the test statistics and degrees of freedom are not printed. For large samples the approximation is close, but it is an assumption of this audit and not a value stated by the paper. The probit rows of Table 3 were not used as counted checks, because the printed estimates there are marginal effects and the test statistic was not printed.

The unadjusted health estimate, the socioeconomic-status-adjusted health estimate, the demographic-adjusted ever-smoking change row, and the percentage-of-mean cells were not counted. Each is listed above with the reason. The appendix with the full socioeconomic-status-adjusted estimates was not retrieved. The figure was not read as data.

The verdict is limited to the three counted checks. It states no conclusion about the study's findings, about the adequacy of its adjustment, or about the individual-level survey data.
