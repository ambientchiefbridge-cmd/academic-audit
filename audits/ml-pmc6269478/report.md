# Audit Report: High throughput ANI analysis of 90K prokaryotic genomes reveals clear species boundaries.

- Work ID: `ml-pmc6269478`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-018-07641-9`
- PMCID: `PMC6269478`

## Target Work & Canonical Source Anchors

The paper introduces FastANI, an alignment-free estimator of average nucleotide identity (ANI) built on MinHash-based sequence mapping, and compares it with the BLAST-based ANIb method and with Mash. It reports accuracy on five datasets (Table 1, Table 2), runtime against ANIb (Table 3), and an analysis of pairwise ANI among about 90,000 prokaryotic genomes.

The canonical source is the PMC JATS XML, `pmc_pmc6269478`. The publisher PDF and the three supplementary files were not retrieved, so every claim that depends on a supplementary figure was left untested. Precheck listed one PubPeer thread with two comments, last dated 2022-04-25. Those comments were not retrieved, and their content is not assessed in this report.

## Audited Claims & Verbatim Quotes

Claim 1, runtime: "We observe that the runtime improvement due to FastANI varied from 50x for D3 to 4608x for D5." Table 3 prints 50x for D3 and 4608x for D5. The Table 3 caption defines the speedup as the ratio of ANIb runtime to FastANI compute runtime.

Claim 2, correlation: "Its correlation value on D4 improves from 0.681 to 0.944 if the two poor assemblies present in D4 are not taken into account." Table 2 prints 0.681 for the FastANI column, D4 row.

Claim 3, genome flow: "Prior to analysis, we removed 2262 genomes due to short N50 length (<10 Kbp)." The same paragraph gives 91,761 assemblies, and a later passage gives "the complete set of 89,499 genomes."

Claim 4, correlation pattern: "FastANI achieves >0.99 correlation with ANIb in all cases but D4." Table 2 FastANI values are 0.995, 0.999, 0.995, 0.681 and 0.998.

Claim 5, abstract: "FastANI is accurate ... and is up to three orders of magnitude faster compared to alignment-based approaches."

![Mechanism diagram](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Runtime speedups. I recomputed each Table 3 speedup as ANIb runtime divided by FastANI compute runtime: D1 16.76 s gives 782.4 (printed 782x); D2 264.8 s gives 68.56 (printed 69x); D3 1,981 s gives 50.13 (printed 50x); D4 214.5 s gives 51.52 (printed 52x); D5 14.88 s gives 4608.27 (printed 4608x). All five round to the printed values. The text's two endpoints, 50x and 4608x, were sealed as matched claim checks (chk-1 and chk-2). Rows run: 5. Rows sealed as checks: 2 (the endpoints). Table 3 has no kernel mode for a ratio of two printed runtimes, so the other three rows were reproduced by hand and not sealed.

Correlation. The text's D4 value of 0.681 matches Table 2 (chk-3). The FastANI correlations in Table 2 were not recomputed: the number of pairs and any interval are not printed, so the coefficients cannot be tested from the printed values. The claim that all FastANI correlations exceed 0.99 except D4 holds for the four printed values (0.995, 0.999, 0.995, 0.998). Rows run: 5. Rows sealed: 1.

Genome flow. 89,499 retained plus 2,262 removed equals 91,761 exactly, as printed. The kernel's flow mode accepts only people, pairs, observations, person-time, clusters or events as its unit, and genomes are not one of them, so this row was checked by hand and not sealed. Rows run: 1. Rows sealed: 0.

Derived counts in the Results. 89,499 x 89,498 ordered pairs equals 8,009,981,502, which rounds to the printed 8.01 billion. 17 million pairs in the 83 to 95% range is 0.212% of 8.01 billion, printed as 0.21%. The 99.8% figure in the abstract is consistent with 100 - 0.21 = 99.79. Precision 93.1% gives a 6.9% false-positive share, and 5.6% plus 1.3% equals 6.9%. These are arithmetic consistency checks on printed values and were not sealed as kernel checks.

Table 1. The five dataset sizes (1,675; 570; 4,271; 464; 7,897) are printed without a total, so no sum was compared with a printed value.

Total sealed checks: three (chk-1 to chk-3). The verify output lists three checks, all passing.

## Counterfactual Mechanism & Sensitivity Analysis

The speedup checks could only fail if a printed runtime, or the printed speedup, were inconsistent with the ratio. Each recomputed ratio lies within 0.5 of its printed integer; the widest gap is D4, at 51.52 against 52, a difference of 0.48. Allowing half a unit on each printed runtime, the D5 ratio lies between 4606.7 and 4609.8, which includes the printed 4608. The D3 ratio lies between 50.12 and 50.15, which includes the printed 50. Both printed speedups therefore remain consistent under rounding of the runtimes.

The genome flow is exact by hand: all three values are integer counts, so no rounding bound applies. A printed total of 91,761 with the same removal count would require the retained count to be 89,499, as printed.

The 0.681 match depends only on the printed three-decimal value. A value of 0.6805 to 0.6815 would still round to 0.681 in both places.

## Falsification Checks & Alternative Explanations

Different speedup denominator. The Table 3 caption states the denominator as FastANI compute time. If the denominator were the indexing-plus-compute total, D5 would be 68,571 / (2,784 + 14.88) = 24.5, which does not match the printed 4608x. The printed definition is therefore the one that reproduces the table.

Different correlation sample. The text's 0.681 is attributed to D4 with all assemblies included. The text separately gives 0.944 for D4 after excluding two assemblies, which is not printed in Table 2 and was not compared. The 0.681 match does not depend on that exclusion.

Parallel timings. The text gives compute-phase times of 2, 8, 46, 6 and 1 s for D1 to D5 on 80 processes. These come from a figure and are not printed as values, so they were not checked against Table 3.

Abstract wording. The abstract says "up to three orders of magnitude". The top printed speedup, 4608x, is about 3.7 orders of magnitude. This is approximate wording rather than a printed number, so no check was sealed.

## Limitations & Scope of Verdict

The verdict covers the JATS XML text and the three tables as printed there. The publisher PDF and the supplementary figures were not retrieved, so claims that depend on them (replicate query sets, draft completeness, subsampling, taxonomy) are untested. Table 2 correlations cannot be recomputed without the number of pairs. The PubPeer comments were not retrieved. The verdict is REPRODUCED_CLEAN for the three sealed checks, with the limits described above.
