# Audit Report: Validity and reliability of handgrip dynamometry in older adults: A comparison of two widely used dynamometers.

- Work ID: `nutr-pmc9212147`
- Track: `nutrition-epi`
- PMCID: `PMC9212147`
- Journal: PloS one (2022)

## Target Work & Canonical Source Anchors

The target is a 2022 PLoS ONE comparison of two handgrip dynamometers, the Jamar hydraulic and the Smedley spring device, in 67 community-dwelling adults aged 65 years or older (34 men, 33 women). Each participant was measured on two consecutive days (T1 and T2) with both devices. The audited source is the JATS XML full text for PMC9212147, cached as anchor `pmc_pmc9212147`.

Precheck found two tables, four figures, one editorial note and one supplemental file. It found no trial registration identifiers and no retracted references. The paper states that no participants were excluded.

The scope of this audit is the two-group Table 1 means for the sex-stratified rows (age, and Jamar grip at T1) and the Table 2 difference scores (Jamar minus Smedley, reported as mean with standard deviation and 95 percent interval) at T1 and T2, stratified by sex and by age group. Figures were not used. Each value below is labelled as printed (read from the table or text) or derived (computed from printed values by arithmetic).

## Audited Claims & Verbatim Quotes

Claim 1 is the Table 2 difference row set. The printed rows are All participants (N = 67) at 4.1 and 3.5 kg, Men (n = 34) at 4.9 and 4.2 kg, and Women (n = 33) at 3.2 and 2.7 kg, with standard deviations 4.2, 4.9, 3.2 (T1) and 4.0, 4.5, 3.2 (T2). The source locator is the table block `pone.0270132.t002`.

Claim 2 is the Table 2 age-stratified rows. The printed rows are Young-Old (n = 33) at 4.9 (T1) and 4.7 (T2), with standard deviations 4.3 and 4.4, and Old-Old (n = 34) at 3.3 (T1) and 2.2 (T2), with standard deviations 4.0 and 3.2. The table block is the same as Claim 1.

Claim 3 is the Table 1 age row, printed as 76.2 years for all participants, 75.8 for men and 76.7 for women, with standard errors 0.9, 1.2 and 1.2.

Claim 4 is the Table 1 Jamar T1 row, printed as 27.4 kg for all participants, 34.1 for men and 20.6 for women.

The methods state that no participants were excluded, which supports treating the subgroups as a partition of the full sample of 67.

## Deterministic Forensic Verification

Checks chk-1 to chk-4 (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`) test two things for each stratification. The first is whether the sample-size-weighted mean of the printed subgroup means matches the printed total mean within rounding. The second is whether the printed total standard deviation matches the pooled standard deviation implied by the subgroup means and standard deviations (within- and between-group sums of squares). Results for each:

- chk-1, T1 difference by sex: the weighted mean of 34 men at 4.9 and 33 women at 3.2 is 4.06 (derived), against a printed total of 4.1. The pooled SD is 4.21 (derived), against a printed 4.2. The check returned REPRODUCED_CLEAN.
- chk-2, T2 difference by sex: the weighted mean is 3.46 (derived), against a printed 3.5. The pooled SD is 3.96 (derived), against a printed 4.0.
- chk-3, T1 difference by age: the weighted mean of 33 Young-Old at 4.9 and 34 Old-Old at 3.3 is 4.09 (derived), against a printed 4.1. The pooled SD is 4.20 (derived), against a printed 4.2.
- chk-4, T2 difference by age: the weighted mean is 3.43 (derived), against a printed 3.5. The pooled SD is 4.01 (derived), against a printed 4.0.

Checks chk-5 and chk-6 apply the same weighted-mean test to Table 1 without standard deviations, because Table 1 prints standard errors and the pooled-SD identity needs standard deviations. For age the weighted mean is 76.24 (derived), against a printed 76.2. For Jamar at T1 it is 27.45 (derived), against a printed 27.4. Both are within the tolerance of the printed rounding.

Table 1 and Table 2 confidence intervals were also tested by a grid search (derived, not a registered check type). Each printed mean and each printed standard deviation or standard error was allowed to vary within its rounding interval, and each printed interval endpoint was allowed to vary by 0.05. The interval was taken as mean plus or minus the t quantile for n minus 1 degrees of freedom times the standard error (or standard deviation divided by the square root of n). Every Table 1 interval and every Table 2 interval admits a consistent choice of values, with one exception described under falsification.

Other printed arithmetic checked (derived): the 97 percent and 94 percent of differences within two standard deviations at T1 and T2 equal 65 and 63 of 67 participants, which are integer counts. The two percentage declines in the text (8 percent for Jamar and 7 percent for Smedley, from T1 to T2) match 7.7 and 6.8 percent computed from the printed means. The Young-Old versus Old-Old T2 p value printed as 0.009 corresponds to a pooled two-sample t-test p of 0.0097 from the printed summary statistics (derived), and the range of p values across the rounding corners of the printed means and standard deviations runs from 0.0066 to 0.0140 (derived), so the printed value is consistent with the rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding is claimed, so no counterfactual summary is produced. The diagram shows the path for chk-1 to chk-6: printed subgroup values, the weighted mean and pooled standard deviation, and comparison with the printed totals.

The sensitivity bounds computed are the rounding bounds described above. The weighted mean for each stratification moves by at most 0.05 across the rounding envelope of the printed subgroup means. The pooled standard deviations move by a comparable amount across the envelope of the printed subgroup standard deviations. Neither bound changes the agreement with the printed totals.

## Falsification Checks & Alternative Explanations

The main alternative is that the printed totals were computed on a slightly different subset. The paper states that no participants were excluded, and the subgroup sizes 34 and 33 (and 33 and 34 for age) sum to the stated N of 67 in every stratification. That supports treating the subgroups as a complete partition.

Discrepancies seen but not counted:

1. Men, T1 difference (Table 2). The printed mean is 4.9 and the printed 95 percent interval is 3.3 to 6.7, which has a midpoint of 5.0. The interval implied by the printed mean and standard deviation for 34 participants is 3.19 to 6.61 (derived). The two endpoints differ from the implied values by 0.11 and 0.09 points. Both differences are below the 0.2-point rounding threshold, so this is not counted.
2. Intraclass correlation for the Smedley device. The Results section states an ICC of 0.96 for Smedley in one paragraph and 0.92 in a later paragraph, both for the same reliability analysis. The two printed values contradict each other. This is a single-value discrepancy within the text and is not counted.
3. Power. The methods state that a sample of 64 was adequate for the ANOVA comparison, but the effect size and variance assumptions are not printed, so the power statement cannot be recomputed. This is noted and not counted.

## Limitations & Scope of Verdict

Only printed values from the JATS XML were used. The raw data (S1 Data File) and the supplemental information were not read. The precheck counted one supplemental file, which was not opened.

The subgroup checks test internal arithmetic consistency of the printed means and standard deviations. They do not recompute the underlying paired differences, the Bland-Altman limits of agreement, or the correlation and intraclass correlation coefficients, all of which require the individual-level data.

Figures 1 to 4 were not used. Table 1 means were tested only for the age row and the Jamar T1 row, which are the rows with printed means for both sexes. Citation integrity was not assessed.

The verdict REPRODUCED_CLEAN covers the six checks listed in proof.json and applies to the printed values only. It does not address the validity claims, the device comparison conclusions, or the age and gender interpretations, which depend on the individual-level data and on sampling design.
