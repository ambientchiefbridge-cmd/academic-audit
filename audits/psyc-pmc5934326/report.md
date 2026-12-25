# Genome-wide association analyses identify 44 risk variants and refine the genetic architecture of major depression

![Mechanism diagram: case count discrepancy](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is Wray NR, Ripke S and co-authors, "Genome-wide association analyses identify 44 risk variants and refine the genetic architecture of major depression", Nature Genetics (2018), DOI 10.1038/s41588-018-0090-3, PMCID PMC5934326. The canonical source is the PMC JATS full text (source_id pmc_pmc5934326). Source anchors used: the abstract (xpath .//abstract), the discussion summary sentence (.//sec[@id='S8']), the Table 1 total row (table-wrap T1), and the Table 2 caption (table-wrap T2). Supplementary Tables 1 to 12, the LDSC input files and the conditional-analysis output were not retrieved. Figures were not used as numerical sources. Printed values were read from the JATS text tables. Derived values are recomputed from printed values in this bundle.

## Audited Claims & Verbatim Quotes

Failing claim: the discussion summary sentence reads "In summary, this GWA meta-analysis of 135,438 MDD and major depression cases and 344,901 controls identified 44 loci." The abstract reads "We conducted a genome-wide association (GWA) meta-analysis based in 135,458 cases and 344,901 control". The Table 2 caption reads "44 significantly associated genomic regions in meta-analysis of 135,458 major depression cases and 344,901 controls". The Table 1 total row prints "Total 135,458 344,901".

Claims that agree with the tables: the control total of 344,901 appears in the abstract, discussion, Table 1 and the Table 2 caption, and every instance matches. The count of 44 loci in the abstract and discussion matches the 44 rows of Table 2. The statement that 14 of the 44 loci were significant in a prior study matches the Table 2 labels H, O or C (Hyde et al., Okbay et al. and CHARGE) in 14 rows. Rows labelled S (the schizophrenia report) were excluded because the text refers to prior studies of MDD or depressive symptoms.

## Deterministic Forensic Verification

Rows run and sealed: 1 check sealed (chk-1). Other rows were run and not sealed, as listed below.

1. Table 1 cohort counts. The seven case counts sum to 135,458 (16,823 + 1,980 + 997 + 7,162 + 18,629 + 14,260 + 75,607), equal to the printed total. The seven control counts sum to 344,901 (25,632 + 9,536 + 6,358 + 38,307 + 17,841 + 15,480 + 231,747), equal to the printed total. These are count-only sums with no printed percentages, so they are not counted as substantive checks.
2. Abstract and Table 1 total, 135,458 cases: the abstract matches the printed total. Passes.
3. Discussion against abstract, 135,438 against 135,458 cases: the matched-mode gap is 20 cases. The tolerance is the sum of two half-units of a whole count, 1.0. The gap fails by 19. SEALED as chk-1 (claim_consistency, matched, CLAIM_CONSISTENCY_MISMATCH).
4. Table 2, all 44 rows, odds ratio, SE of log OR and printed P. For each row I computed the range of two-sided normal p values implied by the rounding of the OR (to 2 decimals, plus or minus 0.005) and the SE (to 4 decimals). All 44 printed P values fall inside their ranges. The OR precision is too coarse for a decision: rs159963 has a range of 2e-13 to 3e-7 against a printed 3.2E-08. The test is inconclusive for every row. No row was sealed. Rows nearest a threshold: chr3 rs chr3_44287760_I (printed 4.6E-08, range 9.6e-12 to 1.6e-6) and chr22 rs5758265 (printed 7.6E-09) are inside their ranges; none is outside.
5. Table 3, all 31 rows, genetic correlation (rg), SE and a column printed as "FDR". Using the raw two-sided normal test z = rg / SE with rounding bounds, 5 rows fall inside the raw range (SSGAC, ADHD, Schizophrenia, Tiredness, Subjective well-being). 26 rows print a value above the raw range, for example CHARGE (raw p 8e-14 to 2e-13, printed 3.2E-12). No printed value falls below its raw range. That pattern fits a column of FDR-adjusted values, which must be at least the raw p. The paper states an FDR threshold of 0.01 across 221 correlations but does not state the correction procedure, so the printed values cannot be reproduced deterministically. Not sealed.

Summary of rows run: 1 sealed claim check; 2 count sums; 5 claim comparisons; 44 Table 2 rows (inconclusive); 31 Table 3 rows (not sealed).

Discrepancies seen but not sealed: (a) the title says 44 risk variants, the Table 2 caption says 44 regions, and the Table 2 footnote says "each of the 47 SNPs". The footnote does not state how the 47 is counted, so the three-SNP difference cannot be resolved from the paper; not sealed. (b) The Table 2 entry "T" in the Prev column for chr3 rs chr3_44287760_I is not defined in the column legend; this is a labelling point, not a numerical one, and is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

Printed values: 135,458 cases (abstract, Table 1 total, Table 2 caption) and 135,438 cases (discussion). Derived values: the difference is 20 cases, which is 0.015 percent of 135,458. The two printed values differ by one digit in the middle position (458 against 438). Matched-mode tolerance for integer counts is 1.0, so the gap of 20 fails by 19.

Sensitivity: the paper's locus count (44) and its control total (344,901) are identical in every location and are unaffected by this difference. The case total is used as a denominator only in the text and not in the Table 2 statistics. Which of the two case totals is intended cannot be determined from the paper.

Benign alternative rerun: the only reading that could make the discussion figure correct without a discrepancy is a complete-case or excluded-subset denominator of 135,438. No printed count, footnote or sentence gives that subset, and the seven Table 1 cohort rows sum to 135,458. The rerun therefore does not clear the check.

## Falsification Checks & Alternative Explanations

The matched context is the same meta-analysis, the same control total and the same endpoint in all four locations, so the two values are comparable. Alternative explanations considered: (1) a complete-case or excluded subset, not stated and not printed; (2) a transcription difference in the discussion sentence, which the paper does not correct; (3) a different cohort version, not stated. None is supported by a printed count, so the check is sealed as a confirmed mismatch with headline impact does_not_affect_headline and severity tier2_table_arithmetic.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on one sealed claim-level check: a 20-case difference between the discussion and the abstract and tables. It does not test the association statistics, the heritability or genetic-correlation analysis, or the polygenic analyses. Table 2 could not be tested deterministically because the odds ratios are printed to two decimals. Table 3 could not be reproduced because its FDR correction procedure is not stated. Supplementary material and the LDSC inputs were not retrieved, so statements that depend on them are not tested. Figures were not used as numerical sources.
