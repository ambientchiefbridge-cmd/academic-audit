# Audit Report: The impact of species-wide gene expression variation on Caenorhabditis elegans complex traits.

- Work ID: `ml-pmc9203580`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-022-31208-4`
- PMCID: `PMC9203580`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record `pmc_pmc9203580` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9203580&retmode=xml` with SHA-256 `96dbe4ca6152406c0e6843074f57574d0b08d55db402e9d2489c4de4eb69082d`. The cached editorial metadata lists received 2022-02-09, accepted 2022-06-08, and published 2022-06-16. The study reports gene expression for 25,849 transcripts of 16,094 genes in 207 wild C. elegans strains, followed by genome-wide association mapping that the paper reports as 6,545 eQTL. The paper contains one main-text table (Table 1) with counts and printed percentages. The audit scope in this report is limited to that table. The figures and the supplementary files were not used as inputs to any check.

## Audited Claims & Verbatim Quotes

Table 1 is the only tabular source. Its caption and first cells, as extracted by `desk.py quote`, read: "Table 1 The distribution of eQTL and SNVs. Domain eQTL Local eQTL Distant eQTL Genome Transcripts SNVs Tip 388 (5.93%) 224 (7.03%) 164". Its total row reads: "Total 6545 3185 3360 100.29 Mb 25,849 20,991".

The Results text states "In total, we detected 6545 significant eQTL associated with variation in expression of 5291 transcripts from 4520 genes." The eQTL classification in the Methods reads: "Local eQTL were classified if the QTL was within a 2 Mb region surrounding the transcript (+/-1 Mb from the transcript start site). All other QTL were classified" (as distant).

The audited claims are the column and row totals of Table 1, the printed percentages in the eQTL, transcript, and SNV columns, and the transcript and marker denominators stated in the Methods.

## Deterministic Forensic Verification

Three `REPRODUCED_CLEAN` checks were sealed. All counts are printed values from Table 1. The percentages are printed values. Every value labelled derived was computed in Python from the printed counts.

- chk-1 (`contingency`): the eight local and distant cells, with printed column totals 3185 and 3360 and printed row totals 388, 3966, 2183, and 8. The derived column totals are 3185 and 3360, and the derived grand total is 6545, matching the printed values. The eight printed column percentages reproduce at two decimals.
- chk-2 (`supplement_conservation`, `denominator_conservation`): the four genomic-domain transcript counts 1712, 9503, 14622, and 12 against the printed transcript denominator 25,849. The derived sum is 25,849.
- chk-3 (`supplement_conservation`, `denominator_conservation`): the four domain SNV counts 1628, 12883, 6429, and 51 against the printed SNV denominator 20,991. The derived sum is 20,991, and the Methods text reports 20,991 markers after pruning.

Derived percentages for the remaining printed cells (derived value, then printed value, at two decimals): total eQTL column 5.9282 vs 5.93, 60.5959 vs 60.60, 33.3537 vs 33.35, 0.1222 vs 0.12; transcript column 6.6231 vs 6.62, 36.7635 vs 36.76, 56.5670 vs 56.57, 0.0464 vs 0.05; SNV column 7.7557 vs 7.76, 61.3739 vs 61.37, 30.6274 vs 30.63, 0.2430 vs 0.24. The rounding bound for each two-decimal percentage is plus or minus 0.005. Every derived value lies within that bound. The largest absolute difference is 0.0041 (total column, 60.60).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A change of one count in any local or distant cell would break the printed column total, so the reconciliation is sensitive to single-cell edits. A printed percentage is flagged only when the derived and printed values differ by more than 2 x 0.005 = 0.01 percentage points. No printed percentage in Table 1 meets that threshold. The genomic-domain Mb column sums to 100.28 from the four printed values (7.37, 45.89, 47.01, 0.01), against a printed total of 100.29. Each printed Mb value is rounded to 0.01, so the sum of four rounded values carries a bound of plus or minus 0.02. The printed total lies within that bound, and no flag is raised. No counterfactual value is needed to reproduce a printed figure, because every checked total reproduces as printed.

## Falsification Checks & Alternative Explanations

Each sealed check cites a Methods passage as its `methods_quote`. For chk-1 the quote is the local and distant classification rule. For chk-2 it is the transcript denominator ("we collected reliable expression abundance for 25,849 transcripts of 16,094 genes"). For chk-3 it is the marker pruning step ("prune the genotypes to 20,991 markers").

Alternative explanations were considered. The local and distant columns could be read as transcript counts rather than eQTL counts, since the text says "We identified local eQTL for 3185 transcripts from 2655 genes". This reading does not change any reconciliation, because the same numbers sum to the printed eQTL total of 6545. The text wording is noted under discrepancies below.

Discrepancies seen but not counted as findings:

- The text calls 3185 "transcripts" for local eQTL and 3360 "distant eQTL" for 2553 transcripts. Table 1 places 3185 and 3360 under eQTL column headers. This is a wording mismatch between unit labels only. It is not a numeric mismatch.
- The Mb column sums to 100.28 against a printed total of 100.29. The difference of 0.01 Mb is inside the rounding bound described above.
- The Fisher's exact test values in the Results (for essential and nonessential gene classes, odds ratios 1.18 and 0.75, p = 0.001) cannot be recomputed. The main text does not print the 2x2 counts, and the supplementary data were not in the cache.
- The Bonferroni-corrected enrichment p values in the Results cannot be recomputed for the same reason.

## Limitations & Scope of Verdict

The verdict covers only the printed Table 1 counts and percentages, and the transcript and marker denominators stated in the Methods. The verdict does not evaluate the genome-wide association pipeline, the permutation thresholds, the heritability estimates, the linkage disequilibrium values, the hotspot clustering, the fine-mapping results, or the Fisher's exact enrichment tests. The raw expression and genotype data were not used. Supplementary Data 1 through 4 were not used. Because the sealed checks are count reconciliations, they test internal arithmetic consistency of Table 1 and do not test whether the underlying analysis is correct.
