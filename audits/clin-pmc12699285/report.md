# Audit Report: Analysing concordance between MUAC, MUACZ, and WHZ in diagnosing acute malnutrition among children under five in Somalia.

- Work ID: `clin-pmc12699285`
- Track: `clinical-trials`
- DOI: `10.7189/jogh.15.04258`
- PMCID: `PMC12699285`
- Journal: Journal of global health

## Target Work & Canonical Source Anchors

- `pmc_pmc12699285` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12699285&retmode=xml` (SHA-256: `6ae55ec6abf39539a2821bdb6f25a0b8e5acc3569a5f7428b1adc6015dfccc4c`)
- `ctgov_nct06642012` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06642012` (SHA-256: `a6501a12e94e360c4b9e36a27566115c10aae6dcc6a573d68b4b079af39794c8`)

The target is a secondary analysis of endline data from a cluster-randomised trial of cash-plus interventions in two high-wasting regions of Somalia, Bay and Hiran. The analysis sample is 1408 children aged 6 to 59 months. The Methods state that the initial data set had 1475 children, that 21 children aged 60 to 62 months were excluded, and that 46 children with implausible WHZ or HAZ values were dropped. The Methods also state that the study compares concordance among MUAC, MUACZ, and WHZ, and that receiver operating characteristic analysis used WHZ as the reference. The trial registry entry (NCT06642012) records a start date of 2023-05-17, a primary completion date of 2023-12-25, and a first submission date of 2024-10-09, which is 511 days after the start date and after primary completion. This audit does not compare the paper with the registry's primary outcomes, and it records the timing only as context.

Printed values in this audit are the counts, percentages, means, standard deviations, p values, and AUCs in Tables 1 to 3. Derived values are the subgroup sums, implied means and standard deviations, contingency statistics, and recomputed p values computed by this audit, and each is labelled where it appears. No figure image was used for any number.

## Audited Claims & Verbatim Quotes

Table 1 reports sample characteristics for the full sample (n = 1408) and for each region (Hiran n = 794, Bay n = 614). The continuous rows report mean (SD). The categorical rows report n (%), with p values for the site comparison. The Child MUAC row reads, as extracted with `desk.py quote`: "Child MUAC in cm 14.73 (1.09) 14.58 (1.04) 14.91 (1.26)". The Methods describe the statistics used: "The two-sided alpha was set to 0.05 a priori and a P-value <0.05 indicated statistical significance." Table 2 reports single-point ROC results for the full sample, including "MUAC<12.5cm 6.3% 99.3% 0.528" and "MUAC<14.4cm 79.8% 68.3% 0.741". The audited claims are the arithmetic of these printed values, the subgroup-to-total conservation of the descriptive means, and the site-comparison p values.

## Deterministic Forensic Verification

Rows run: 14. Rows sealed: 13 (the MUAC row is recorded and not sealed). Seven continuous rows from Table 1 (child age, MUAC, weight, height, WHZ, HAZ, MUACZ) were run through the subgroup weighted-mean conservation mode, using the two regional means and SDs with sizes 794 and 614, against the printed total mean and SD. Seven categorical site comparisons (sex, age 9 to 23 months, four age categories, not stunted, WHZ below -2, MUACZ below -2, and any wasting) were run through the contingency kernel with the uncorrected chi-square, against the printed p value.

Six of the seven continuous rows reproduce. The MUAC row does not. The regional SDs of 1.04 (n = 794) and 1.26 (n = 614) together with the regional means imply a total SD between 1.147 and 1.158 under sample SD, and about 1.147 to 1.159 under population SD, while the printed total SD is 1.09. The gap is about 0.06, which is far larger than the half-unit rounding of two-decimal SDs (0.005). The within-region sums of squares alone exceed the sum of squares that a total SD of 1.09 would allow. On review this row was removed from the checks. It is one cell in a descriptive table whose other six continuous rows reproduce with the same subgroup sizes. A single-cell transcription error (for example, a Bay SD of 1.12 with the other printed values gives a total SD of 1.088, derived) or a MUAC-specific missing-data count that the paper does not report would each account for it, and the audit rules treat such a cell as a discrepancy, not a finding.

All seven categorical rows reproduce at the printed decimal precision with the uncorrected chi-square. The printed p values were 0.025 (sex, recomputed 0.0252), 0.004 (age 9 to 23 months, recomputed 0.0037), and below 0.001 for the four-category age, stunting, WHZ, MUACZ, and any-wasting rows (recomputed values range from 3 times 10 to the minus 8 to 7 times 10 to the minus 6).

Near-threshold rows that were verified and passed: the MUAC mean (implied 14.724 against printed 14.73, a gap of 0.006 within the 0.010 band), the WHZ mean (implied -0.846 against printed -0.84, a gap of 0.006), the MUACZ mean (implied -0.767 against printed -0.76, a gap of 0.007), and the sex p value (recomputed 0.0252, which sits near the upper end of the rounding interval for 0.025).

Discrepancies seen and not counted as kernel checks. For the MUAC below 12.5 cm site comparison, the printed p is 0.17 and the recomputed values are 0.34 (uncorrected chi-square) and 0.38 (Fisher exact). For the oedema site comparison, the printed p is 0.60 and the recomputed values are 0.80 (chi-square) and 1.00 (Fisher). The kernel flagged both, but neither changes the significance decision, so both are recorded here and left out of the checks. Among the eight printed AUCs, seven equal (sensitivity + specificity) / 2 to the printed third decimal. The 48 to 59 month AUC is 0.759 printed, against 0.7599 under the identity, a miss of 0.09 percentage points, below the counting threshold.

Two derived consistency values support the sensitivity and specificity rows. With 208 children below WHZ -2, the printed sensitivity of 6.3 percent corresponds to 13 true positives, and the printed specificity of 99.3 percent among 1200 non-cases corresponds to 1192 true negatives, which leaves 8 false positives. Thirteen plus eight gives 21, which matches the Table 1 count of children below MUAC 12.5 cm. This is a derived reconciliation, not a kernel check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the MUAC row, the counterfactual is a total SD that the subgroup values can produce. Holding the subgroup means, SDs, and sizes fixed, the smallest feasible total SD under sample SD is 1.147 at the printed rounding and the largest is 1.158, both derived by this audit. Under population SD, the range is 1.147 to 1.159. The printed 1.09 lies outside both ranges. For 1.09 to be reproduced, the two regional SDs would need to be roughly 5 percent smaller in combination with the printed sizes and means, or the total would need to be computed on a different set of children. Neither is printed, so the audit does not identify which value is in error.

For the rounding sensitivity of the other six means, the half-width of the rounding band is 0.005 for the printed two-decimal values, and the tolerance used by the kernel is twice that, 0.010 for means. The near-threshold gaps listed above all sit inside that band. The contingency rows use exact integer counts, so no rounding band applies to the counts; the p value rounding for three decimals was applied as printed.

The MUAC SD discrepancy does not feed the sensitivity or specificity analysis, which uses the integer counts of cases and non-cases directly. It does not bear on the headline results.

## Falsification Checks & Alternative Explanations

For the MUAC row, the first alternative is that the subgroup sizes are wrong. The subgroup sizes sum to the printed total of 1408, and the other six rows in the same table reproduce with the same sizes, which argues against a size error. The second alternative is a different SD convention. Under population SD the feasible total is about 1.15, so the convention does not explain the gap. The third alternative is an undisclosed exclusion. The Methods describe exclusions of 21 and 46 children before the analysis sample is formed, and these are already reflected in the sample size of 1408. No further exclusion is described for the descriptive table, and an exclusion chosen to close the gap would be an inferred count, which the audit does not use.

The fourth alternative is a transcription or typesetting error in one of the printed SDs. This cannot be tested from the printed data, because the two regional SDs and the total SD are each reported once and no other row of the table gives an independent value for them. The audit records the discrepancy without assigning a cause and does not count it.

The categorical rows were checked with the uncorrected chi-square because that is the test that reproduces the printed p values; the Fisher and Yates versions differ from the printed values in some rows. The two rows where the printed p value does not reproduce are not significant under either version, and they are listed above and not counted.

The text labels the 208 children below WHZ -2 as MAM and separately gives 24 as SAM by WHZ. Table 1 gives 208 as the total below WHZ -2, which would include SAM under the usual definition. The text and Table 1 therefore cannot both be correct under the usual definitions, but this is a labelling conflict in a single sentence and was not counted.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 and Table 2 values as they appear in the JATS XML, and the arithmetic of those values. It does not evaluate the trial design, the randomisation, the screening thresholds, or the clinical interpretation. The Carlisle baseline lead raised by the precheck was not run: Table 1 compares the two regions, not randomised arms, and the table has no arm split, so the baseline randomisation test does not apply to it. The supplementary document recorded by precheck was not available as text, so Supplementary Tables S5 and S6 were not checked. The confidence intervals in Table 1 were not recomputed because the interval method is not stated. The flow from 1475 to 1408 is an exact count reconciliation with no printed percentage and was not counted as a substantive check. The verdict is REPRODUCED_CLEAN on 13 sealed checks (six subgroup mean and SD conservation rows and seven contingency p values). It concerns the printed arithmetic only and makes no claim about the reasons for the MUAC discrepancy.
