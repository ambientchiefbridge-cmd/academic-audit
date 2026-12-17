# Intelligence in Context: A Context-specific Mindset Measure Better Predicts Outcomes for Science and Math Undergraduates

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11974520/) in CBE life sciences education (2025, [DOI 10.1187/cbe.24-09-0229](https://doi.org/10.1187/cbe.24-09-0229)) with the authors’ [public deposit](https://osf.io/8frtj/). The files used here are `Data_IntelligenceInContext.csv`, `Analyses_IntelligenceinContext_revised.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

The study compares a context-specific survey of ability beliefs with an earlier measure. Each outcome has two correlations with those surveys. The key question is whether those two correlations differ. Separately, the paper fits models for grades and plans to continue in science. A difference between correlations, an association in a separate model and a coefficient conditional on the other measure answer distinct questions.

## Audited Claims & Verbatim Quotes

The selected passages include “t = -10.7, p < 0.001).” and “t = 24.4, p < 0.001).”. The methods anchor reads “I compared the strength of correlations using the Williams's test.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Williams t, Performance avoidance. The paper gives -10.7. The intended comparison gives 1.167121 with two-sided p = 0.2433431. The deposited call gives -10.65145 before display rounding.
- Williams t, Belonging, magnitude. The paper gives 24.4. The intended comparison gives 6.078619 with two-sided p = 1.527538e-09. The deposited call gives -24.43201 before display rounding.
- Williams t, Mastery approach. The paper gives -23.2. The intended comparison gives -5.200327 with two-sided p = 2.258022e-07. The deposited call gives -23.14846 before display rounding.
- Williams t, Self-handicapping. The paper gives -6.2. The intended comparison gives 6.018015 with two-sided p = 2.205507e-09. The deposited call gives -6.179456 before display rounding.
- Williams t, Evaluative concern. The paper gives -7.5. The intended comparison gives 3.968336 with two-sided p = 7.572479e-05. The deposited call gives -7.535608 before display rounding.
- Williams t, Persistence. The paper gives -19.7. The intended comparison gives -5.052321 with two-sided p = 4.888724e-07. The deposited call gives -19.74138 before display rounding.
- Williams t, Course grade. The paper gives -18.7. The intended comparison gives -5.426022 with two-sided p = 6.689255e-08. The deposited call gives -18.64839 before display rounding.
- Participants. The paper gives 1537. The calculation gives 1537.
- Women. The paper gives 955. The calculation gives 955.
- Women, percent. The paper gives 62.1. The calculation gives 62.13403.
- Men. The paper gives 545. The calculation gives 545.
- Men, percent. The paper gives 35.5. The calculation gives 35.45869.
- ULTrA factor model, SRMR. The paper gives 0.048. The calculation gives 0.04771119.
- ULTrA model, degrees of freedom. The paper gives 34. The calculation gives 34.

## Deterministic Forensic Verification

I reran all seven calls in R using psych 2.6.9. In [r.test](https://raw.githubusercontent.com/cran/psych/master/R/r.test.R) the overlapping-correlation statistic subtracts r13 from r12. The code puts the correlation between the two surveys, 0.48, in r13 and the original survey’s association with the outcome in r23. I swapped r13 and r23 to put the two outcome correlations in the subtraction. The Python replay extracts the arguments from the archived R Markdown and independently calculates the same tests. For performance avoidance, the published call tests 0.16 against 0.48. Comparing 0.16 with 0.13 gives t = 1.167 and p = 0.24334. Each correlation can differ from zero without a clear difference between them.

The two-factor measurement model uses 1,498 complete ten-item responses. Both R and Python give the unscaled chi-square of 362.863 and the published residual fit index. In lavaan the scaled chi-square is 280.52 beside the table’s whole-number 280. R gives robust comparative fit indices of 0.949 and 0.933 and scaled RMSEA of 0.070.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

I separately refitted the original-only, ULTrA-only and combined models in lavaan, using the posted MLR and full-information settings. There are 1,500 records after dropping 37 with missing gender, a fixed predictor. In separate models the original measure has standardized paths of −0.0153 and 0.0453 to persistence and grades (p = 0.618 and 0.123). ULTrA has paths of −0.2024 and −0.1224 (p below 0.00001 and p = 0.00119). Thus the separate-model academic result survives. Both measures separately predict performance avoidance. In the combined model the original measure has positive conditional paths to persistence and grades (standardized 0.115 and 0.138, p = 0.00469 and 0.000166). These associations depend on the conditioning set. The combined fit gives robust CFI 0.941 and TLI 0.935 with scaled RMSEA 0.035. Scaled chi-square is 3408.98 beside the printed 3408. The whole-number fit statistics appear truncated in some rows.

I also repeated the unadjusted variance-change calculation in the R file with the same full-information likelihood and standard error computation disabled. All seven increments in Table 5 reproduce to two places. The persistence and grade increases are 0.05182 and 0.02713. The included-model column is consistent with adding the two displayed rounded components, which can differ from rounding the full result directly. For example, 0.02488 plus 0.05182 gives 0.07670, whereas 0.02 plus 0.05 gives the printed 0.07.

## Falsification Checks & Alternative Explanations

I retained the script’s sample size of 1,534 in both calls. For performance avoidance, varying the three correlations over the corners of their two-decimal rounding intervals with either 1,534 or 1,537 observations gives p between 0.117 and 0.440. The other six comparisons stay below 0.001 at those corners. The counterfactual restores the exact argument selection in the code. For display it uses two-place output rounded again to one place. This accounts for the last digit of the mastery and grade statistics. For belonging I compare magnitudes because the code gives a negative sign and the article prints a positive one. Changing signs alone cannot explain the performance avoidance result. No search over participant subsets was used.

## Limitations & Scope of Verdict

The Williams comparisons use the published latent correlations, as in the deposited script. They do not propagate full measurement-model uncertainty. A joint test using the fitted covariance of the estimated correlations could differ. The archived White indicator has 1,010 true entries, while Table 1 lists 1,131 selecting White. The multiple-response demographic table does not identify the binary coding rule. I used the supplied indicator and did not infer missing identities. The automated replay covers the seven comparisons, participant counts, percentages and the measurement model checks. The structural fits are separate R sensitivity analyses.

The claim of a stronger correlation for every outcome fails for performance avoidance. Six other comparisons still support a difference. The evidence for a general advantage weakens.
