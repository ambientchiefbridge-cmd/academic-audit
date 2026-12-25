# Audit Report: Targeted nanopore sequencing by real-time mapping of raw electrical signal with UNCALLED

- Work ID: `ml-pmc8567335`
- Track: `ml-compbio`
- DOI: `10.1038/s41587-020-0731-9`
- PMCID: `PMC8567335`
- Journal: Nature biotechnology (2021)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC8567335, recorded in the source snapshot. The paper describes UNCALLED, a tool that maps raw nanopore signal to a reference in real time, and evaluates it on enrichment of 148 hereditary-cancer genes. The variant-calling evaluation is reported in Table 1. Table 1a gives precision, recall and F1 for SNPs and indels from Clair calls against a truth set, for a 5x control run, a 29.6x UNCALLED-enriched run and a 51.1x ONT whole-genome run. Table 1b gives structural-variant (SV) counts of at least 50 bp, split into insertions and deletions with length statistics, for the UNCALLED, ONT WGS, PacBio HiFi (30x) and Illumina (50x) datasets, under confident, matching and concordant definitions. Precheck found one supplement (Supplementary Table S6), which is not in the cached full text, and no retraction notices.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1a precision, recall and F1 values, the Table 1b count totals, and the Results statements built on them. The methods sentence used as the falsification quote reads: "We used the vcfeval command in rtg-tools 25 to compute precision, recall, and F1 scores." The Table 1b concordant row for the ONT WGS block reads "Concordant UNCALLED 53 37 197.9 177.2 964 17 -206.0 204.1 -889". The Illumina rows print totals of 22 (13 insertions, 7 deletions) and 25 (14 insertions, 9 deletions). The table footnote reads: "Two Illumina high-confidence SVs were inversions, so were not counted among insertions or deletions." It adds that they were not supported by any long reads. The Results text states: "Four high-confidence Illumina SVs had no support from any long-read technology (two deletions, two inversions)".

## Deterministic Forensic Verification

Nine checks were sealed. Six are F1 algebra checks, one per Table 1a row, with printed precision, recall and F1 taken as printed. The kernel tolerance for F1 is an absolute 0.008, which is coarser than the printed three-decimal values, so I also computed the exact rounding bounds by hand from half-unit rounding of the printed precision and recall. Derived F1 values and bounds: SNP Control 0.4061 (0.4056 to 0.4066) against printed 0.406; SNP UNCALLED 0.9514 (0.9509 to 0.9519) against 0.951; SNP ONT WGS 0.9578 (0.9573 to 0.9583) against 0.958; Indel Control 0.2885 (0.2879 to 0.2890) against 0.288; Indel UNCALLED 0.7658 (0.7653 to 0.7663) against 0.766; Indel ONT WGS 0.7613 (0.7608 to 0.7618) against 0.761. All six printed values sit inside their bounds.

The other three are flow checks on Table 1b count rows, and all three fail. In the ONT WGS concordant row the printed insertions (37) and deletions (17) sum to 54 against a printed total of 53. In the Illumina matching row 13 + 7 = 20 against 22. In the Illumina concordant row 14 + 9 = 23 against 25. All three are sealed at tier 2 (table arithmetic).

All ten Table 1b count rows were added by hand. Six long-read rows sum exactly: UNCALLED confident (36 + 14 = 50), ONT WGS confident (35 + 15 = 50), ONT WGS matching (34 + 13 = 47), HiFi confident (37 + 16 = 53), HiFi matching (34 + 14 = 48) and HiFi concordant (39 + 16 = 55). The Illumina confident row (13 + 10 = 23 against 25) carries an asterisk, and its footnote explains the difference as two inversions. The remaining three rows are the sealed discrepancies. The rows that sum are count-only and are not sealed as passing checks.

Text statements were compared with the table by hand. The text gives 56 high-confidence SVs between all long-read technologies, split as 39 insertions and 17 deletions, and 39 + 17 = 56. This is the combined set across three datasets, so it is not expected to equal a single row. The text's SURVIVOR F1 values also reproduce as twice the matches divided by the sum of the two confident sets: 94/100 = 0.940 for ONT WGS (printed 0.94) and 96/103 = 0.932 for PacBio (printed 0.93). The statement that short reads identified 45% of the long-read SVs matches 25/56 = 44.6%. With the 23 variants listed in the concordant row it would be 41.1%.

Four repeat-annotation percentages were also recomputed. 22/39 = 56.4%, 7/17 = 41.2% and 5/17 = 29.4% agree with the printed 56%, 41% and 29%. The printed 16% for nine Alu insertions equals 9/56 = 16.1%, while 9/39 is 23.1%. The denominator is not stated, so this is recorded as inconclusive. The control coverage is printed as 5.3x in the introduction and 5.4x in the Results, a gap inside the two half-unit rounding tolerance of 0.1.

Rows run: six F1 rows and ten count rows. Rows sealed: nine (six F1 rows and three count rows). Rows that miss: the ONT WGS concordant row and the Illumina matching and concordant rows. Row near a threshold: Indel Control F1 (computed 0.28847 against printed 0.288, difference 0.00047) lies close to the rounding edge but inside it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The F1 checks recompute the harmonic mean from printed precision and recall. The printed values are precision, recall and F1, and the F1 values are derived. Because the printed precision and recall are rounded to one decimal in percent, the exact bounds above are the appropriate tolerance; the kernel's 0.008 tolerance is wider and would not detect an F1 error of up to 0.008.

For the ONT WGS row, the printed total of 53 can be reproduced by changing one count: insertions 36 (36 + 17 = 53) or deletions 16 (37 + 16 = 53). A printed total of 54 would also close it. An unlisted category would raise the sum further, so it cannot close the gap.

For the two Illumina rows, adding the two footnoted inversions gives exactly 22 and 25. That closes the arithmetic, but these rows count Illumina variants supported by UNCALLED, a long-read method, and the paper states that the two inversions had no long-read support. Totals of 20 and 23 would agree with both the parts and the footnote.

No F1 value is sensitive to rounding: the largest gap between the printed F1 and the exact value is 0.00047, against a half-unit bound of 0.0005 on F1 itself. Precision and recall comparisons in the text are compared with the printed values. The text's statement that the control run has less than half the UNCALLED precision, recall and F1 holds in all six comparisons (three metrics for SNPs and three for indels): for example, SNP precision 41.9% against 92.8%, and indel F1 0.288 against 0.766, where half of 0.766 is 0.383.

## Falsification Checks & Alternative Explanations

The ONT WGS row was rerun under an added category and an excluded category. The first raises the sum and widens the gap. The second would require variants listed as insertions or deletions to be left out of the total, which the paper does not describe. The Illumina rows were rerun with the two inversions included. The sums then match, but the rows conflict with the footnote and with the Results text. The asterisk is printed only on the confident row. The paper does not show which cells are wrong, so the findings are reported as arithmetic inconsistencies only.

For the F1 rows, the Methods sentence states that vcfeval produced precision, recall and F1, so the printed F1 is expected to be their harmonic mean. Each printed F1 lies inside the rounding bounds of that harmonic mean, which is the only test the rows can support from printed values.

Supplementary Table S6, which lists the unsupported Illumina variants, was not available, so the assignment of the two inversions was checked against the main text and footnote only.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED because three Table 1b rows do not match their printed totals. The F1 rows reproduce. The verdict does not assess the Clair calling pipeline, the truth set construction, the sequencing protocol, the enrichment efficiency or the SV-caller parameters, none of which are recomputable from printed values. No count was rederived from sequencing data. The discrepancies do not affect the headline claims: the 56-variant set is counted separately, and 56 remains more than twice the Illumina count whether that count is 23 or 25.
