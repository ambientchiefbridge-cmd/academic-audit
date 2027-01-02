# Audit Report: Alteration of the microRNA network during the progression of Alzheimer's disease

- Work ID: `alzh-pmc3799583`
- Track: `alzheimers-neuro`
- DOI: `10.1002/emmm.201201974`
- PMCID: `PMC3799583`
- Journal: EMBO Molecular Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc3799583` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3799583&retmode=xml` (SHA-256: `de4ad5a04e1dab967dcedfdcd0033176626c689577c2e6c3073c51f6233a750c`)

The target is a 2013 study of microRNA expression in post-mortem brain tissue from late-onset Alzheimer's disease (LOAD) cases. It profiles a hippocampus cohort (41 LOAD cases and 23 controls, 64 samples) and a prefrontal cortex cohort (49 samples across Braak stages 0 to VI), and it validates miR-132-3p in further samples by real-time PCR and next-generation sequencing. The front matter prints receipt, acceptance and publication dates in 2012 and 2013. The automated pre-screen found four tables, eight figures, no retraction or correction notices and one count-percentage lead. Supporting Information (Tables S1 to S9 and Figures S1 to S6) was not downloaded. The GEO accession for the sequencing data is printed in the paper and was not retrieved.

## Audited Claims & Verbatim Quotes

The Discussion states: "We estimate the number of such co-regulation events mediated by miR-132-3p and the FOXs to be up to 311 out of 407 (81.3%) predicted targets". The results give the denominator directly: "The TargetScan algorithm version 6.2 predicts 407 miR-132-3p targets". This statement is sealed as the one finding.

The three main tables were checked against their own columns. Table 1 (hippocampus, 35 rows) and Table 3 (sequencing, 85 rows) print control and LOAD counts, a fold change and a log2 fold change. Table 2 (prefrontal cortex, 41 rows) prints Braak-stage means and a cluster label. The text states "35 (5.5%) of 641 tested miRNAs", "41 (6.4%) of 641", "20 miRNAs were downregulated and 15 were upregulated", "50 and 35" for the sequencing result and cluster sizes "eight", "eleven", "ten" and "twelve". The text also states the sensitivity of the hippocampus classifier as 90% and its specificity as 100%.

Two text-against-figure sample-count statements were examined but not sealed. The Results state "the white matter of eight control subjects was compared to that of six MS samples", and the Methods state "the active and chronic lesions of six MS patients and the white matter of normal appearance of eight control subjects". The Figure 3D legend states "the active (MS.AL) and chronic (MS.CL) lesions of eight MS patients and the white matter of six controls (CT)". The counts in the text and legend are printed as words, which the matched-count kernel cannot bind, so they are reported here as unsealed.

## Deterministic Forensic Verification

Rows run after the final seal: 35 fold-change rows in Table 1 and 85 in Table 3 (120 rows) were recomputed from the printed counts with rounding bounds, and all 120 reproduce. All 35 log2 values in Table 1 and all 85 in Table 3 lie within the bounds implied by the printed fold changes and counts. Category counts were recomputed: 20 down and 15 up in Table 1 (35 rows), 50 down and 35 up in Table 3 (85 rows), and cluster sizes 8, 11, 10 and 12 in Table 2 (41 rows). These match the text. Percentage checks: 35/641 = 5.46% (printed 5.5%), 41/641 = 6.40% (printed 6.4%), 28/31 = 90.3% (printed 90%), 13/13 = 100%, 311/407 = 76.4% (printed 81.3%, sealed). Sums: 35 + 41 - 10 = 66 unique alterations, matching the text; 50 + 35 = 85; 8 + 11 + 10 + 12 = 41; 10 + 10 + 31 + 13 = 64.

Sealed checks: 1 (`contingency`, percentage arithmetic). Counted after the final seal: 1 check sealed, 1 contingency row run.

The contingency check with the one-row table [[311]] and the printed denominator 407 returned CONTINGENCY_MARGIN_IMPOSSIBILITY. The kernel reported that no whole-number denominator gives 81.3% from a count of 311 at one decimal. The one-digit change that reproduces the printed percentage is 331 for 311, and 331/407 = 81.33%.

Rows not sealed, with reasons: (1) Table 1 and Table 3 padj values. The printed padj values imply a Benjamini-Hochberg family of about 248 tests for the hippocampus data (implied m from the smallest rows: 247.2, 247.9, 248.0), about 309 for the prefrontal cortex data, and about 839 for the sequencing data. The text says 641 miRNAs were tested in the first two datasets and 839 of 2,038 were called present in the sequencing data. The stated mean-count filter before testing would reduce the family, but the post-filter count is not printed. Because the family size is not stated, the kernel cannot determine the correct denominator, and the result is not deterministic. Under a family of 641, the top padj values would be about 2.6 times larger, which is why this point is flagged. (2) Figure 4C legend ratios of 4.02, 3.68, 3.22 and 3.61 times lower, against ratios of printed group counts of 4.30, 3.88, 3.44 and 3.86. The legend does not state its estimator, so the difference is not sealed. (3) The MS sample counts printed as words (six, eight). Checks with words cannot be bound, so each is listed as unsealed. (4) Discussion sentence "123 cases compared to 57 for the four previous reports", which cannot be reconstructed from the cohort sizes printed in the article.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed percentage would reproduce if the count were 331 instead of 311, which is a one-digit change in the middle position. The printed denominator 407 is also stated in the results as the TargetScan prediction count, so the denominator itself is not in question. With the denominator fixed at 407, the count that the printed 81.3% requires lies between 330.7 and 331.1 (derived from 81.25% to 81.35%), so only 331 fits. With the count fixed at 311, the printed percentage would require a denominator between 382.3 and 382.8 (derived), which no whole number meets.

The estimate does not affect the headline result, which is lower miR-132-3p in Alzheimer's disease brain tissue. The Discussion uses the estimate to quantify that FOX family motifs are shared with miR-132-3p targets. Whether the correct count is 311 or 331, the estimate remains a large share of the 407 predicted targets, so the qualitative statement would not change, but the printed share would.

For the Table 1 and Table 3 fold changes, the sensitivity is small. Rows with very small counts show the widest rounding intervals. For example, miR-455-5p (14 and 40, printed fold change 2.95) has a ratio rounding interval from 2.72 to 3.00 that contains the printed value.

## Falsification Checks & Alternative Explanations

For the sealed 311/407 statement, the required contingency falsification fields were completed. The table-footnote check found no alternative count or denominator in Tables 1 to 4. The sentence cites Supporting Information Fig S6, which was not downloaded. No missing-data statement is attached to the estimate. The sentence itself uses "up to", which could be read as a ceiling. A ceiling reading does not change the arithmetic, because the printed percentage is still a ratio of 311 and 407 and does not match that ratio. The denominator could be a different prediction set, but the results state that 407 is the TargetScan count and the Discussion uses the same sentence for it. Among whole-number counts from 0 to 407, only 331 reproduces the printed percentage at one decimal.

For the fold changes, the alternative explanation is rounding of the integer normalized counts, which the bounds tests already include. For the padj values, the alternative explanation is a filtered family of about 248 (hippocampus) or 309 (prefrontal cortex) tests, which is consistent with the printed values and a mean-count filter that the paper describes. This explanation is not confirmed, so the padj values are listed as unsealed rather than counted as clean.

The MS statements are unsealed because the counts are printed as words. Methods and Results agree with each other (six MS, eight controls), and only the Figure 3D legend differs. The discrepancy is therefore isolated to one legend and could be a legend error or a different sample set. Neither reading can be tested by the kernel until the counts are printed as digits.

The SVM sensitivity of 90% and specificity of 100% were recomputed from the printed sample counts. The sensitivity is 28 of 31 (90.3%), and the specificity is 13 of 13 (100%). Both match. No p value for the classifier is printed.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Discussion estimate and the recomputable counts and percentages in the main text. It does not cover the supplementary tables and figures, the raw sequencing data (GEO accession printed but not retrieved), the real-time PCR fold changes (not printed as counts), the luciferase assay percentages, the p values reported only in text (Wilcoxon, paired t-test, Welch t-test and ANCOVA, none of which print a test statistic), or the in situ hybridization cell counts. The finding is one arithmetic inconsistency in a Discussion estimate. It does not show that the miR-132-3p result is wrong, and the sealed check does not test the primary differential expression results, which depend on a multiple-testing family that the paper does not state.
