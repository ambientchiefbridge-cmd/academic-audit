# Audit Report: Association between pretreatment emotional distress and immune checkpoint inhibitor response in non-small-cell lung cancer.

- Work ID: `clin-pmc11186781`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-02929-4`
- PMCID: `PMC11186781`
- Year: 2024

## Target Work & Canonical Source Anchors

- `pmc_pmc11186781` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11186781&retmode=xml` (SHA-256: `86a7e6ffa9bb8d8c96c480e077eb4fd51edb7d5603da3005f3e0f74ce6af8643`)

The target is a prospective observational cohort (STRESS-LUNG-1, registered as NCT05477979) of 227 patients with advanced non-small-cell lung cancer treated with immune checkpoint inhibitors. Patients were grouped by baseline emotional distress (ED): 111 with ED and 116 without. The primary endpoint is progression-free survival (PFS), with data cut off on 30 November 2023. The paper states that the primary endpoint was changed from objective response rate and PFS to PFS alone, and gives the reason. The source is a single JATS XML record. Extended Data Tables 1 to 3 and the supplementary figures are not present as cell values in the source, so they could not be checked. The precheck found no retraction or expression of concern for the target, and no PubPeer entry was surfaced by the tools.

## Audited Claims & Verbatim Quotes

The primary claim is that ED was associated with shorter PFS (hazard ratio 1.73, 95% CI 1.23 to 2.43, P = 0.002). The secondary claims are an objective response rate of 46.8% in the ED group against 62.1% without ED, an odds ratio of 0.54 with P = 0.022, and a two-year overall survival rate of 46.5% against 64.9%. The Cox hazard ratios are reported in Table 2 and in the Results text. The sealed checks use the printed counts in Table 1, which report baseline characteristics by ED status with a chi-squared p value in the final column for each characteristic. The six sealed rows are sex, histologic type, disease stage, PD-L1 expression, marital status (Fisher exact test, per the table footnote), and neutrophil to lymphocyte ratio. Each verbatim locator is stored in `proof.json` and was produced with `desk.py quote`.

## Deterministic Forensic Verification

Rows run and sealed:

- Table 1 category rows: 42 rows, each with a total, a no-ED count and an ED count. Every row's two group counts sum to its total, and the column sums equal 116 and 111 for every characteristic block. All 42 printed percentages reproduce at one decimal against the group sizes of 227, 116 and 111. Not entered as separate checks.
- Table 1 p values: 20 p values were recomputed from the printed counts. The uncorrected Pearson chi-squared p values are age 0.9830, sex 0.0181, performance status 0.3051, smoking status 0.1287, smoking index 0.2590, histologic type 0.0043, disease stage 0.0824, PD-L1 0.7681, treatment 0.2058, metastatic sites 0.1579, brain or liver metastases 0.47645, hypertension or diabetes 0.1463, BMI 0.1092, NLR 0.0753, job status 0.4823, caregiver 0.1206, residence 0.0731, income 0.6190 and education 0.3467. The Fisher exact p for marital status is 0.71703. All 20 round to the printed values. Six were sealed as `contingency` checks (sex, histologic type, disease stage, PD-L1, marital status with the Fisher test, and NLR). The other 14 were not sealed as separate checks.
- Table 2 PFS: 58/116 (50.0%) and 79/111 (71.2%) reproduce. The event total of 137 matches the text.
- Table 2 response categories: the category counts sum to 116 and 111. Eleven of 12 printed percentages reproduce. The exception is recorded below.
- Objective response rate: complete plus partial response gives 72/116 (62.1%) and 52/111 (46.8%), which reproduce. The printed intervals (53.2 to 70.9 and 37.6 to 56.1) match Wald 95% intervals from these counts. Not sealed.
- Odds ratio for response: (52 x 44) / (59 x 72) gives 0.5386, which rounds to the printed 0.54. Not sealed, since the test behind P is not named.
- Hazard ratios: the Wald P values implied by the printed intervals are 0.00160 (PFS, unadjusted, printed 0.002), 0.00604 (PFS, multivariable, printed 0.006), 0.01185 (stage IV, printed 0.012), 0.00197 (PD-L1 50% or more, printed 0.002) and 0.01608 (two-year OS, printed 0.016). The log midpoints of the intervals give 1.728, 1.630, 1.724, 0.4157 and 1.824, which match the printed hazard ratios within rounding. Not sealed, since the Cox models need individual-level data.

Rows near a threshold or rounding edge: the brain or liver metastases p value (derived 0.47645, printed 0.476) lies about 0.00005 below the upper rounding edge. The PD-L1 hazard ratio of 0.42 has a derived log midpoint of 0.4157, which sits near the lower rounding edge of 0.415. The Table 2 no-ED "could not be evaluated" percentage is the one printed value that misses its recalculation, and it is discussed below. No p value in this audit lies near the 0.05 significance threshold on the printed scale, and the nearest p value to the threshold is the response odds ratio P of 0.022.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked is the recomputation of each chi-squared or Fisher p value from the printed counts, with no value taken from the figure images. The derived value is the output of the recomputation. The printed value is the number in the table. For the sealed rows, the printed values match the uncorrected Pearson test. The Yates-corrected values for the same rows would be 0.0347 for sex, 0.0065 for histologic type, 0.1091 for disease stage and 0.1056 for NLR. These do not match the printed values to the printed precision, so they are not used. Under a Yates-corrected test the sex row would remain below 0.05, so the significance decision for that row would not change, but the printed value would not reproduce.

The rounding bounds are half of the last printed decimal: 0.05 percentage points for one-decimal percentages and half of the last printed decimal for each p value. A percentage row would be flagged only when the derived and printed values differ by more than two half-units, that is 0.1 percentage points. No row exceeded that threshold, including the one discrepancy listed below, which differs by 0.052 percentage points. The percentages were read from the printed table, and the derived values use only the printed counts.

## Falsification Checks & Alternative Explanations

The paper states that chi-squared tests were used for proportions and that Fisher's exact test was used for marital status. The sealed rows agree with that statement. A Fisher exact test on the sex row would give 0.0225, which does not round to the printed 0.018, so the uncorrected Pearson test is the version that reproduces for that row. The Table 1 p values for the 2x2 rows could also be affected by low expected counts, such as the monotherapy row of 12 patients, but the printed values reproduce under the uncorrected test, so no alternative test was needed.

Discrepancies recorded in this report but not entered as checks:

1. Table 2, no-ED group, "could not be evaluated": 4 of 116 is 3.448%, which prints as 3.4, but the table prints 3.5. The printed value misses its rounding bound by about 0.002 percentage points. A denominator of 115 would give 3.478%, which prints as 3.5. The total of 116 is used in every other row of the response table, so this is recorded as a possible single-cell or denominator issue and is not counted.
2. Results, secondary endpoint: the odds ratio for response is given with P = 0.022. The derived chi-squared p values are 0.0213 (uncorrected), 0.0301 (Yates) and 0.0238 (Fisher). A Wald test on the log odds ratio gives 0.0218, which rounds to 0.022. The test is not named in the paper, the significance decision is unchanged, and the value matches under a different test the paper does not rule out, so it is not counted.
3. Table 1 row label "Brian/liver metastases" appears to be a typographic error for brain or liver metastases. It has no numerical effect.
4. Extended Data Tables 1 to 3 and supplementary figures 1 to 3 are not present as cell values in the source XML, so the logistic regression, the propensity-matched baseline, and the quality-of-life results could not be recomputed.
5. The registry record NCT05477979 was not compared with the paper's outcomes in this audit. The paper itself discloses the change of primary endpoint, so no registry_diff check was run.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN rests on six sealed recomputations of chi-squared or Fisher p values from the printed counts in Table 1. Those six checks meet the threshold of at least two substantive verified checks. The verdict does not assess the Cox models, the propensity-matched or inverse-probability-weighted analyses, the logistic regression in Extended Data Table 1, or the quality-of-life results, because those depend on individual-level data or on tables that are not present in the source. The audit does not evaluate the causal interpretation or the study design. The discrepancies listed above are recorded as observed in the printed tables and text and are not counted in the verdict.
