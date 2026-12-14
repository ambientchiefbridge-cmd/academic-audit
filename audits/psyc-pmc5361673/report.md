# Audit Report: Epigenetic clock analysis of diet, exercise, education, and lifestyle factors

- Work ID: `psyc-pmc5361673`
- Track: `psych-behavior`
- DOI: `10.18632/aging.101168`
- PMCID: `PMC5361673`
- Journal: Aging (Albany NY), 2017

## Target Work & Canonical Source Anchors

The target is a 2017 research paper in Aging (Albany NY) that relates blood-based epigenetic age acceleration to diet, alcohol, smoking, education, physical activity and BMI. The primary sample is the Women's Health Initiative (WHI), split into two data sets, BA23 and AS315. A secondary sample from the InCHIANTI cohort is used for validation. The canonical source is the PMC JATS XML cached for this work, as recorded in the scaffold. Table 1 and the Methods and Results sections of that XML were read as data. The supplementary figures and the main-text figure images were not read as data.

Two measures of epigenetic age acceleration are analyzed: IEAA, derived from the Horvath clock with cell-count adjustment, and EEAA, derived from an enhanced Hannum measure. The paper reports Stouffer-combined meta-analytic t statistics and p-values across ethnic strata for the associations with fish, poultry, alcohol, education, BMI and physical activity. Those printed meta-analytic values are the inputs to the checks below.

## Audited Claims & Verbatim Quotes

Claim 1, the WHI sample partition. Table 1 reports the WHI data sets as BA23 with 2098 (47%) and AS315 with 2392 (53%). The same table reports the ethnic categories 56, 140, 1277, 784, 2196 and 37, which sum to the same total.

Quote, Table 1 dataset rows: "WHI data set BA23 2098 47% AS315 2392 53%".

Quote, Table 1 ethnic rows: "Black or African-American 1277 28% Hispanic/Latino 784 17% White (not of Hispanic origin) 2196 49%".

Claim 2, the Stouffer meta-analytic p-values in the Results. The Methods state that Stouffer's method was used: "we used Stouffer's method to meta-analyze multivariate linear models, stratified by racial/ethnic group". Four printed associations were tested:

- "lower EEAA is significantly associated with greater intake of fish (t meta =-2.92, p meta =0.003)".
- "current drinker status (t meta =-3.23, p meta =0.001)".
- "lower IEAA was significantly associated with poultry intake (t meta =-3.30, p meta =0.001)".
- "only a trend toward association with physical activity (t meta =-1.70, p meta =0.09)".

## Deterministic Forensic Verification

Six checks were run. All six returned REPRODUCED_CLEAN.

1. Denominator conservation, dataset split. The printed BA23 and AS315 counts sum to 4,490, which is the total implied by the printed percentages (2,098 is 46.7% and 2,392 is 53.3% of 4,490, printed as 47% and 53%). Discrepancy zero.
2. Denominator conservation, ethnic categories. The six printed ethnic counts sum to 4,490, matching check 1. The printed percentages reproduce at that total at their printed precision: for example 1,277 / 4,490 = 28.4%, printed 28%.
3. Two-sided normal test, fish. The printed statistic -2.92 gives a two-sided p of 0.00350, which rounds to the printed 0.003 at three decimals. Across the rounding range of the statistic (-2.915 to -2.925), the p-value runs from 0.00344 to 0.00356, which overlaps the printed 0.003 band. Reproduced.
4. Two-sided normal test, alcohol. The printed statistic -3.23 gives p = 0.00124, printed 0.001. Reproduced.
5. Two-sided normal test, poultry IEAA. The printed statistic -3.30 gives p = 0.00097, printed 0.001. Reproduced.
6. Two-sided normal test, physical activity. The printed statistic -1.70 gives p = 0.0891, printed 0.09 at two decimals. Reproduced.

The kernel treats the printed Stouffer statistic as a normal z value. The paper labels it t_meta but does not state a degrees-of-freedom value, and a Stouffer combination is a normal-deviate sum, so the normal approximation is the natural reading. A t-based reading with large degrees of freedom gives the same p-values at these precisions.

Printed values are the counts, percentages, meta-statistics and p-values. Derived values are the sums, the implied percentage shares, and the two-sided normal p-values. No figure was read as data.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the analysis chain for the four checked associations: WHI samples, ethnic-stratified linear models, and Stouffer combination. No counterfactual value was computed. No check returned a discrepancy, so no sensitivity threshold was derived.

For the two-sided normal checks, the printed statistic was widened by its rounding half-step (0.005 at two decimals) and the p-value interval was recomputed. In each case the widened interval overlapped the printed p-value band, so the printed values are consistent with the printed statistics at their stated precision.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked in Table 1. The WHI ethnic rows and the dataset rows carry distinct counts, and no row is copied from another, so no cloned-tuple check was run.

The four meta p-values reproduce with a normal approximation, which is the reading the Stouffer method implies. They do not establish that the underlying linear-model coefficients are correct, and the paper's own adjustment set is not re-estimated here.

Discrepancies seen and not counted:

- WHI total. The Results (Sample characteristics) state 4,173 postmenopausal women, with ethnic counts 2,045 White, 1,192 Black and 717 Hispanic. Table 1 gives a WHI total of 4,490, with ethnic counts 2,196, 1,277 and 784. The difference is 317 (4,490 minus 4,173). The text does not describe an exclusion that would account for it, but a plausible undisclosed analytic subset would. It is not counted as a finding.
- Conclusion sample size. The Conclusions say "n>4500" for the WHI sample. Table 1 totals 4,490.
- InCHIANTI total. The Abstract and Results state 402 participants, with 178 men (44%) and 229 women (56%). The Table 1 counts sum to 407 (178 plus 229), and the InCHIANTI smoking, education and activity rows also sum to 407. The printed percentages reproduce at 407 (178/407 = 43.7%, 229/407 = 56.3%) but not at 402 (229/402 = 57.0%, printed 56%). This single-value mismatch looks like a typo or a count from another stage, and it is recorded but not counted.
- Table 1 WHI missingness. The smoking rows sum to 4,466, the education rows to 4,471, and the physical-activity rows to 4,466, while the ethnic and dataset rows sum to 4,490. The paper gives no missing-data row for these variables. Not counted.
- Abstract p-values. The Abstract gives p = 0.02 for fish, 0.01 for alcohol, 0.03 for poultry (IEAA), 0.01 for BMI (EEAA) and 0.05 for BMI (IEAA). The body reports 0.003, 0.001, 0.001, 1x10^-6 and 4x10^-5 for the corresponding meta-analytic associations. Each pair leads to the same significance decision, so these are not counted.
- Typo-like correlation values. The EEAA correlation list gives lutein plus zeaxanthin as r = -0.9 with p = 1x10^-5, and triglyceride as r = 0.7 with p = 6x10^-6. Both look like decimal-place slips, since the stated p-values imply smaller correlations at the stated sample sizes. Not counted.

## Limitations & Scope of Verdict

The verdict covers six deterministic checks on the Table 1 partitions and four printed meta-analytic p-values. It does not re-estimate any regression, meta-analysis, correlation test or the bicor correlations in Figure 1. The power calculation in the Discussion (n = 1820 for r = 0.08 and n = 1163 for r = 0.10 at two-sided alpha 0.01 and 80% power) reproduces with the Fisher-z approximation, but it is not counted as a check here. The supplementary material (Supplementary Figures 1 to 9 and the metformin tables) and the figure images were not used as data, so the metformin, InCHIANTI and figure-level claims were not tested. The REPRODUCED_CLEAN verdict says only that the printed values audited here are internally consistent at their printed precision. It says nothing about the biological interpretation or the causal language used in the Discussion.
