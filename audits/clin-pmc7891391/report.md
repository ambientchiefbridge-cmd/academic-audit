# Audit Report: Effects of triheptanoin (UX007) in patients with long-chain fatty acid oxidation disorders: Results from an open-label, long-term extension study.

- Work ID: `clin-pmc7891391`
- Track: `clinical-trials`
- DOI: `10.1002/jimd.12313`
- PMCID: `PMC7891391`
- Journal: Journal of inherited metabolic disease

## Target Work & Canonical Source Anchors

- `pmc_pmc7891391` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7891391&retmode=xml` (SHA-256: `430b6c2485a7c3faceba1e7f01c5128f4f620936915552aa1d80fe845c563f94`)
- `ctgov_nct01379625`, `ctgov_nct01461304`, `ctgov_nct01886378`, `ctgov_nct02214160` (`clinicaltrials_json`): registry snapshots listed in the bundle. The checks in this report do not depend on them.

The target work is an open-label, long-term extension study (CL202, NCT02214160) of triheptanoin in patients with long-chain fatty acid oxidation disorders. Its primary outcome is the annualized rate of major clinical events (MCEs). The study enrolled 75 patients in three cohorts: 24 rolled over from the CL201 study, 20 triheptanoin-naive, and 31 from investigator-sponsored or compassionate-use programs. The three cohort sizes are printed in the Methods and in the headers of Table 1. The publication dates printed in the JATS metadata are received 2020-01-27, accepted 2020-09-01, and published 2020-09-14. The 218-day interval from receipt to acceptance is derived from the printed dates, and the cached precheck reports the same value. The precheck found two tables, two figures, one supplement file, and four NCT identifiers. The supplement (Table S1, Figure S1, and the psychosocial appendix) was not retrieved, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The audit covers the following printed statements. Each quotation was extracted with the desk quote tool and matched against the cached JATS XML.

1. Table 2, GI-related adverse events, printed cohort counts and percentages: "Treatment‐related AEs 8 (33.3) 14 (70.0) 13 (41.9) 35 (46.7) GI‐related AEs 6 (25.0) 12 (60.0) 12 (38.7) 31 (41.3) Grade 3/4 AE 14 (58.3) 12 (60.0) 23 (74.2) 49 (65.3)".
2. Table 1, age groups and cohort sizes: "Age group 0‐1 y 0 (0.0) 3 (15.0) 0 (0.0) 3 (4.0) >1‐6 y 9 (37.5) 6 (30.0) 4 (12.9) 19 (25.3) >6‐18 y 9 (37.5) 7 (35.0) 16 (51.6) 32 (42.7) >18 y 6 (25.0) 4 (20.0) 11 (35.5) 21 (28.0)".
3. CL201 rollover rate ratio: "annualized event rate ratio: 0.54, 95% CI: 0.33, 0.90, P = .0179".
4. Triheptanoin-naive rate ratio: "NBR; annualized rate ratio: 0.66, 95% CI: 0.32, 1.37, P = .2622".
5. Methods, on the comparison statistics: "The ratio of the event rate with triheptanoin over pre‐triheptanoin was provided, along with the two‐sided 95% CI and P ‐value."
6. CL201 rollover rate, printed in Section 3.1: "mean (SD) annualized total MCE rate decreased 45%, from 1.76 (1.64) events/year pre‐triheptanoin to 0.96 (10.9) events/year with triheptanoin".

Each printed value falls into one of three classes in this report. Printed values are copied from the source. Derived values are computed here from printed values, and each derivation is stated where it is used. No value was read off a figure image.

## Deterministic Forensic Verification

Three kernel checks were counted. Their parameters are listed in `proof.json`.

- Check `chk-2` (contingency, Table 1 age by cohort). Entered as printed, the four age rows sum to 3, 19, 32, and 21, and the three cohort columns sum to 24, 20, and 31. The total of 75 is consistent with the printed cohort sizes. The printed total percentages 4.0%, 25.3%, 42.7%, and 28.0% match 3/75, 19/75, 32/75, and 21/75 to one decimal place, and the cohort-cell percentages (for example 4/31 = 12.9% and 16/31 = 51.6%) also reproduce. The check returns `REPRODUCED_CLEAN`.
- Check `chk-3` (rate-ratio midpoint and P value, CL201 rollover). The printed ratio is 0.54 with CI 0.33 to 0.90. The log-scale midpoint of the CI is derived as the geometric mean, sqrt(0.33 x 0.90) = 0.5450. Over the rounding range of the three printed values, the geometric midpoint lies between 0.5393 and 0.5506, which overlaps the printed-ratio range 0.535 to 0.545. A Wald P value derived from the printed CI on the log scale is 0.0161; over the printed rounding range it lies between 0.0126 and 0.0202, which contains the printed P = .0179. The check returns `REPRODUCED_CLEAN`.
- Check `chk-4` (rate-ratio midpoint and P value, triheptanoin-naive). The printed ratio is 0.66 with CI 0.32 to 1.37. The derived geometric midpoint is 0.6621, with a rounding range of 0.6557 to 0.6685, which overlaps the printed-ratio range 0.655 to 0.665. The derived Wald P value is 0.2627, with a rounding range of 0.2478 to 0.2778, which contains the printed P = .2622. The check returns `REPRODUCED_CLEAN`.

Two arithmetic checks were performed by hand and are not counted. The three event-type mean rates for the rollover group sum to 1.766 before triheptanoin (1.30 + 0.383 + 0.083) and 0.960 with triheptanoin (0.89 + 0.014 + 0.056), matching the printed totals of 1.76 and 0.96. The rollover mean rate falls from 1.76 to 0.96, a derived reduction of 45.5%, which matches the printed 45%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the GI-related adverse-event row of Table 2, which is the main uncounted discrepancy. The three printed cohort counts are 6, 12, and 12, which sum to 30, while the printed total is 31 (41.3%, which agrees with 31/75). Each cohort percentage agrees with its own count (6/24 = 25.0%, 12/20 = 60.0%, 12/31 = 38.7%). Adding one patient to any single cell would break that cell's printed percentage, and changing the total to 30 would give 40.0%, not 41.3%. No single-cell change reconciles the row. A one-count difference of this kind is consistent with a transcription error or a patient counted at the total level only, and the printed material cannot distinguish these, so the row is reported but not counted as a defect. Every other row of Table 2 sums to its printed total.

For the counted checks, no counterfactual value is needed. The rate-ratio checks reproduce within the rounding ranges given above and are insensitive to the half-unit rounding of the printed values. Neither rate-ratio check constrains the direction of the effect, and neither addresses confounding or the design's lack of a concurrent control.

The Section 3.1 SD is also bounded. For n = 24 nonnegative values with mean m, the sample SD cannot exceed about m times the square root of n. For the rollover post-triheptanoin total MCE rate, the mean is 0.96, so the bound is about 4.7, and the printed SD of 10.9 exceeds it. A printed SD of 1.09 would lie inside the bound. The bound does not establish which value was intended, so this is recorded but not counted.

## Falsification Checks & Alternative Explanations

The methods statement used for the rate-ratio checks is: "The ratio of the event rate with triheptanoin over pre‐triheptanoin was provided, along with the two‐sided 95% CI and P ‐value." The checks assume a Wald-type interval on the log scale; the printed P values fall inside the derived ranges, which supports that assumption. The Table 1 check depends only on the printed counts and cohort sizes.

Several discrepancies were observed and are not counted, because each has a plausible transcription or reporting explanation that the printed material cannot exclude:

- Table 2 GI-related AEs: cohort cells sum to 30, printed total 31, as described above.
- Section 3.6 states that "Thirty‐four (47%) patients experienced AEs considered at least possibly related to triheptanoin." Table 2 prints 35 (46.7%). Thirty-four of 75 is 45.3%, so the text count and text percentage do not agree with each other; the text percentage matches the table count.
- The rollover SD of 10.9 exceeds the nonnegativity bound for a mean of 0.96 at n = 24.
- The Abstract gives mean study durations of 23.0 and 34.7 months, while Section 3 gives 23.1 and 34.8 months.
- The NBR means in Section 3.1 (2.3 and 1.5) differ from the raw means in the same section (2.95 and 7.72); the NBR is model-based, so the two need not agree.
- Section 3.6 states that about 49% of patients had a severe AE of rhabdomyolysis; Table 2 has no rhabdomyolysis row.
- The IST/other NCT identifiers in Section 2.1 list NCT01461304 twice.
- The paired t-test P = .0319 cannot be recomputed, because the SD of within-patient differences is not printed.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic and internal consistency of Table 1 and the two rate-ratio statements. The supplement, the Figure 1 and Figure 2 images, and the psychosocial appendix were not retrieved or read, so no value in this report comes from a figure image. The paired t-test and Wilcoxon results cannot be recomputed from printed values. The verdict does not evaluate the efficacy claim, the design's lack of a concurrent control, or the attribution of MCE changes to triheptanoin.

The REPRODUCED_CLEAN verdict applies to the three counted checks. The discrepancies listed above, including the Table 2 GI-related row total and the Section 3.1 SD, are unresolved and are reported for reader assessment; they are not counted for or against the verdict.
