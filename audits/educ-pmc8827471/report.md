# Audit Report: Relationship Between Emotional Labor and Mental Health in Preschool Teachers: Mediation of Psychological Capital

- Work ID: `educ-pmc8827471`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2022.707961`
- PMCID: `PMC8827471`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC8827471 (SHA-256 recorded in the source snapshot). The study is a questionnaire survey of 411 preschool teachers in China. It reports five variables: surface acting (EL1), expression of naturally felt emotions (EL2), deep acting (EL3), psychological capital (PC) and mental health (MH). The paper contains two printed tables. Table 1 gives means, standard deviations and a Pearson correlation matrix with n = 411. Table 2 gives standardized direct and indirect effects with bootstrap 95% confidence intervals, from 2,000 bootstrap samples in AMOS. Precheck found no supplements and no retraction notices.

## Audited Claims & Verbatim Quotes

The audited claims are the significance marks on the Table 1 correlations, the text statement that the surface-acting correlation with psychological capital is non-significant (r = 0.052, p > 0.05), and the claim that psychological capital completely mediates the expression and deep-acting paths to mental health. The Table 1 matrix was quoted in full through `desk.py quote`, along with its footnote, which defines the thresholds *p < 0.05, **p < 0.01 and ***p < 0.001. The methods sentence used as the falsification quote reads that Pearson correlation was performed in SPSS.

## Deterministic Forensic Verification

Rows run: ten. Nine are r-test significance comparisons (eight starred Table 1 correlations and one non-starred correlation quoted in the text, r = 0.052). The tenth is a positive-semi-definite feasibility test of the full five-by-five Table 1 matrix. All ten were sealed. Each r-test used two-tailed p with df = n - 2 = 409, with n = 411 printed. The printed values are the correlations and the sample size. The t statistics and p-values are derived. The starred correlations were: MH with EL1 at -0.123 (t = -2.507, p = 0.0126, starred at p < 0.05); MH with EL2 at 0.225 (p = 4.1e-6); MH with EL3 at 0.186 (p = 0.00015); MH with PC at 0.431 (p = 5.1e-20); EL3 with EL1 at 0.348 (p = 3.8e-13); EL3 with EL2 at 0.414 (p = 1.9e-18); PC with EL2 at 0.545 (p = 3.6e-33); PC with EL3 at 0.497 (p = 5.0e-27). Each starred value is significant at its printed level and each unstarred value is not. The text correlation r = 0.052 gives t = 1.053 and p = 0.293, matching the printed non-significance.

The correlation matrix's eigenvalues, computed from the printed three-decimal entries, are 0.378, 0.456, 0.738, 1.225 and 2.204. All are positive, so the printed matrix is positive semi-definite.

Table 2 indirect effects were checked by hand against the products of the printed standardized paths. EL1 to PC to MH: -0.065 times 0.535 gives -0.0348, with bounds of -0.0351 to -0.0345 from half-unit rounding of each input, which agree with the printed -0.035. EL2 to PC to MH: 0.297 times 0.535 gives 0.1589, bounds 0.1585 to 0.1593, agreeing with the printed 0.159. EL3 to PC to MH: 0.525 times 0.535 gives 0.2809, bounds 0.2803 to 0.2814, agreeing with the printed 0.281. These products are not sealed as checks, because no kernel mode tests a mediation product.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the same in each r-test. The printed r and n determine a t statistic, and the printed significance marker is compared with the resulting two-tailed p. No printed p-value appears in Table 1, so the footnote thresholds serve as the reported bounds, and each comparison checks that the recomputed p falls on the side of the threshold that the star claims. For the starred values, the recomputed p lies well inside the printed threshold, with the closest case being r = -0.123 at p = 0.0126 against p < 0.05. At df = 409 the two-tailed critical |r| is 0.0967 for p < 0.05 and 0.1269 for p < 0.01. The starred r = -0.123 exceeds the first and not the second, which matches its single star. All seven double-starred values exceed 0.1269, and the unstarred r = 0.052 lies below 0.0967.

Table 2 confidence intervals were not recomputed. Bootstrap intervals depend on resampling that cannot be reproduced without the raw data, so containment of zero was read only as printed. The text's claims of complete mediation for EL2 and EL3 are consistent with the printed intervals: the direct effect of EL2 on MH is 0.026 with interval -0.142 to 0.189, and the direct effect of EL3 on MH is -0.070 with interval -0.270 to 0.128, both including zero. The indirect effect of EL1 on MH, -0.035 with interval -0.111 to 0.024, includes zero, as the text states.

## Falsification Checks & Alternative Explanations

Three alternatives were considered. First, the r-test could use a different degrees-of-freedom convention. Recomputing the nearest case, r = -0.123, at df = 407 through 411 gives p between 0.0124 and 0.0128, so the choice of df cannot move it across 0.05. Second, the printed stars might refer to one-tailed tests. The paper does not state the tailedness; two-tailed was used because it is the conventional default for correlations, and the one-tailed p-values would be smaller, so the starred decisions would remain significant. Third, the matrix could be inconsistent because of rounding. The smallest eigenvalue is 0.378. Half-unit rounding of each off-diagonal entry perturbs the matrix by a spectral norm of at most 0.002, so rounding cannot move the smallest eigenvalue below 0.376.

Rows that were not sealed: Table 1 r = 0.014 between EL2 and EL1 is unstarred and not discussed in the text, so the paper supplies no printed p operator to bind, and it is listed as untested. Table 2 bootstrap intervals are untested because the raw data are unavailable. The three mediation products are recomputed by hand above and agree at printed precision, but they are not sealed as checks.

No row was near a threshold in a way that would change a decision. The closest starred row is r = -0.123, with p = 0.0126, about 0.037 below the 0.05 threshold. Its r exceeds the critical value of 0.0967 by 0.026.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the two results that could be tested deterministically: the significance markers and the matrix feasibility. It does not assess the measurement model, the confirmatory factor analysis fit statistics, the scale reliabilities, or the causal interpretation of the mediation model, none of which can be recomputed from the printed values. The raw survey data are not available, so no bootstrap or regression output was reproduced. The verdict covers only what is printed in the PMC full text and tables, and it makes no claim about the underlying data collection.
