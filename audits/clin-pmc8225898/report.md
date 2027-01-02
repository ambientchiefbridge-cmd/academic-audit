# Audit Report: Using a Digital Neuro Signature to measure longitudinal individual-level change in Alzheimer's disease: the Altoida large cohort study.

- Work ID: `clin-pmc8225898`
- Track: `clinical-trials`
- DOI: `10.1038/s41746-021-00470-z`
- PMCID: `PMC8225898`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8225898` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8225898&retmode=xml` (SHA-256: `358655aa2ab58c90528791dba0826d3a127a5a273083a33abdb51a8efdd2dba0`)
- `ctgov_nct02050464` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02050464` (SHA-256: `a40aa91e4741e3c22330b949faa91c8bf2e7cf73829478b1119e710f1e12ad15`)
- `ctgov_nct02843529` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02843529` (SHA-256: `35f5c8400d6a1e2ced12b48d9f4e4fc89f262ad133bd06d147b9e657b0810780`)

The paper reports two semi-naturalistic observational studies of the Altoida Digital Neuro Signature (DNS), a 10-minute digital cognitive test, compared with a paper-and-pencil neuropsychological (NP) battery. Study A (NCT02050464) enrolled 29 participants with mild to moderate Alzheimer's disease. Study B (NCT02843529) enrolled 496 participants, 213 with mild cognitive impairment (MCI) and 283 healthy controls (HC). The Results state a combined total of 525 participants. The main outcome is intraindividual dispersion, the variability of a person's scores across tasks, compared between the two testing methods over follow-up visits every 6 to 8 months.

The audit used the JATS XML full text and the cached ClinicalTrials.gov records. The supplementary files and the per-participant data were not retrieved.

## Audited Claims & Verbatim Quotes

The claims checked are the overall dispersion score, the group means and standard deviations, the group sizes, and the one-way F test. Quotations are verbatim as flattened from the JATS XML.

- Results: "The dispersion score across the entire sample was 11.45 (SD = 5.12) T score units."
- Results: "the AD group (m = 23.78, SD = 4.54) exhibits the highest variability, followed by the MCI (m = 12.48, SD = 2.91), and the HC (m = 8.09, SD = 1.64)."
- Results: "Inferential analysis on the comparison of the values shown in Fig. 2 reveals that IIV differs between groups (F(2,522) = 34.252, p < 0.001, η2 = 0.25)."
- Study B description: "which included 496 participants (213 MCI and 283 HC)."
- Study A description: "Study A ... was a semi-naturalistic observational study that included 29 participants, age 65+, with mild to moderate AD diagnosis."
- Methods: "calculated for each individual based on their reaction times."

The Methods state one exclusion from the analysis: "Seven participants were excluded from the data analysis due to poor data quality." The next sentence gives the Study B cohort as HC (n = 283) and MCI (n = 213), and the F test has 522 residual degrees of freedom, which matches 525 analysed participants in three groups. The seven are therefore read as removed before the printed group sizes. The Results do not print an n for the overall dispersion value.

## Deterministic Forensic Verification

One kernel check was run and sealed as a finding. It compares the printed overall dispersion mean and SD with the three group means, SDs and sizes (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`, run on the complete-case group sizes that match the F test).

- Inputs: HC n 283, mean 8.09, SD 1.64; MCI n 213, mean 12.48, SD 2.91; AD n 29, mean 23.78, SD 4.54; total n 525; printed total mean 11.45; printed total SD 5.12; two decimals for both.
- Weighted mean of the group means, computed by the kernel: 10.738. The printed overall mean is 11.45. The gap is 0.712, against a rounding allowance of 0.01. This fails.
- Pooled SD from the within-group and between-group sums of squares: feasible range 4.512 to 4.523 with sample SDs. The printed overall SD of 5.12 lies outside that range. This fails.
- Verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. The kernel returned two anomalies, and both are in the one sealed check.

The total n of 525 is not printed beside the overall value. It is the sum of the printed group sizes (283 + 213 + 29), and it matches the denominator of the printed F test, F(2,522), since 525 minus 3 groups gives 522. The seven participants excluded for poor data quality are not part of that 525 on this reading, so the sum was used as the n behind the overall value. If the seven were instead still inside the printed group sizes, removing them all from one group moves the weighted mean only to between 10.56 (all from AD) and 10.77 (all from HC), which still does not reach 11.45.

Values recomputed by hand and not sealed, because no kernel tests them:

- One-way F from the printed group means, SDs and sizes: sum of squares between 7,563.5 and within 3,130.8 give F = 630.5, against a printed F of 34.252. The printed p of below 0.001 holds under either value.
- Effect size: from the printed F and degrees of freedom, 2F/(2F + 522) = 0.116, against a printed eta-squared of 0.25.

Rows run: one kernel check, one failing, none passing. Hand-recomputed rows: three (weighted mean, pooled SD, F from summary statistics) plus the eta-squared. Table 1 and the group t tests were examined but not sealed (see the next section).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the three group means and sizes are correct, the overall mean of the entire sample is 10.74, not 11.45. If the overall value is correct, the group means or sizes must differ from those printed, or the overall value covers participants not in these groups. Restricting the calculation to Study B (283 HC and 213 MCI, n = 496) gives 9.97, which also does not reproduce 11.45. The paper describes the overall value as covering the entire sample, so that restriction is not a reading the paper supports.

The pooled SD under population-style divisors (dividing by n, not n minus 1) is 4.514 to 4.526, which still excludes 5.12. Any overall SD near 5.12 would need a between-group spread larger than the printed group means produce. The discrepancy of 0.71 in the mean is about 70 times the printed rounding allowance, so rounding cannot explain it.

## Falsification Checks & Alternative Explanations

- Unit and scale: the group values are described as dispersion translated into standard deviation (Figure 2 legend), while the overall value is given in T score units. The Results present both as the same dispersion measure for the same participants, and the sealed check assumes they share one scale. If the overall value used a different scale, the check would not apply; the paper does not state a conversion.
- Denominator: the check assumes all 525 participants contribute to the overall value. The Methods exclude seven participants for poor data quality, and the F test's degrees of freedom match the full 525, so the exclusion is read as made before the group sizes were printed. Taking the seven from any single group gives 10.56 to 10.77, not 11.45. A restriction to Study B gives 9.97, which does not match either.
- Testing method: the paper measures dispersion with both the digital test and the paper-and-pencil battery, and it does not say which method the overall value or the three group means come from. The check reads them as the same measure because the text gives them in the same Results section for the same participants. If they came from different methods, the check would not apply; this is why the headline impact is recorded as unclear.
- Standard deviation convention: sample and population divisors were both tested, and neither brings the overall SD within the feasible range.
- Rounding: the printed means and SDs are at two decimals, so the allowance used is 0.005 per value, and the mean tolerance is 0.01. The gap of 0.71 is far outside it.
- Weighting: the check uses the printed n for each group, and the F test's second degree of freedom (522) supports the n total of 525.

No finding is sealed for the F test, the eta-squared value or the group t tests, because no kernel tests them. The F-test discrepancy is reported above with its recomputed value.

## Limitations & Scope of Verdict

The verdict covers only the overall dispersion mean and SD, as printed, against the three printed group means and sizes. It does not address whether the dispersion measure is valid, whether the two testing methods are comparable, or whether the headline comparison holds. The Table 1 paired comparisons (21 rows, three groups across seven intervals, each with t, p, Cohen's d and 95% CI) were not sealed. All 21 printed p values match a two-sided t test at 2 degrees of freedom to three decimals, but the degrees of freedom and paired sample size for each row are not printed, so the rows cannot be bound. The group t statistics in the Results (HC t = 10.00106, MCI t = 7.02195, AD t = 6.65272) have the same problem: for the AD test, p = 0.000011 corresponds to 14 degrees of freedom, not the 28 that 29 participants would give.

The abstract's duration statement (45 to 120 minutes for the conventional battery) differs from the Methods (120 to 140 minutes). The ranges are not single values, so the matched comparison mode cannot compare them; this is recorded in the examination inventory and not sealed. The ClinicalTrials.gov registry records were cached but were not compared against the registered outcomes in this audit, so no statement is made about registry concordance. The supplementary material and per-participant data were not retrieved.
