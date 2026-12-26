# Audit Report: Genome-wide association meta-analyses combining multiple risk phenotypes provide insights into the genetic architecture of cutaneous melanoma susceptibility.

- Work ID: `ml-pmc7255059`
- Track: `ml-compbio`
- DOI: `10.1038/s41588-020-0611-8`
- PMCID: `PMC7255059`
- Journal: Nature genetics

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC7255059, retrieved from the NCBI E-utilities efetch endpoint and bound by SHA-256 `e0d6d61b58a2a0f84ac7b763775f3fa6c75900e070763dd194eb81f55fccbefc` (source identifier `pmc_pmc7255059`). The article is a genome-wide association meta-analysis of cutaneous melanoma published in Nature Genetics in April 2020.

The Study overview reports 30,134 clinically confirmed cases, 6,626 self-reported cases and 375,188 controls. The two case groups sum to the 36,760 cases stated in the abstract. The article prints four tables: Table 1 (previously identified loci, 19 rows), Table 2 (novel loci, 35 rows), Table 3 (pleiotropic loci with nevus count or hair color, 29 rows) and Table 4 (transcriptome-wide association study genes outside the genome-wide regions, 9 rows).

The Supplementary Tables and Notes cited in the text were not retrieved, and the three GitHub repositories linked from the article were not retrieved. No sealed check depends on them. Precheck found no retracted references and no Crossref update records for this DOI.

## Audited Claims & Verbatim Quotes

The abstract states: "Meta-analysis genome-wide association study (GWAS) of 36,760 melanoma cases (67% newly-genotyped) and 375,188 controls identified 54 significant loci with 68 independent SNPs."

The Results state: "Of these, 24,756 cases (67%) and 358,734 controls (96%) had not been included in any previous melanoma GWAS." Both percentages are tested in the sealed checks below. The denominators are the printed totals of 36,760 cases and 375,188 controls.

Table 4 prints Z-scores and TWAS P-values, for example "NIPAL3 4.84 1.28 × 10 -6" and "RP11-676J12.7* -5.55 2.79 × 10 -8". These nine rows were recomputed by hand and are not sealed (see the Deterministic Forensic Verification section).

The Results also state: "The remaining 27 loci have not previously been reported as cutaneous melanoma susceptibility loci (Table 2; Supplementary Table 3)". Later the same article states "18 of the 35 novel loci are associated with tanning response or pigmentation (Table 2, Supplementary Table 5)". The 27 and 35 figures are compared in the Deterministic Forensic Verification section.

The Methods state: "All reported tests are two-sided."

## Deterministic Forensic Verification

Rows run and sealed:

- Printed percentages with printed counts: 2 run, 2 sealed (`chk-1`, cases 67%; `chk-2`, controls 96%). Both reproduce, and both are REPRODUCED_CLEAN.
- TWAS Z-score and P-value pairs in Table 4: 9 run by hand, 0 sealed. The printed P-values are in mantissa-times-power-of-ten form, and the input-binding gate cannot bind that form to a numeric parameter.
- Count reconciliations (printed counts only): 8 run. All agree with the printed totals. These are arithmetic on printed values and are not counted as substantive checks.

Sealed check results:

- `chk-1`: 24,756 / 36,760 = 67.34% (derived). Rounded to whole percent this gives 67, which matches the printed 67%. The denominator 36,760 is the sum of the printed 30,134 and 6,626 (derived).
- `chk-2`: 358,734 / 375,188 = 95.61% (derived). Rounded to whole percent this gives 96, which matches the printed 96%.

Count reconciliations (derived from printed values):

- 30,134 + 6,626 = 36,760, matching the abstract total.
- 19 + 35 = 54 rows across Tables 1 and 2, matching the printed 54 loci.
- Table 1 has 19 rows, matching "Our analysis confirms 19 of the 21 loci" (derived row count).
- Table 3 has 29 rows. The nevus column is populated in 12 rows and the hair column in 21 rows. Both columns are populated in 4 rows (AKAP12, CBWD1, SYNE2, ZFP36L1). That gives 8 nevus-only, 17 hair-only and 4 with both, which matches the Results text (8, 17 and 4; sum 29).
- 6 + 4 = 10, matching the count of previously joint-analysis loci described in the Results.
- 54 + 31 = 85, matching the stated total. The 31 secondary loci match 29 Table 3 rows plus 2 Table 4 loci that are not in Table 3 (NOTCH2 and RP11-676J12.7, derived row comparison).
- 35 - 2 - 6 = 27, matching the "remaining 27 loci" (explained in item 1 below).

Table 4 TWAS rows, recomputed by hand. The two-sided normal P is derived from the printed Z. Its range is taken over Z rounding of plus or minus 0.005. The printed P is compared with its own rounding interval. Every row overlaps:

| Gene | Printed Z | Printed P | P from Z (derived) | P range over Z rounding (derived) | Overlap |
| --- | ---: | ---: | ---: | ---: | --- |
| NIPAL3 | 4.84 | 1.28e-6 | 1.298e-6 | 1.266e-6 to 1.332e-6 | yes |
| RCAN3 | 4.83 | 1.33e-6 | 1.365e-6 | 1.332e-6 to 1.400e-6 | yes, narrow (1.3315e-6 to 1.335e-6) |
| NOTCH2 | 4.81 | 1.50e-6 | 1.509e-6 | 1.472e-6 to 1.548e-6 | yes |
| PTPN14 | -4.84 | 1.30e-6 | 1.298e-6 | 1.266e-6 to 1.332e-6 | yes |
| CBWD1 | -4.81 | 1.51e-6 | 1.509e-6 | 1.472e-6 to 1.548e-6 | yes |
| C9orf66 | 5.05 | 4.48e-7 | 4.418e-7 | 4.304e-7 to 4.535e-7 | yes |
| SYNE2 | 5.19 | 2.06e-7 | 2.103e-7 | 2.047e-7 to 2.160e-7 | yes |
| IRX6 | -4.80 | 1.62e-6 | 1.587e-6 | 1.548e-6 to 1.627e-6 | yes |
| RP11-676J12.7 | -5.55 | 2.79e-8 | 2.857e-8 | 2.776e-8 to 2.940e-8 | yes |

The normal reference for TWAS Z-scores is an assumption. The article states that all reported tests are two-sided but was not checked for the TWAS reference distribution.

Items not sealed, with the reason for each:

1. Novel-loci count. Table 2 has 35 rows, while the Results give 27 loci "not previously been reported". The preceding sentences explain the gap: the analysis "also confirms the previously reported IRF4 and MITF associations" and "6 regions previously identified only by combining nevus count and cutaneous melanoma GWAS data". These are the 2 rows with footnote a and the 6 rows with footnote b in Table 2, and 35 - 2 - 6 = 27 (derived). The later phrase "the 35 novel loci" uses the word for the whole of Table 2. No discrepancy is recorded.
2. Secondary-loci count. The Results state 31 potential secondary loci. The 29 rows of Table 3 plus the 2 Table 4 loci that are not in Table 3 (NOTCH2 and RP11-676J12.7) give 31 (derived). The article does not print this sum, so it is a reconciliation and not a sealed check.
3. Threshold exception, GPR98 (rs12523094). Table 2 prints a lead-SNP P of 1.74 × 10 -6 with footnote c, which is above 5 × 10 -8. The footnote states that the lead SNP selected in conditional mapping is heterogeneous and that another SNP in LD (rs12173258, P = 1.09 × 10 -11, printed in the footnote) passes. This is a classification explained in the article, not a kernel failure, and it is listed here.
4. Near-threshold rows. Table 1 rs10931936 (CASP8, P = 2.17 × 10 -8, footnote a) and Table 2 rs13263376 (P = 2.28 × 10 -8, footnote c) are below 5 × 10 -8 but close to it. Both use random-effects estimates per footnote.
5. Printed-text anomalies. Table 1 prints the position of rs4354713 as "11:69x,380,898", which contains a non-numeric character. Table 3 footnote b gives rs10434895 as the lead SNP for both pigment and nevus, while the row lists rs10434895 and rs10434896. Table 4 prints "9:205,964" for the CBWD1 and C9orf66 lead SNP, which has fewer digits than the other positions. The positions were not checked against a reference build.
6. Tables 1 and 2 P-values and odds ratios. These cannot be recomputed from the printed values, because standard errors and per-variant sample sizes are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the printed 67% (cases), the count range that rounds to 67% at a denominator of 36,760 is 24,446 to 24,812 (derived). The printed count 24,756 is 310 above the lower limit and 56 below the upper limit. For the printed 96% (controls), the count range that rounds to 96% at a denominator of 375,188 is 358,305 to 362,056 (derived). The printed count 358,734 is 429 above the lower limit and 3,322 below the upper limit.

The sensitivity to the denominator was tested. With the confirmed-only case count of 30,134 as denominator, the printed count 24,756 gives 82.15% (derived), which does not match the printed 67%. The printed percentage therefore reproduces only with the total case denominator of 36,760.

For the Table 4 P-values, the rounding bounds are the ones given in the table above. The narrowest case is RCAN3. Its printed P of 1.33e-6 (interval 1.325e-6 to 1.335e-6) is consistent with the printed Z of 4.83 only if the unrounded Z lies between 4.83447 and 4.835 (derived from the two-sided normal). That is the top 0.00053 of the Z rounding interval of 4.825 to 4.835, so this row passes only narrowly.

The diagram summarizes the two sealed percentage checks and the unsealed items.

## Falsification Checks & Alternative Explanations

Alternative denominators. For the case percentage, the total-case denominator reproduces the printed 67% and the confirmed-only denominator does not (82.15%). For the control percentage, the only printed total is 375,188, and it reproduces 96%.

Rounding conventions. Both percentages sit well away from a rounding boundary (67.34% and 95.61%). Half-up and half-even rounding give the same whole-number results, so the convention does not change either sealed result.

Scope of "Of these". The Results sentence applies "Of these" to the total case and control groups. If it applied to a different subset, the percentages would not reproduce on the printed totals. They do reproduce, which supports the reading used here.

Novel-locus definition. The article uses "novel" in two ways. The 27 count leaves out IRF4, MITF and the 6 regions first reported through nevus-joint analysis, as the Results state; the 35 count covers every Table 2 row. The two numbers are consistent under these definitions.

Threshold classification. The GPR98 lead-SNP P-value above 5 × 10 -8 is explained in footnote c by LD with another SNP. This explanation is listed as an alternative, not as an error.

TWAS reference distribution. If the TWAS Z-scores used a chi-square with one degree of freedom, the two-sided P would be identical to the normal two-sided P, so the result does not depend on that choice. The hand check did not test any other reference.

Table 3 counts. The "all three" category in the Results is read as the four rows populated in both the nevus and hair columns. Under a different reading the counts would not reconcile, so this reading is stated.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two sealed contingency checks, both percentage reproductions of printed counts. It is a statement that these two printed percentages reproduce, not an assessment of the genome-wide association results, the loci, the heritability estimates or the TWAS findings.

The Table 1 and Table 2 P-values, odds ratios and allele frequencies cannot be recomputed without standard errors and per-variant sample sizes, and the Supplementary Tables that would supply them were not retrieved. The nine TWAS rows were checked by hand, not sealed, because of the scientific-notation binding limit. The count reconciliations in the Deterministic Forensic Verification section are arithmetic on printed values and are not sealed checks.

Unsealed items, including the reconciliation of the 27 and 35 novel-loci counts and of the 31 secondary loci, are listed with reasons above and in the examination inventory. Precheck listed 4 tables and 8 figures.

Scope: this audit used only the canonical JATS XML. Figures were not read from image files, and no value in this report was read from a figure.
