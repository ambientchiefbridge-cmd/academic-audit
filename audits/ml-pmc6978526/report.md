# Audit Report: Dissecting transcriptomic signatures of neuronal differentiation and maturation using iPSCs.

- Work ID: `ml-pmc6978526`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-019-14266-z`
- PMCID: `PMC6978526`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6978526` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6978526&retmode=xml`

The target is a 2020 transcriptomics study of human iPSC-derived cortical differentiation. It profiles stranded total RNA-seq across nine time points from five donors, describes feature-level differential expression, a coculture effect with rat astrocytes, and an RNA-fraction deconvolution model. The source audited is the JATS XML retrieved from PubMed Central. The publisher PDF was not retrieved. The cached source contains one table (Table 1, the sample breakdown), six figures that are not machine-readable in the cache, and references to supplementary tables and figures, none of which are present in the cache.

## Audited Claims & Verbatim Quotes

The claims checked are the Results statements that give a count together with a percentage of the expressed gene set. Two sentences were audited, both from the feature-level expression section:

- "The majority of expressed genes changed in expression (false discovery rate (FDR) < 0.01) across differentiation and maturation (20,220 genes, 79.4%)"
- "differentiation (condition) explains much more variability in expression than donor/genome or sub-clonal line for the majority of expressed genes (19,475 genes, 76.4%, Fig. 3a)"

The Methods describe the denominator: "The analysis was performed on 25,466 expressed genes (cutoff mean RPKM > 0.1) from 106 samples across all time points." Table 1 prints the sample breakdown, with column totals of 54, 12, 9, 31, 18, 4 and 3.

## Deterministic Forensic Verification

The bundle holds two contingency checks. One fails and is sealed as FINDING_CONFIRMED. One passes and is sealed as REPRODUCED_CLEAN. Both were run through the contingency kernel with the denominator 25,466 taken from the Methods.

- 19,475 of 25,466 expressed genes: the exact share is 76.475%, which rounds to 76.5%. The printed value is 76.4%. The kernel returns CONTINGENCY_MARGIN_IMPOSSIBILITY, with an exact value of 76.475 against a reported 76.4 at one decimal.
- 20,220 of 25,466 expressed genes: the exact share is 79.400%, matching the printed 79.4%. The kernel returns REPRODUCED_CLEAN.

Table 1 was checked for arithmetic. The donor rows sum to each printed column total, and the column totals sum to 131. The 106 time-course samples equal the first four columns (54 + 12 + 9 + 31), which matches the Results text. These count-only sums agree and are recorded as explained, not as substantive checks.

Printed statistics that the audit could not recompute are recorded as untested: the exon, junction and transcript percentages, which lack printed denominators; the p values from linear and nested ANOVA models, which lack test statistics and degrees of freedom; and the alignment means and standard deviations, which lack per-sample values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The failing value is a rounding mismatch of 0.075 percentage points, which is larger than the half-unit tolerance of 0.05 at one decimal. The passing value sits exactly at its printed figure. If the authors had used 76.5%, the sentence would reproduce. The gap is small and does not change the direction of the claim. Approximately three in four expressed genes show the differentiation effect under either figure.

The sample count does not reconcile in the same way. The text reports 165 RNA-seq samples, then excludes six samples from one slower line and five for identity mismatches. Table 1 totals 131 across all columns. Technical and replicate samples are described in the text but not broken out in the table, so the gap of 23 to 34 samples depends on a breakdown that is not printed. The 106 time-course samples used for the gene analysis do match Table 1, so the analysed set is consistent even though the total is not.

## Falsification Checks & Alternative Explanations

The first alternative is that the denominator is something other than 25,466. The Methods name 25,466 expressed genes as the analysed set, and the 20,220 genes at 79.4% reproduce against the same denominator. That second match supports the reading that both percentages use the same set. A different denominator would have to reproduce 79.4% and give 76.4% for the other count at the same time, which the printed values do not allow.

The second alternative is that 19,475 uses a different set of genes from the one in the Methods. The sentence frames the count as a share of the majority of expressed genes, so the same set is the natural reading. No footnote or figure legend gives another denominator.

The third alternative is a typographical error in the count. The kernel tested the printed count against the printed denominator and did not test the count against other tables. No other table in the source gives 19,475, so the check cannot confirm the count itself. It confirms only the arithmetic between the count, the denominator and the percentage.

A fourth possibility is truncation rather than rounding. Truncating 76.475 to one decimal gives 76.4, which would match the printed value. The audit does not assume a rounding convention; it reports that the printed value is below the exact value by more than the half-unit tolerance. The conclusion does not depend on the convention.

## Limitations & Scope of Verdict

The verdict covers the printed text, Table 1 and the Methods in the cached JATS source. Figures 2, 3, 5 and 6 and the supplementary materials were not available in machine-readable form, so no figure value is tested. The audit does not refit the transcriptomic models, recompute the deconvolution, or rerun the differential expression analysis. Each check tests only internal consistency: whether the printed count, denominator and percentage agree, and whether the printed sample breakdown adds up. A failing check is a non-reproduction of a printed value. It does not establish which value the authors intended, or that the underlying data are wrong. The one sealed finding is a rounding-level mismatch. It does not affect the headline conclusion that the differentiation and maturation signatures are widespread.
