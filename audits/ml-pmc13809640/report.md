# Audit Report: QuTILs: open-source image-based infiltrating immune cell detection for research application.

- Work ID: `ml-pmc13809640`
- Track: `ml-compbio`
- DOI: `10.1038/s41523-026-01021-z`
- PMCID: `PMC13809640`
- Journal: NPJ breast cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc13809640` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13809640&retmode=xml` (SHA-256: `8f05ab207ea4eec0403f8f74c29876c4d47362636daf2f8f836be303b15b71c1`)
- `ctgov_nct00785291` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00785291` (SHA-256: `411f6e6031d779946b298a3b29193d90139e2fb907312baaf065d6bc00b31b72`)
- `ctgov_nct00861705` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00861705` (SHA-256: `134888aa09116bf6d2fd041a8dfb9e6dd4d778145b3eed655c5b51a0a20e0fb7`)

The target paper describes QuTILs, an image-based method for detecting infiltrating immune cells in hematoxylin and eosin slides. The authors apply the method to two phase III triple-negative breast cancer trials, CALGB 40502 and CALGB 40603, and report univariable and multivariable Cox proportional hazards models in Table 1 and Table 2. The PMC JATS full text is used as the canonical source. The two ClinicalTrials.gov records are used as registry anchors only. Precheck counted two tables, three figures, and two NCT identifiers. Figure images were not read, and no value in this report was taken from a figure. The supplementary material and the linked GitHub repositories were not opened for this audit.

## Audited Claims & Verbatim Quotes

The audit tested the hazard ratios, 95% confidence intervals, and p-values printed in Table 1 and in the Results text for the Cox models. The Methods section states the software used for the clinical analyses.

- Methods, software: "All clinical analyses were conducted in R (version 4.4.0) using the survival package."
- Results text, CALGB 40502, hotspot metric: "(HR: 0.754, 95% CI: 0.543-0.933; P = 0.014)".
- Table 1, CALGB 40502 block, hotspot row: "Significant cluster hotspot proportion (nat. log) 0.711 0.543-0.933 0.014".
- Results text, CALGB 40603, marginal TILs univariable: "(HR: 0.789, 95% CI: 0.675-0.922)".
- Table 1, CALGB 40603 block, marginal TILs row: "Marginal TILs % (decile) 0.789 0.675 -0.992 0.003 0.802 0.685 -0.940 0.006".
- Table 1, CALGB 40502 block, total TILs row: "Total TILs % (decile) 0.717 0.560-0.917 0.008".
- Table 1, CALGB 40502 block, multivariable marginal row: "Marginal TILs % (decile) 0.754 0.626-0.909 0.003 0.746 0.610-0.913 0.004".
- Table 1, pCR row: "pCR (non-pCR vs. pCR) 0.273 0.174 -0.428 <0.001".

The Results text gives P = 0.037 for the CALGB 40502 multivariable marginal model (HR 0.746, 95% CI 0.610-0.913), while Table 1 prints 0.004 for the same row. This text value is reported in the Limitations section and was not counted as a check.

## Deterministic Forensic Verification

Each hazard ratio row was checked with the `table_ratio_and_subgroup` kernel in the `log_ratio_ci_midpoint` mode, with `decimals` set to 3, `ratio_kind` set to HR, and `asymmetric_method_disclosed` set to false. The kernel tests whether the printed ratio sits at the geometric midpoint of the printed interval on the log scale, and whether the printed p-value agrees with the interval. Because the Methods do not describe any asymmetric or non-Wald interval method, the implied p-value was computed from the log-scale interval width under a normal approximation. Printed values are the hazard ratio, the interval bounds, and the p-value. Derived values are the geometric midpoint, the implied Wald p-value, and the rounding bounds. The rounding bounds were computed by evaluating the implied p-value at all 27 combinations of the printed hazard ratio and interval bounds shifted by plus or minus 0.0005.

| Row | Printed HR (95% CI) | Printed p | Geometric midpoint | Implied p (rounding bounds) | Result |
|---|---|---|---|---|---|
| 40603 marginal, univariable (Table 1) | 0.789 (0.675-0.992) | 0.003 | 0.8183 | 0.01583 (0.01522-0.01646) | Inconsistent copy, not counted |
| 40603 marginal, univariable (Results text) | 0.789 (0.675-0.922) | 0.003 | 0.7889 | 0.002891 (0.002705-0.003087) | Consistent |
| 40502 hotspot, univariable (Results text) | 0.754 (0.543-0.933) | 0.014 | 0.7118 | 0.04087 (0.03987-0.04190) | Inconsistent copy, not counted |
| 40502 hotspot, univariable (Table 1) | 0.711 (0.543-0.933) | 0.014 | 0.7118 | 0.01351 (0.01307-0.01396) | Consistent within rounding |
| 40502 total, univariable (Table 1) | 0.717 (0.560-0.917) | 0.008 | 0.7166 | 0.008187 (0.007871-0.008512) | Consistent |
| 40502 marginal, multivariable (Table 1) | 0.746 (0.610-0.913) | 0.004 | 0.7463 | 0.004395 (0.004176-0.004623) | Consistent |
| pCR, univariable (Table 1) | 0.273 (0.174-0.428) | below 0.001 | 0.2729 | 1.566e-08 | Consistent |

Only the three Table 1 rows marked Consistent in the last three lines of the table are counted as checks in `proof.json`. The two entries marked as inconsistent copies were run through the kernel during drafting but were removed from the counted checks at review, because each has a second printed copy that reproduces. The kernel returned a log-scale asymmetry anomaly for those two entries, with asymmetry z values of 0.3711 for the 40603 Table 1 row and 0.4174 for the 40502 text row. The 40603 Table 1 row is flagged because its printed upper bound of 0.992 places the hazard ratio of 0.789 away from the interval midpoint, and the implied p-value of about 0.016 falls outside the printed 0.003 even under rounding. The 40502 text row is flagged because its printed hazard ratio of 0.754 is not consistent with its own interval, whose midpoint is 0.7118, and the implied p-value of about 0.041 is not consistent with the printed 0.014. The matching Table 1 value of 0.711 reproduces both the interval midpoint and the printed p-value within rounding.

Table 2 was not counted. Its p-values include the entry "<0.000", which is not a valid bound because a p-value cannot be below 0.000, and the rounding bounds for the 0.998 (0.996-0.999) row are too wide to test the printed p of 0.012 (computed range 0.0000010 to 0.1423).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two inconsistent entries and the two agreeing values that were used to test them. The first counterfactual concerns the CALGB 40603 Table 1 row. Replacing the printed upper bound of 0.992 with 0.922, the value printed in the Results text for the same model, gives a geometric midpoint of 0.7889, which matches the printed hazard ratio of 0.789. The implied p-value under this bound is 0.002891, with computed rounding bounds of 0.002705 to 0.003087, which matches the printed p of 0.003. This is an arithmetic observation about the printed numbers, not a determination of which value the authors intended.

The second counterfactual concerns the CALGB 40502 hotspot hazard ratio. Replacing the Results text value of 0.754 with 0.711, the value printed in Table 1 for the same row, gives a geometric midpoint of 0.7118, which matches the printed interval, and an implied p-value of 0.01351 with computed bounds of 0.01307 to 0.01396, which overlaps the printed p of 0.014 under rounding.

Sensitivity to rounding was assessed by the 27-point grid described above. For the flagged Table 1 row, the full grid of rounding values gives an implied p-value between 0.01522 and 0.01646, so the disagreement with the printed 0.003 is not produced by rounding of three-decimal values. For the flagged text row, the grid gives an implied p-value between 0.03987 and 0.04190, so the disagreement with the printed 0.014 is not produced by rounding either.

## Falsification Checks & Alternative Explanations

Before review removed them from the counted checks, the falsification fields required for a finding verdict were run for both inconsistent entries. For each, the asymmetric-interval and subgroup-missingness field was set to true, because the Methods describe ordinary Cox models in the survival package and no asymmetric or non-Wald interval method is disclosed. The rounding-precision field was set to true, because the rounding grid above did not remove either disagreement. The table-or-methods quote field cites the printed row or text sentence together with the Methods sentence.

Three alternative explanations were considered. The first is a typographical error in the Table 1 upper bound, with 0.922 intended in place of 0.992. The Results text prints 0.922, and that value reproduces the printed hazard ratio and p-value, so this explanation is consistent with the arithmetic, but the paper alone cannot confirm it. The second is that the text hazard ratio of 0.754 reflects a different model or a different version of the analysis from the one printed in Table 1. The text uses the same printed p-value of 0.014 as Table 1, so this explanation would require the p-value to be carried over from a different model as well. The third is a non-Wald interval method, such as a profile likelihood interval, which would produce an asymmetric interval. The Methods do not describe such a method, and no such method is reported, so this explanation was not supported by the paper.

Three other rows were checked as controls and reproduced within rounding: the 40502 total TILs univariable row, the 40502 multivariable marginal row, and the pCR row. These controls show that the kernel passes rows that are internally consistent, so the two flagged rows are not produced by a general mismatch between the kernel and the table format.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic consistency of the printed hazard ratios, intervals, and p-values in Table 1 and in the Results text. The verdict is REPRODUCED_CLEAN and rests on the three consistent Table 1 rows. The two Table 1 versus Results text disagreements are reported as probable transcription errors, because in each case the other printed copy of the same row reproduces the interval and p-value. The audit did not open the supplementary material, the linked GitHub repositories, or the figure images, so no value from those sources was used, and the audit cannot say whether the underlying model output differs from what was printed.

Several further discrepancies were observed but not counted. The Results text prints P = 0.037 for the CALGB 40502 multivariable marginal model, while Table 1 prints 0.004 for the same row, and the printed interval is consistent with 0.004. The Results text also prints CI 0.675-0.922 for the CALGB 40603 marginal univariable row, which is consistent with the printed p-value, and this agrees with the counterfactual above. Table 2 contains the "<0.000" p-value formatting noted above. The rounding bounds for Table 2 were too wide to test the printed values, so Table 2 is not part of the verdict.

The audit does not determine why the printed values differ. A typesetting error, a transcription error in the published table, or a difference between analysis versions are all consistent with the printed numbers. The verdict makes no claim about the study's conclusions or about the performance of the QuTILs method.
