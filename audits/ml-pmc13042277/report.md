# Audit report: ml-pmc13042277

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The audited work is "Chromosome-scale genome assembly and annotation of the two-spotted cricket Gryllus bimaculatus (Orthoptera: Gryllidae)", published in G3 (Bethesda) in 2026 (DOI 10.1093/g3journal/jkag036; PMC13042277). The canonical source is the PMC JATS XML full text, retrieved on 2026-12-27 (source identifier pmc_pmc13042277). The paper prints eight tables (Tables 1 to 8) and two figures. Supplementary material was not retrieved. Figure images were not read for values, so every number below is either printed in the text or tables, or was derived from them.

## Audited Claims & Verbatim Quotes

The paper reports a genome assembly with a scaffold N50 of 107,386,002 bp, 15 chromosome-level pseudomolecules, a total size of 1,622,898,960 bp, and BUSCO completeness of 98.1 percent for the assembly and 95.7 percent for the annotated gene set. The main quoted claims are the following.

"We anchored 94.45% of the assembly into 15 pseudomolecules, consistent with the known karyotype (n = 15)." This sentence matches the printed total in Table 4 (1,532,776,623 bp).

The repeat classification in Table 5 prints a retroelement subtotal of 226,335,103 bp, an interspersed-repeat subtotal of 691,705,104 bp, and a grand total of 823,137,644 bp (50.72 percent).

The X chromosome "was identified as the longest, accounting for 15.68% of the genome". Table 2 prints a maximum scaffold size of 254,522,992 bp, and Table 4 prints a chrX length of 254,523,492 bp.

## Deterministic Forensic Verification

Three supplement-conservation checks were sealed, and all three reproduce. Two check the Table 5 subtotals and one checks the Table 4 chromosome total.

Check 1 (Table 5, Retroelements): the subclasses SINEs (20,383,703 bp), Penelope (1,718,510 bp), LINEs (156,279,698 bp) and LTR elements (47,953,192 bp) sum to exactly 226,335,103 bp, the printed Retroelements value. Each printed percentage reproduces against the 1,622,898,960 bp total size in Table 2: 13.95 (derived 13.946), 1.26 (1.256), 0.11 (0.106), 9.63 (9.630), 2.95 (2.955).

Check 2 (Table 5, interspersed repeats): Retroelements (226,335,103 bp), DNA transposons (170,814,501 bp) and Unclassified (294,555,500 bp) sum to exactly 691,705,104 bp, the printed Total interspersed repeats value. Its printed percentage, 42.62, reproduces as 42.622.

Check 3 (Table 4, pseudochromosomes): the fifteen printed chromosome lengths (chrX and chr1 to chr14) sum to exactly 1,532,776,623 bp, the printed total. The fifteen printed percentages sum to 94.45, and the total 1,532,776,623 divided by 1,622,898,960 gives 94.4468, which rounds to 94.45.

Rows run: three sealed kernel rows, all passing. Recomputed by hand and consistent: the other 12 Table 4 percentages (each length divided by 1,622,898,960), the three Table 1 coverage values (27.73, 8.28 and 149.87), the Table 2 gap percentage (0.0887, printed 0.089), and the BUSCO and Table 8 category sums, which agree within the rounding of the printed decimals.

Not sealed, with the reason for each:

1. Table 5 grand total. The printed rows Total interspersed repeats (691,705,104 bp), Rolling-circles (20,709,593 bp) and Other repeats (113,971,824 bp) sum to 826,386,521 bp. The printed total, 823,137,644 bp, is 3,248,877 bp less. The printed total's percentage, 50.72, reproduces from 823,137,644 bp, and the printed row percentages (42.62, 1.28 and 7.02) sum to 50.92. The paper does not state whether the repeat classes are non-overlapping. If they overlap and the total is a merged (union) count, the total would be smaller than the sum of the rows, which is the direction observed. This explanation depends on an unstated counting rule, so the result is not treated as a finding. No single-digit change in a row closes the gap.

2. Maximum scaffold versus chrX. Table 2 prints a maximum scaffold size of 254,522,992 bp and Table 4 prints chrX as 254,523,492 bp, a difference of 500 bp. The two labels refer to different units: a scaffold, and a pseudomolecule that the paper describes as anchored from scaffolds and can therefore include gap sequence. A single 500 bp gap joining two sequences would explain the difference, but the paper does not print a gap length for chrX. The text states that the X chromosome is the longest, which fits both readings, so the difference is not sealed.

3. Table 6 mean exon length. The printed value "2,32" is malformed and cannot be bound or recomputed. The printed mean gene length (29,659 bp) cannot be reconstructed from the printed exon and intron means without a gene-span definition the paper does not print.

4. Table 2 N50 against Table 4 chr5. The scaffold N50 of 107,386,002 bp differs by 1,000 bp from the printed chr5 length of 107,387,002 bp. The paper does not state that the N50 scaffold is chr5, so the pair is listed as a lead and not sealed.

5. BUSCO percentages (Tables 3 and 8). No BUSCO gene count is printed, so percentages cannot be tested against counts. The single-copy plus duplicated values agree with the complete values within rounding (for example 96.0 plus 2.2 gives 98.2 against 98.1 printed, which the printed precision allows).

6. Table 7 homology percentages. With 14,964 genes the percentage grid is finer than the printed decimals, so no printed value is excluded.

## Counterfactual Mechanism & Sensitivity Analysis

No printed value in this paper changes a reported conclusion under the checks above. The three sealed checks pass with zero difference. For the unsealed Table 5 grand total, the counterfactual is the printed rows: if the repeat classes were non-overlapping, the grand total would be 826,386,521 bp and would be 50.92 percent of the 1,622,898,960 bp assembly, not 50.72 percent. If the classes overlap and the total is a union, the reported 823,137,644 bp is consistent with the overlap, and the 50.72 percent figure stands. The paper's repeat percentage is therefore either 50.72 or 50.92 depending on that unstated rule. Using the Table 2 length instead of the Table 4 length for chrX moves its percentage by about 0.00003 points, so the printed 15.68 holds under either length.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the Table 5 grand-total gap is overlapping repeat classes, handled as a union. This cannot be tested from the printed values alone. A second alternative is a transcription error in one printed row. Closing the gap would require a row to be wrong by 3,248,877 bp, and no single-digit change in any printed row produces that difference, so a single-digit typo is not indicated. For the chrX difference, the alternative explanations are a gap inside the pseudomolecule or a version difference between the two tables. Both are consistent with the printed text, and neither can be confirmed from the paper.

The three sealed checks were tested on their own printed values. Each reproduces with no alternative needed, and each has the declared-missing count set to zero because no excluded sequence is printed for these totals.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in Tables 1 to 8, the text and the abstract. It does not cover the assembly itself, the raw reads, or the annotation pipeline, none of which were retrieved. The paper's supplementary data were not retrieved, so statements that rely on supplementary data were not tested. The paper prints no BUSCO gene count, so BUSCO percentages were checked for internal consistency only. The verdict is REPRODUCED_CLEAN for three sealed checks; the Table 5 grand total and the chrX difference are unsealed for the reasons given above, and the reader should treat them as open.
