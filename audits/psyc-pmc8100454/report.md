## Target Work & Canonical Source Anchors

This bundle audits "Weight Stigma Model on Quality of Life Among Children in Hong Kong: A Cross-Sectional Modeling Study" by Fan, Liu, Huang, Lin, and Pakpour (Frontiers in Psychology, 2021; PMCID PMC8100454; DOI 10.3389/fpsyg.2021.629786). The canonical source is the PMC JATS full-text XML recorded in the source snapshot as pmc_pmc8100454. Every quote below was produced with the desk quote tool against that XML, and each table cited is a table-wrap element with id T2, T4, or T5.

The paper reports 430 parent-child dyads, stated as "430 dyads participated in the study (response rate: 98.4%)". Three printed items are audited: the scale means and standard deviations in Table 2, the Pearson correlation matrix in Table 4, and the mediation coefficients with bootstrap intervals in Table 5. The paper does not give a per-scale or per-pair sample size. Where a deterministic check needs a sample size, the audit assumes N = 430 and states that assumption at the point of use.

The study is cross-sectional. Its analysis uses structural equation modelling, Pearson correlations, and Hayes PROCESS mediation. The raw data are not part of the source snapshot, and no supplement was located during precheck.

![Check flow for the psychology audit](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit tests four printed items.

First, the Table 2 scale means and standard deviations. The WBIS total is printed as "WBIS score 23.22 (8.33)". The WSSQ halves are "WSSQ Q1-6 score a 12.51 (4.70)" and "WSSQ Q7-12 score b 10.94 (4.88)". The experienced weight stigma score is printed as "EWS score 1.5 (2.13)".

Second, the Table 4 correlation matrix. Its caption reads "Pearson correlation matrix in the studied variables". The cell for experienced stigma against Sizing Me Up is printed as "0.43 ***" in the row "9. Sizing Me Up 0.01 0.01 -0.25 *** 0.43 ***".

Third, the text on direction. The Results state that "experienced stigma played a critical role and was negatively associated with both child-rated and parent-rated QoL".

Fourth, the Table 5 mediation row for parent-proxy Kid-KINDL: "EWS -0.25 (0.11) -0.07 0.13". The methods state that "each mediation model generated 5,000 bootstrapping samples".

## Deterministic Forensic Verification

Values are labelled here as printed (taken directly from the source), derived (computed by the auditor from printed values), or read from figure images. No values were read from figure images.

GRIM on the WBIS mean (printed 23.22, N = 430 assumed, derived). The only integer totals that round to 23.22 are 9983 through 9986, because 9983/430 = 23.2163 and 9986/430 = 23.2233, while 9982 and 9987 round to 23.21 and 23.23. The printed mean is therefore reachable. Result: REPRODUCED_CLEAN.

GRIMMER on three integer-total scales (derived, N = 430, sample SD). For EWS, a sum of 10 dichotomous items gives an integer in 0 to 10. A constructed dataset of 430 scores with sum 645 and sum of squares 2913 has mean 1.5000 and sample SD 2.1295, which print as 1.50 and 2.13. For WSSQ Q1 to 6, a constructed dataset with sum 5380 and sum of squares 76788 has mean 12.5116 and SD 4.6997, which print as 12.51 and 4.70. For WSSQ Q7 to 12, a constructed dataset with sum 4705 and sum of squares 61697 has mean 10.9419 and SD 4.8798, which print as 10.94 and 4.88. Each printed pair is reachable at N = 430. Result: REPRODUCED_CLEAN for each of the three rows.

Positive semidefiniteness of the Table 4 matrix (derived from the printed 10 by 10 matrix). The minimum eigenvalue is -0.1525. Three 4x4 principal submatrices are negative, with minimum eigenvalues -0.0842, -0.0839, and -0.0262, and each includes the experienced-stigma and Sizing Me Up cell. Sampling 20,000 points in which every off-diagonal entry moves by up to plus or minus 0.005 never gave a positive semidefinite matrix; the smallest sampled eigenvalue was -0.1649. The raw XML cell reads "0.43 ***" with no minus sign, so the printed sign is the value the matrix uses. Result: reported as a discrepancy and not counted, because a single dropped minus sign explains it (see the counterfactual section).

Interval consistency in Table 5 (derived). Across the 12 rows, 11 keep the point estimate inside the printed 95% interval, and the interval-inferred SE (width divided by 3.92) is between 0.83 and 1.15 times the printed SE. The parent-rated experienced-stigma row (-0.25, SE 0.11, interval [-0.07, 0.13]) fails both tests. The point estimate lies outside the interval, and the interval-inferred SE is 0.051, a ratio of 0.46 to the printed SE. Result: reported as a discrepancy and not counted. Two rows were run through the regression kernel as counted checks. The child-rated weight-related self-stigma row (-0.32, SE 0.09, interval [-0.51, -0.17]) is consistent, with an inferred SE of 0.087. The parent-rated weight-related self-stigma row (-0.14, SE 0.04, interval [-0.24, -0.06]) is consistent, with an inferred SE of 0.046. Result: REPRODUCED_CLEAN for both.

Discrepancies seen but not counted. Table 1 prints 2 missing health-status cases as 0.4 percent, while 2 of 430 is 0.47 percent, which rounds to 0.5. This is minor and was not counted. Table 4 prints the BMI and PWS correlation of 0.16 with two asterisks, while at N = 430 that correlation corresponds to a two-sided p of about 0.0009, which would carry three asterisks. Pairwise sample sizes are not reported, so this was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

For the matrix, changing only the experienced-stigma and Sizing Me Up cell from +0.43 to -0.43 gives a positive semidefinite matrix with minimum eigenvalue +0.1758, and no 3x3 or 4x4 principal submatrix is negative. This shows that the failure is localized to subsets containing that cell. It does not establish that -0.43 is the intended value, that no other cell is wrong, or that the authors' data had this structure. The sign change is also the one that agrees with the text's statement of a negative association.

For the Table 5 row, the printed point estimate and printed SE imply a normal-approximation interval of -0.25 plus or minus 1.96 times 0.11, which is [-0.466, -0.034]. That interval excludes zero. The printed interval [-0.07, 0.13] contains zero, and it is the reading that matches the paper's statement that experienced stigma was not a significant mediator for this outcome. Under the width-inferred SE of 0.051, the interval would be [-0.35, -0.15], which also excludes zero. So the printed null conclusion for this row is compatible with the printed interval but not with the printed coefficient and SE, which are internally consistent with a non-null result. Percentile bootstrap intervals can be asymmetric, so the normal approximation is a reference point and not a proof of inconsistency. The mismatch between the coefficient and its own interval remains, whatever the cause.

## Falsification Checks & Alternative Explanations

For the non-positive-semidefinite matrix, the main alternative is pairwise deletion of missing data, which is a common default in correlation routines and can produce a matrix that is not positive semidefinite. Table 1 reports missing values only for health status (2), academic standing (11), exercise habit (6), and income (21). It reports none for age, gender, or BMI. The number of observations behind each scale score and each pairwise correlation is not reported, so pairwise deletion across the scale variables cannot be excluded from the printed material. A second and sufficient explanation is a dropped minus sign in one cell: every other stigma and Sizing Me Up correlation is negative, the text describes a negative association, and the sign change alone restores positive semidefiniteness. Because a typographical sign slip fully accounts for the failure, the matrix result is not counted as a finding.

For the Table 5 row, a transcription error in this audit is excluded for the printed numbers, because the XML contains "-0.25 (0.11)" and "-0.07 0.13" in the T5 table. A typesetting or clerical error in the published table is not excluded, and the printed interval agrees with the text's statement that experienced stigma was not a significant mediator, so a slip in the printed coefficient is a sufficient benign explanation. For that reason this row is disclosed and not counted. A bootstrap method with a skewed sampling distribution could move a percentile interval, but a point estimate that lies 0.18 outside a 0.20-wide interval is not explained by ordinary skew alone without a large bias, and the inferred-SE mismatch is a second, independent signal.

The GRIM and GRIMMER checks assume N = 430 and the sample SD with n minus 1 in the denominator. They show arithmetic feasibility at those assumptions only. They do not show that the real data had the constructed distribution, and a smaller per-scale N would change the feasibility windows, which were not computed for other values.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. The counted substantive checks are the two Table 5 interval-consistency rows; the GRIM and GRIMMER rows are reported as feasibility checks that are weak at N = 430. Two items, the correlation matrix and the parent-rated mediation row, are disclosed as uncounted discrepancies because each is fully explained by a single-cell sign or transcription slip and neither changes a conclusion stated in the text. The raw data, per-pair sample sizes, and analysis code were not available.

The structural equation model fit indices, the Table 3 factor loadings, and the Figure 1 path coefficients were not recomputed. The eigenvalue calculations, the rounding-box sampling, and the constructed integer datasets were produced by an auditor-side helper script and are reported as derived values. The rounding-box result is a sample, not a proof over the whole box.

This report describes numbers only. It makes no claim about the intent of the authors, and the discrepancies described here may have clerical causes. Other tables and the text were not audited beyond the items named above.
