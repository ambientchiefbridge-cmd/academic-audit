# Audit Report: Meta-analysis of genome-wide association studies of anxiety disorders.

- Work ID: `psyc-pmc4940340`
- Track: `psych-behavior`
- DOI: `10.1038/mp.2015.197`
- PMCID: `PMC4940340`
- Journal: Molecular psychiatry (2016)

## Target Work & Canonical Source Anchors

The target is a 2016 genome-wide meta-analysis of anxiety disorder phenotypes across nine samples, with case-control and factor-score analyses. The canonical source is the PubMed Central JATS XML, `pmc_pmc4940340` (`jats_xml`). The cached full text contains four tables. Table 1 lists the contributing cohorts with phenotyped, case, control, and analyzed counts. Table 2 lists top SNP associations. Table 3 lists leave-one-out cross-validation counts across nine testing samples. Table 4 lists gene-based tests. The cached material includes three figure images, which were not used for any value in this report. The one supplement listed by the precheck was not parsed.

## Audited Claims & Verbatim Quotes

The audited claims are the printed Table 1 column totals, the case-control and factor-score effect estimates in Table 2, and the cohort count arithmetic in Table 3. The Table 1 locator covers the printed Total row, reading "Total 31 060 7016 14 745 18 186/17 310". The methods state that "For CC comparisons, AD cases were assigned to subjects meeting criteria for any lifetime AD (ANX=2)" and that "We used logistic and linear regression, respectively" for the case-control and factor-score analyses. The Table 2 locators cover the case-control odds ratio "0.860 (0.816-0.906)" and the factor-score coefficient "0.028 (0.019-0.038)".

## Deterministic Forensic Verification

Four kernel checks were drafted; three are counted. chk-1 was removed from the counted checks at review and is kept below as an uncounted observation:

- chk-1 (uncounted), `contingency`, the seven printed N Phenotyped values as a single row with the printed Total of 31,060. The kernel reported a margin mismatch. The row sums to 30,421, a difference of 639 from the printed Total.
- chk-2, `contingency`, the printed case and control counts for the seven cohorts with printed totals 7,016 and 14,745. Verdict REPRODUCED_CLEAN.
- chk-3, `table_ratio_and_subgroup`, the case-control odds ratio 0.860 with interval 0.816 to 0.906 at three decimals. Derived geometric midpoint 0.8598. Verdict REPRODUCED_CLEAN.
- chk-4, `regression_consistency`, the factor-score coefficient 0.028 with interval 0.019 to 0.038. The point estimate lies inside its interval. Verdict REPRODUCED_CLEAN.

Beyond the kernel checks, I computed the following from printed values. The Table 1 case and control totals equal the sums of their rows, and the analyzed factor-score and case-control totals (18,186 and 17,310) also equal the sums of their rows. The Table 3 column totals (173, 18, 103, 315, 43, and 245) equal the sums of their printed rows. Using the printed confidence intervals with three-decimal rounding bounds and a normal approximation, the implied two-sided p-value for the factor-score row ranges from 5.4e-10 to 7.0e-8, which includes the printed 2.86e-9. For the case-control row, the range is 9.7e-9 to 2.6e-8, which includes the printed 1.65e-8. These p-value ranges are derived and assume the intervals are Wald 95 percent intervals, as the Table 2 footnote describes.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The defect is an integer sum. The seven printed N Phenotyped values total 30,421, while the printed Total is 31,060. The difference, 639, is 2.06 percent of the printed Total. No rounding tolerance applies to integer counts, so the mismatch is arithmetic at printed precision. A counterfactual with a printed Total of 30,421 would make this column internally consistent. A counterfactual in which one additional cohort row of 639 phenotyped individuals is present would also make it consistent, but that row is not printed. The case and control columns sum exactly to their printed totals with no additional row, so an added cohort would need phenotyped individuals without printed case or control counts. That requirement is not satisfied by any printed value, and I cannot identify the correct total from the printed text.

## Falsification Checks & Alternative Explanations

When chk-1 was drafted as a finding, the two falsification fields for the contingency margin verdict were recorded. The `table_footnotes_checked` field records that the Table 1 footnote contains abbreviations only and no convention for omitted rows, totals, or missing data. The `missing_data_footnote_quote` field quotes the only missing-data statement I located, from the Discussion: "some subjects in QIMR were missing diagnostic data for GAD or specific phobia." That statement concerns diagnostic coverage in one cohort, not the phenotyped count, and it is not a Table 1 footnote.

Candidate benign explanations were considered. One candidate was an omitted cohort row, because GSK appears in Table 3 as a testing sample without a Table 1 row. Review found that this does not hold: Table 3 lists nine testing samples (MGS, GSK, RS1, RS2, RS3, SHIP, NTR/NESDA, QIMR, TRAILS), which match the seven Table 1 cohorts once RS is split into three, with GSK in the position of PsyCoLaus, which has no Table 3 row; the acknowledgments state that PsyCoLaus was supported by GlaxoSmithKline. GSK is therefore most likely a label for PsyCoLaus, not an extra cohort, although the paper does not say so explicitly. The printed case and control totals also match the seven-row sums exactly. A typographical error in the Total is another explanation, which cannot be excluded from the printed text alone. A third is that the phenotyped count includes individuals excluded from every analysis, which the table does not state. Because every analyzed and case-control count reconciles and only the descriptive phenotyped Total does not, a typographical error in that Total or in one phenotyped cell is a benign explanation the printed text cannot rule out, so the mismatch was not counted toward the verdict.

## Limitations & Scope of Verdict

This verdict covers printed integer sums and printed statistics in Tables 1 through 3 of the cached JATS XML. It does not reproduce the genome-wide association analyses, the meta-analysis weights, the factor-score derivation, the permutation-based cross-validation p-values, or the q-values, none of which are recomputable from the cached text. The supplement and genotyping QC tables were not parsed. The figures were not used. The overall verdict is REPRODUCED_CLEAN on three checks. The 639-person gap in the phenotyped Total is reported but not counted. The three counted checks establish that the case and control totals, the case-control odds ratio interval, and the factor-score interval are arithmetically consistent at printed precision. They do not bear on the substantive association results.
