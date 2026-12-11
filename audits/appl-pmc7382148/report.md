# Audit Report: Integrated analysis of ultra-deep proteomes in cortex, cerebrospinal fluid and serum reveals a mitochondrial signature in Alzheimer's disease.

- Work ID: `appl-pmc7382148`
- Track: `applied-econ`
- DOI: `10.1186/s13024-020-00384-6`
- PMCID: `PMC7382148`
- Journal: Molecular neurodegeneration

## Target Work & Canonical Source Anchors

The target is the 2020 research article by Wang and colleagues on ultra-deep proteomes of human cortex, cerebrospinal fluid (CSF) and serum in Alzheimer's disease. The canonical source is the PMC JATS XML record, retrieved from the NCBI E-utilities endpoint and anchored by the SHA-256 digest recorded in the scaffold snapshot (`pmc_pmc7382148`, `jats_xml`). The article states that it integrates ten proteomic datasets covering 17,541 proteins across 365 cases. Table 1 lists those datasets with case counts split into AD, MCI and control groups, and it includes a Summary row with totals of 10 datasets, 365 cases, 142 AD, 66 MCI, 157 control and 17,541 proteins.

The track label recorded in the scaffold (applied-econ, subfield Economics) does not match the content of the paper, which is a proteomics and biomarker study. That label was left unchanged in this bundle because it is part of the scaffold metadata. This audit concerns only the case-count arithmetic of Table 1 and a set of count statements in the Results text.

## Audited Claims & Verbatim Quotes

The first audited claim is the cohort description in the Methods section. The verified source text reads: "A total of 110 human brain tissue, 20 CSF, and 11 serum cases were used as discovery cohorts (datasets i, ii, v, x in Table 1 ) for the present proteomics". The numbers 110, 20 and 11 are printed in the text.

The second audited claim is the Summary row of Table 1. The verified source text reads: "Summary 10 365 142 66 157 17,541". Each of the ten dataset rows also carries a Total value, for example the mouse CSF row reads "Mouse CSF ix 11 6 0 5 1058", where the printed Total is 11 and the printed protein count is 1058.

The text also contains count statements that were compared against the table and figure legends. These are recorded here as quotations and are not treated as checks in this bundle. The mouse CSF analysis reads: "1) 1056 proteins were quantified in 6 5XFAD and 5 WT groups that were pooled from 32 mice." The serum analysis reads: "defined 396 DE proteins (Z value > 2 and p value < 0.05)" and, in a separate sentence of the same section, "Three hundred ninety-five proteins were identified as differentially expressed proteins with a Z-score transformed log2 fold difference > 2 and". The cortex-serum overlap is described as "including 21 mitochondrial proteins (Fig. 6 d)" in the text, while the Figure 6d legend reads "Twenty-four mitochondrial DE proteins are plotted in red."

## Deterministic Forensic Verification

Two contingency checks were run on the Table 1 counts. The first check (`chk-1`) uses the ten dataset rows as printed, with AD, MCI and control columns. Each row total reproduces the printed Total column, which gives the values 48, 62, 40, 27, 20, 40, 96, 10, 11 and 11. The column totals are 142 AD, 66 MCI and 157 control, a grand total of 365. All three match the printed Summary row. The check was therefore classed as REPRODUCED_CLEAN.

The second check (`chk-2`) aggregates the same rows by tissue type, which is a derived quantity and not printed in the paper. Cortex (datasets i to iv) sums to 61 AD, 35 MCI and 81 control, a total of 177. Human CSF (datasets v to viii) sums to 69 AD, 31 MCI and 66 control, a total of 166. Mouse CSF (dataset ix) and serum (dataset x) each sum to 6 AD, 0 MCI and 5 control, a total of 11 each. The derived column sums are 142, 66 and 157, and the grand total is 365, which agrees with the printed summary. This check was also classed as REPRODUCED_CLEAN.

The count discrepancies described above were checked by arithmetic only. The serum count is printed as 396 in one sentence and as 395 in another sentence that uses the same thresholds. The mouse protein count is printed as 1056 in the text and as 1058 in the Table 1 row for dataset ix. The cortex-serum mitochondrial count is printed as 21 in the text and as 24 in the Figure 6d legend. The legend also reports 70 non-mitochondrial proteins in the same panel, so the sum 70 plus 24 gives 94, which matches the printed overlap of 94 proteins. The sum 70 plus 21 gives 91, which does not. These three items are recorded as uncounted discrepancies. No check type in the schema fits a comparison between a text count and a legend count, so none of them was submitted as a defect.

A derived ratio was also noted. The text reports that 22 of the 37 proteins shared across the three layers are mitochondrial, and the abstract describes this as 59 percent. The ratio 22 divided by 37 equals 59.5 percent, so the printed 59 percent reflects truncation rather than standard rounding. This is a presentation point and not a count error.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how the Table 1 rows feed the two contingency checks. Because every quantity in the two checks is an integer count, no rounding bound applies to the margin arithmetic. The only sensitivity in this bundle concerns the uncounted serum and mitochondrial items. If the serum DE count of 396 were used in place of 395, the fraction of the 4,826 quantified serum proteins would move from 8.18 percent to 8.21 percent; both values are computed by this audit from the printed numbers and are not printed in the paper. If the cortex-serum mitochondrial count were 21 instead of 24, the mitochondrial share of the 94 shared proteins would be 22.3 percent instead of 25.5 percent. Both percentages are derived by this audit.

The CSF analysis reports three removed outlier samples. Applying that removal to the 20 printed CSF cases leaves 17 analysed cases, but the text does not state the number of AD and control cases after exclusion, so the post-exclusion group sizes cannot be recomputed. This is recorded as an open detail and does not change either check, because both checks use the pre-exclusion counts as printed.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the required methods quote, which is the Methods sentence describing the 110, 20 and 11 discovery cases. The alternative explanations for the uncounted discrepancies are benign. The 396 and 395 serum counts may reflect a late re-run of the differential expression step that was not propagated to one sentence. The 1056 and 1058 mouse counts may reflect a difference between the quantified-protein count before and after a filter. The 21 and 24 mitochondrial counts may reflect a counting change between the text and the legend. None of these explanations can be confirmed or excluded from the published text alone. The arithmetic checks themselves are independent of those explanations, because they use only the Table 1 counts.

The check also does not test the differential expression results. The LIMMA and Benjamini-Hochberg outputs depend on the raw TMT reporter-ion intensities, which are not reproduced in the article text retrieved for this bundle. The ELISA comparison of GPNMB between seven AD and seven control samples reports a Student t-test p value and a Pearson r only in figure panels. Those values were not recomputed, because the underlying measurements are not printed and were not read off the figure image for this audit.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the two contingency checks on Table 1 and does not extend to the biological conclusions, the differential expression lists, the pathway enrichment results or the TOMAHAQ and ELISA validation experiments. The supplementary tables S1 to S6 were not examined, so any claim that depends on them is outside this scope. The three uncounted count discrepancies are reported as observations and are not classed as defects, because no existing check type applies to text-to-legend count comparisons. Values in this report are either printed in the paper, derived by this audit from printed values, or noted as not available. No value was taken from a figure image. The verdict makes no statement about the intent of any author, and it describes only what the printed counts do and do not reconcile.
