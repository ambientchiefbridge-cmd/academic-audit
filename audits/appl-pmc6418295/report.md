# Audit Report: A reference-grade wild soybean genome.

- Work ID: `appl-pmc6418295`
- Track: `applied-econ`
- DOI: `10.1038/s41467-019-09142-9`
- PMCID: `PMC6418295`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is the reference genome paper for the wild soybean accession W05, published in Nature communications in 2019. It reports a final assembled genome of 1013.2 Mb with a contig N50 of 3.3 Mb, 1118 scaffolds (20 superscaffolds and 1098 unplaced contigs), and 89,477 protein-coding transcripts for 55,539 gene loci. The canonical source is the PMC full-text JATS XML, `pmc_pmc6418295` (`jats_xml`), with its digest recorded in the source snapshot. Eleven supplementary items are referenced; none is in the cached full text, and none was retrieved.

## Audited Claims & Verbatim Quotes

Three groups of printed percentages were audited against their stated denominators.

1. Transcripts with functional domains. The Results text states "82,567 transcripts (92.3%) encode proteins that contain predicted functional domains", and the same paragraph gives "89,477 protein-coding transcripts were annotated for 55,539 gene loci". Check `chk-transcript-function-assigned-pct` covers this cell.
2. Transcripts with UTRs. The Results text states "69,455 transcripts (77.6%) having 5′-untranslated region (UTR) and 71,271 transcripts (79.7%) having 3′-UTR". Check `chk-transcript-utr-pct` covers these two cells.
3. Repeats and non-coding RNA. Table 1 gives repeat and non-coding RNA lengths in Mb with percentages, and the Results state "546.4 Mb of repeat elements (53.9% of the total assembled W05 genome)". The 1013.2 Mb total is printed in Table 1 ("Scaffolds 1013.2") and in the text. These rows were recomputed but not sealed (see below).

## Deterministic Forensic Verification

Sealed checks: 2, both contingency checks with the verdict REPRODUCED_CLEAN. Together they cover 3 printed percentages (92.3%, 77.6% and 79.7%) against the printed total of 89,477 transcripts. Both use whole-number counts, so no rounding tolerance is involved. Derived values: 82,567 / 89,477 = 92.277; 69,455 / 89,477 = 77.623; 71,271 / 89,477 = 79.653. The 79.653 value lies 0.003 points above its rounding threshold of 79.65; it rounds to the printed 79.7.

Not sealed: 23 printed repeat and non-coding RNA percentages (Table 1). Each was recomputed by script against the printed total of 1013.2 Mb, and each reproduces at its exact value. The contingency check accepts whole-number counts only, and the printed Mb values carry one decimal, while bindings cannot convert units. These rows are listed here so that they are not counted toward the verdict.

Repeat rows (length in Mb over 1013.2 Mb, percentage to one decimal; bounds vary each length and the total by half a unit of its printed precision, derived):

- Class I retroelements: printed 35.5 %; exact 35.4915 % (derived); bounds 35.4848 % to 35.4982 % (derived); reproduced at both ends of the rounding bounds.
- SINEs: printed 0.1 %; exact 0.1086 % (derived); bounds 0.1036 % to 0.1135 % (derived); reproduced at both ends of the rounding bounds.
- LINEs: printed 1.3 %; exact 1.3127 % (derived); bounds 1.3077 % to 1.3177 % (derived); reproduced at both ends of the rounding bounds.
- LTR elements: printed 34.1 %; exact 34.0703 % (derived); bounds 34.0637 % to 34.0769 % (derived); reproduced at both ends of the rounding bounds.
- Ty1/Copia: printed 9.2 %; exact 9.2282 % (derived); bounds 9.2228 % to 9.2336 % (derived); reproduced at both ends of the rounding bounds.
- Ty3/gypsy: printed 24.5 %; exact 24.4769 % (derived); bounds 24.4708 % to 24.4830 % (derived); reproduced at both ends of the rounding bounds.
- LTR others: printed 0.4 %; exact 0.3750 % (derived); bounds 0.3701 % to 0.3800 % (derived); reproduced at both ends of the rounding bounds.
- Class II DNA transposons: printed 7.4 %; exact 7.3826 % (derived); bounds 7.3773 % to 7.3878 % (derived); reproduced at both ends of the rounding bounds.
- CMC-EnSpm: printed 2.9 %; exact 2.9313 % (derived); bounds 2.9262 % to 2.9364 % (derived); reproduced at both ends of the rounding bounds.
- MULE: printed 2.8 %; exact 2.7537 % (derived); bounds 2.7486 % to 2.7587 % (derived); rounding-sensitive: the bounds straddle the printed value.
- TcMar: printed 0.1 %; exact 0.0790 % (derived); bounds 0.0740 % to 0.0839 % (derived); reproduced at both ends of the rounding bounds.
- hAT: printed 0.9 %; exact 0.8587 % (derived); bounds 0.8537 % to 0.8636 % (derived); reproduced at both ends of the rounding bounds.
- Helitron: printed 0.4 %; exact 0.4145 % (derived); bounds 0.4096 % to 0.4195 % (derived); reproduced at both ends of the rounding bounds.
- Class II others: printed 0.3 %; exact 0.3454 % (derived); bounds 0.3405 % to 0.3504 % (derived); rounding-sensitive: the bounds straddle the printed value.
- Satellites: printed 0.5 %; exact 0.4836 % (derived); bounds 0.4787 % to 0.4886 % (derived); reproduced at both ends of the rounding bounds.
- Simple repeats: printed 4.4 %; exact 4.3525 % (derived); bounds 4.3474 % to 4.3577 % (derived); rounding-sensitive: the bounds straddle the printed value.
- Low complexity: printed 0.3 %; exact 0.3060 % (derived); bounds 0.3010 % to 0.3109 % (derived); reproduced at both ends of the rounding bounds.
- Unknown: printed 5.9 %; exact 5.9021 % (derived); bounds 5.8969 % to 5.9073 % (derived); reproduced at both ends of the rounding bounds.
- Total transposable elements: printed 53.9 %; exact 53.9281 % (derived); bounds 53.9206 % to 53.9357 % (derived); reproduced at both ends of the rounding bounds.

Non-coding RNA rows (to three decimals; bounds vary each length by half a unit at three decimals and the total by half a unit at one decimal, derived):

- miRNA: printed 0.004 %; exact 0.00355 % (derived); bounds 0.00350 % to 0.00360 % (derived); reproduced at both ends of the rounding bounds.
- snRNA: printed 0.021 %; exact 0.02132 % (derived); bounds 0.02127 % to 0.02137 % (derived); reproduced at both ends of the rounding bounds.
- rRNA: printed 0.003 %; exact 0.00316 % (derived); bounds 0.00311 % to 0.00321 % (derived); reproduced at both ends of the rounding bounds.
- tRNA: printed 0.007 %; exact 0.00661 % (derived); bounds 0.00656 % to 0.00666 % (derived); reproduced at both ends of the rounding bounds.

Rounding sensitivity: MULE, Class II others and simple repeats each reproduce at the exact printed lengths, but their bounds straddle the printed rounding threshold. For those three rows the printed value is reproduced at the stated values and not at every value the printed rounding allows. This is reported as rounding sensitivity, not as a discrepancy.

Count and length sums. Class I repeats (359.6 Mb) equal SINEs + LINEs + LTR elements exactly. The LTR components sum to 345.3 against the printed 345.2, and the six components of total repeats sum to 546.3 against the printed 546.4. Both differences are within the rounding of the printed values. The scaffold count 1118 equals 20 superscaffolds plus 1098 unplaced contigs, as stated in the text. Derived anchored fraction: (1013.2 - 43.6) / 1013.2 = 95.70%, matching the printed 95.7%.

No discrepancy was found, so no finding is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed percentages reproduce at their exact values. The repeat rows reproduce at their exact values as well, with the rounding sensitivity described above. The choice of denominator matters: over the 988.6 Mb contig total instead of the 1013.2 Mb assembly, the total repeat share would be 55.3% (derived: 546.4 / 988.6 = 55.27%), against the printed 53.9%. The text states the 1013.2 Mb denominator, and that is the basis checked here.

## Falsification Checks & Alternative Explanations

- Alternative denominator for the transcript shares: no other total is printed or stated. Both transcript checks use the 89,477 printed total, and both reproduce on that basis.
- Alternative denominator for repeat shares: the contig total of 988.6 Mb would give 55.3% for total repeats, which does not match the printed 53.9%. The text names the 1013.2 Mb assembly as the basis, so that alternative is not the stated basis.
- Rounding alternatives: the three rounding-sensitive repeat rows are reported above. None is a discrepancy, because each reproduces at its exact value.
- Count-only and length-only sums were not sealed, and they were not counted toward the verdict.

## Limitations & Scope of Verdict

This audit covers only the printed values in the cached full text and Tables 1 and 2 of the article. Assembly metrics such as N50 and N90, contig and scaffold counts, BUSCO completeness, the IsoSeq mapping rate, and the sequence-level accuracy claims depend on sequence files and supplementary tables that were not retrieved, so they were not recomputed. Table 2 is qualitative. The 23 repeat and non-coding RNA percentages were recomputed but not sealed, so the verdict rests on the two transcript checks. The verdict covers the arithmetic consistency of these printed percentages against their stated denominators. It does not evaluate assembly quality, gene-model accuracy, or the biological interpretations in the Results.
