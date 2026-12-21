# Audit Report: Socioeconomic status, BMI, and brain development in children

- Work ID: `appl-pmc8786961`
- Track: `applied-econ`
- DOI: `10.1038/s41398-022-01779-3`
- PMCID: `PMC8786961`
- Journal: Translational Psychiatry (2022)

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc8786961` (`jats_xml`), retrieved from the NCBI efetch endpoint, with SHA-256 `7e1f97cb94adefdc8e19e01afc5b0f7f0b0708e757ae7eefeef5ede3fd42e48c`. The article analyses data from the Adolescent Brain Cognitive Development (ABCD) study with multiple linear regression models and mediation analyses. The stated analytic sample is 7607 participants, one per family. Table 1 (participant characteristics) is the only table in the cached record. The regression coefficients, their interval estimates and the full model summaries are described as being in a Supplement, which is not part of the cached source.

Publication timeline from the record: received 2021-05-29, accepted 2021-12-23, published 2022-01-24.

## Audited Claims & Verbatim Quotes

The sample and Table 1 are quoted from the JATS table: "Table 1 Participant characteristics. Demographic No. of participants a (%) ( N = 7607) Sex Male 4023 (52.9) Female 3584 (47.1)". The sample sentence is "The current study used a sample of 7607 subjects". The category blocks used for counting are sex, ethnicity ("Non-Hispanic 6053 (79.6) Hispanic 1554 (20.4)"), highest parental education ("Less than High School 411 (5.40)" through "Postgraduate Degree 2745 (36.1)") and BMI weight status ("Underweight (<5%) 301 (3.96)" through "Obese (≥95%) 1133 (14.9)").

The neurocognitive model results are quoted from the Results text: "all three models significantly fit the data (Flanker: F 8,7598 = 27.49, P < 0.001; List Sort: F 8,7598 = 84.02, P < 0.001; Card Sort:: F 8,7598 = 41.27, P < 0.001)". The regression model specification is quoted as "multiple linear regression models using the lm function".

The audited claims are therefore: (a) the Table 1 category blocks sum to N = 7607 and their printed percentages reproduce; (b) three overall F statistics with 8 and 7598 degrees of freedom have P below 0.001; and (c) the comparisons of correlations across subtests reported as t = 3.94, 3.41 and 0.66, which were checked for recomputability and not sealed.

## Deterministic Forensic Verification

Rows run: 12. Six Table 1 category blocks were run through the contingency kernel (count sums against N = 7607 and printed percentages): sex, race, ethnicity, income, highest parental education and BMI weight status. Three F statistics were run through the nhst kernel. Three subtest correlation comparisons were recomputed by hand from the printed correlations.

Rows sealed: 7. Sealed as counted checks: sex (chk-1), ethnicity (chk-2), parental education (chk-3), BMI weight status (chk-4), and the three F statistics (chk-5 Flanker, chk-6 List Sort, chk-7 Card Sort). Each of the four Table 1 blocks reproduces: the counts sum to 7607 and every printed percentage matches the exact percentage at the printed precision. Each F statistic recomputes to a P far below 0.001 at 8 and 7598 degrees of freedom. Those F rows confirm the printed significance statements; they do not test the regression coefficients.

Sibling check on Table 1. Every category block in the table was run before any block was counted. The race block does not pass: the counts 5285, 1408, 478 and 436 sum to 7607, but 436 / 7607 is 5.73 percent (exact 5.7316), not the printed 5.72. The miss is 0.0116 percentage points. The race block is therefore not sealed. The income block was run and its counts and percentages reproduce, but its printed label "≤100 K" conflicts with the text, which says the top income band is "greater than 100 K". Because the labels do not establish a partition, the income block is not sealed either. Neither block is counted in the verdict.

Rows not sealed. (1) The BMI mean 18.6 (SD 3.85) at N = 7607 was not run, because a one-decimal mean at this sample size is not a substantive check. (2) The three subtest comparisons (t = 3.94, 3.41, 0.66) were recomputed by hand with the independent-samples Fisher formula from the printed rho values, which gives z = 3.46 (List Sort against Flanker), 2.96 (List Sort against Card Sort) and -0.50 (Flanker against Card Sort). These do not match the printed values. The article says it used a dependent-correlation method, which needs the inter-subtest correlations; those are not printed, so the comparison cannot be settled from the printed numbers and no check was sealed. (3) The age SD is printed as 0.613 in the Results text and as 0.621 in the Table 1 footnote, so the two printed values contradict each other; this was not sealed.

Near-threshold rows: the race percentage for "Other" (5.72 printed, 5.7316 exact) is the only percentage that misses its rounding bound. The exact values for the four counted blocks, derived from the printed counts over N = 7607, are: sex 52.8855 and 47.1145; ethnicity 79.5714 and 20.4286; parental education 5.4029, 7.7034, 12.0678, 38.7406 and 36.0852; BMI weight status 3.9569, 66.3073, 14.8416 and 14.8942. Each of these rounds to its printed value at the printed precision. The income labels are a separate issue, described above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path. For the Table 1 blocks, each printed count is divided by N = 7607 and rounded to the printed precision. For the F statistics, the printed F with 8 and 7598 degrees of freedom gives an upper-tail P, which is compared with the printed bound.

Sensitivity of the race block. A printed value of 5.73 for "Other" would make the race block reproduce exactly. The other three race percentages reproduce at N = 7607, so only the 'Other' row differs.

Sensitivity of the F statistics. The three P statements are robust: a P below 0.001 holds for any F in this range with 8 and 7598 degrees of freedom. Changing the denominator degrees of freedom by one to 7597 (the value implied if the model had nine parameters plus intercept) would not change any decision.

Sensitivity of the subtest comparisons. The printed t values change with the assumed inter-subtest correlation. The inter-subtest correlations that the dependent-correlation method needs are not printed, so the comparisons were left unsealed.

## Falsification Checks & Alternative Explanations

Benign alternative for the Table 1 blocks: a different denominator (for example, the number of participants with complete data) was not tested, because every block already sums exactly to the printed N, so no denominator change is needed for the four counted blocks.

Benign alternative for the race block: the four printed race percentages sum to exactly 100.00 (69.5 + 18.5 + 6.28 + 5.72), while the four exact values (69.4755, 18.5093, 6.2837 and 5.7316) round to 69.5, 18.5, 6.28 and 5.73, which sum to 100.01. A printed 5.72 is therefore what results if the last row is set to 100 minus the other three rows, a common way of forcing a column to total 100. The source does not state how the percentages were rounded, so this explanation is consistent with the printed values but not confirmed. No integer count over N = 7607 gives 5.72 while keeping the block sum at 7607 (435 gives 5.72 but the block would then sum to 7606). The miss is 0.0116 percentage points, below the 0.2-point threshold the audit uses for counted findings, so it is set out here and is not sealed.

Benign alternative for the income labels: "≤100 K" may be a typographical error for "> 100 K" as the text states. The sums (2227 + 2186 + 3194 = 7607) are consistent with that reading. The label conflict is set out here and the block is not sealed.

Benign alternative for the subtest comparisons: a dependent-correlation test with a different inter-subtest correlation, or the paper's stated Fisher transformation applied to a different sample, could produce the printed values. The inter-subtest correlation is not printed, so this cannot be checked.

Alternative explanation for the F results: a P below 0.001 at these degrees of freedom is expected for any F of this size, so the F rows check the printed significance statements only. They do not show that the coefficients or the mediation effects are correct.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers seven rows: four Table 1 category blocks and three F statistics. It does not cover the regression coefficients, the mediation estimates and their quasi-Bayesian intervals, the R-squared or model fit values, the figures, or the supplement, none of which is available in the cached source. The Table 1 race and income blocks, the age SD and the subtest comparisons are not counted. The audit recomputes printed values only and does not evaluate causal interpretation, mediation assumptions, or the choice of covariates.

The cached record and the Table 1 values are the only numeric sources used. No value in this report was read from a figure image. Values are described as printed where they appear in the source, as derived where they were computed from printed values (for example the exact percentages, the feasible sums and the Fisher z values), and no value was taken from the Supplement.
