# Audit Report: Later Meal and Sleep Timing Predicts Higher Percent Body Fat.

- Work ID: `nutr-pmc7823810`
- Track: `nutrition-epi`
- DOI: `10.3390/nu13010073`
- PMCID: `PMC7823810`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc7823810` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7823810&retmode=xml` (SHA-256: `0ab6d61732988066cb9c5c5a27f0fa555e00e0d11cd59e45751be7556cc3945f`)
- `ctgov_nct03571048` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03571048` (SHA-256: `f92564b2e3873da92384fc3f7c4769aa3157b2590af9d71c0a25cbba469877d5`)

The paper reports objectively measured meal timing (time-stamped photographs), sleep (wrist actigraphy) and physical activity (thigh accelerometer) over 7 days in 83 adults with overweight or obesity. Its associations with percent body fat come from univariate linear regressions adjusted for sex (Table 3, with n between 45 and 82), and its associations with BMI come from univariate regressions with no adjustment printed (Table 4). The registry record for NCT03571048 lists body weight change at 12 weeks as the primary outcome. This paper reports the 7-day baseline data, so the registered outcome is not compared here. The figure images and any supplementary files were not retrieved, and no value in this report is read from a figure.

## Audited Claims & Verbatim Quotes

Three printed values were compared with the paper's own tables:

1. Abstract, midpoint of the eating window: "(FDR p value = 0.029)". Table 3, row "Midpoint of eating window (hour)": "1.35 [0.51, 2.19] 0.002 0.031 77".
2. Results, start of the eating window: "( p -value = 0.003, FDR p -value = 0.010)". Table 3, row "Start of eating window (hour)": "1.25 [0.6, 1.91] 0.0003 0.010 77".
3. Results, energy intake and BMI: "0.53 (95% CI: 0.26, 79)". Table 4, row "Energy intake (100 kcals)": "0.53 [0.26, 0.79] 0.0002 0.010 45".

Table 1 blocks were checked as counts that must sum to the printed N: sex (Female 71 (86%), Male 12 (14%)), race (six categories including the unknown row) and ethnicity (Hispanic or Latino 13 (16%), Not Hispanic or Latino 69 (83%), Unknown/not reported 1 (1%)). The abstract prints "83 individuals with overweight and obesity", and the Results print "Eighty-three participants were included in the final analyses".

## Deterministic Forensic Verification

Six checks were sealed. Three are sound mismatches and three are passing count-sum reconciliations.

- `chk-abstract-fdr-midpoint-vs-table3` (claim_consistency, matched): 0.029 vs 0.031, gap 0.002 (derived), tolerance 0.001 (derived). Mismatch.
- `chk-results-p-start-vs-table3` (claim_consistency, matched): 0.003 vs 0.0003, gap 0.0027 (derived), tolerance 0.00055 (derived). Mismatch.
- `chk-results-bmi-energy-ci-upper-limit` (claim_consistency, matched): 79 vs 0.79, gap 78.21 (derived), tolerance 0.505 (derived). Mismatch.
- `chk-table1-sex-count-sum`, `chk-table1-race-count-sum`, `chk-table1-ethnicity-count-sum` (contingency, one-way rows): counts sum to 83 (derived) and every printed whole percentage reproduces (derived, rounding to whole percent). Pass.

Checks sealed: 6 (3 sound mismatches, 3 passing). Rows run: Table 1 had 11 count cells and 11 percentage cells, all covered by the three sealed blocks. Table 3 had 26 rows and Table 4 had 26 rows. For each row of both tables, the p-value implied by the printed interval was recomputed by hand (t distribution; n - 3 degrees of freedom for Table 3 because percent-fat models were adjusted for sex, and n - 2 for Table 4 because no adjustment is printed for BMI models). Rounding bounds were applied at the printed decimals. All 52 rows reproduce their printed raw p-value to the printed decimals. These 52 rows are not sealed: the kernel needs a standard error, and the printed interval does not give one without a derived degrees-of-freedom assumption.

Passing comparisons that were not sealed: the Table 3 and text values for MET-h (1.56 with CI -2.51 to -0.61 in the text; -1.57 with CI -2.52 to -0.62 in Table 3) differ by 0.01 in each number. That equals the kernel tolerance for two-decimal values (0.005 + 0.005), so this is inside rounding. The abstract values for the start row (FDR 0.010), the sleep-end row (1.64 [0.56, 2.72], FDR 0.044) and the midpoint estimate and interval (1.35 [0.51, 2.19]) agree with Table 3. The Results text values for steps (-0.66 [-1.06, -0.26], p 0.002, FDR 0.029) and for sleep end (p 0.003, FDR 0.044) agree with Table 3. The stated missingness of 45.8% for energy intake is consistent with energy-intake data for 45 of 83 participants (38 / 83 = 45.78% missing, derived).

Discrepancies seen but not sealed:

- Table 3 FDR values. Benjamini-Hochberg applied to the 26 printed raw p-values, with family size 26 (derived), reproduces 2 of 26 printed FDR values to within 0.005. The family, the procedure and any sensitivity analysis are not stated, so the comparison is reported and not sealed. Three rows print the same raw p-value, 0.002 (MET-h, steps, midpoint). Benjamini-Hochberg gives tied raw values the same adjusted value, yet the printed FDR values are 0.029, 0.029 and 0.031. The unrounded raw values could differ, so this is recorded as unsealed.
- Table 2, eating-window midpoint. The printed midpoint mean is 14:30. The start mean (08:48) and end mean (20:06) give a midpoint of 14:27 (derived: (528 + 1206) / 2 = 867 minutes). Each mean is printed to the minute, so the implied midpoint lies between 14:26.5 and 14:27.5 (derived). The duration mean (11:18) equals end minus start exactly. No kernel mode tests linear mean identities, so this is reported and not sealed.
- Table 2, sleep midpoint. The printed midpoint mean is 03:06. The onset mean (23:18) and offset mean (06:36, after midnight) give 02:57 (derived: (1398 + 1836) / 2 = 1617 minutes, 02:57). The paper does not state how times across midnight were averaged, so the difference of 9 minutes is reported and not sealed.
- The midpoint of the eating window has FDR 0.031 in the Results text and Table 3 and 0.029 in the abstract. That disagreement is sealed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the abstract mismatch, the value that would reproduce the abstract is an FDR-adjusted p-value of 0.029 in Table 3, which requires an unrounded value between 0.0285 and 0.0295 (derived). Table 3 prints 0.031, which requires 0.0305 to 0.0315 (derived). The two ranges do not overlap. Both values are below 0.05.

For the Results p-value, a p-value of 0.003 with 74 degrees of freedom requires a t statistic of about 3.07 (derived). The printed interval 0.60 to 1.91 around an estimate of 1.25 gives a t statistic of about 3.80 (derived), and with rounding bounds the implied two-sided p-value lies between 0.00025 and 0.00034 (derived). The value 0.0003 in Table 3 is therefore the value that the printed interval supports.

For the BMI interval, the value that reproduces the printed estimate is 0.79 as the upper limit: the midpoint of 0.26 and 0.79 is 0.525, which rounds to the printed 0.53 (derived). The value 79 would place the midpoint at 39.63 (derived).

None of these sensitivity values changes a significance decision at 0.05.

## Falsification Checks & Alternative Explanations

For each sealed mismatch, the alternatives were examined in the check text. Rounding cannot produce the two abstract and table values, because the two rounding intervals do not overlap. A different model cannot explain the start-of-window p-value, because the Results text and Table 3 print the same estimate, interval, sample size and sex adjustment, and the printed interval itself implies a different p-value. A different degrees-of-freedom value (74 or 76) does not change the result. The BMI upper limit is a single-value mismatch; the printed estimate supports 0.79 and does not support 79.

The unsealed FDR comparison has an alternative explanation that the paper does not rule out: the FDR values may come from a different family size or procedure. That alternative is why the Table 3 FDR column is reported rather than sealed. The sealed abstract mismatch is different: the abstract and Table 3 print two values for the same row. A second family size would explain the disagreement only if the paper said so, and it does not.

The midpoint and sleep-midpoint mean differences could arise from a different averaging convention, for example for times near midnight or for different subsets of participants. The paper does not state either convention, so both are reported and not sealed.

The passing Table 1 checks were tested against the printed counts only. No alternative denominator other than 83 was needed to reproduce the printed percentages, and the abstract's N of 83 is the same value.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the abstract and the Results text in the cached full-text XML. It does not include the figure images, the supplementary files (not retrieved), the raw food records or accelerometer data, or the elastic net output. The elastic net coefficients, mean absolute errors and R-squared values cannot be recomputed from printed numbers.

The registry record was used only to confirm the registered primary outcome (body weight change at 12 weeks) and the enrollment count (95). The paper reports baseline 7-day associations, so no registered-outcome comparison was made.

The sealed mismatches are matters of reporting precision and transcription. They do not test whether the associations are causal, which the paper itself states it cannot establish. The findings are limited to the printed values in this paper.
