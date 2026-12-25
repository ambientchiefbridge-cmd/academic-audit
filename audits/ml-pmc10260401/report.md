# Audit Report: Gene expression in African Americans, Puerto Ricans and Mexican Americans reveals ancestry-specific patterns of genetic architecture

- Work ID: `ml-pmc10260401`
- Track: `ml-compbio`
- DOI: `10.1038/s41588-023-01377-z`
- PMCID: `PMC10260401`
- Journal: Nature Genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc10260401` (`jats_xml`): cached full text at `.desk/cache/ml-pmc10260401/PMC10260401_fullText.xml`, read through `routine.py desk quote`. The PMC source is the only source used for numbers. The article's 9 supplementary files and 3 linked code repositories were not parsed in this run.

The study analyses whole-genome and RNA sequencing of whole blood from 2,733 participants of the GALA II and SAGE asthma case-control studies, who self-identified as African American (AA, n = 757), Puerto Rican (PR, n = 893), Mexican American (MX, n = 784) or other Latino American (LA, n = 299). The paper's only table, Table 1, gives the sex, asthma status, recruitment-centre and ancestry-summary rows of these participants. Its printed counts and percentages are the only numbers in the cached text that can be recomputed deterministically. The precheck found no t, F, chi-square or other test statistic in the text (nhst candidates scanned: 0), and no retraction, correction or prior-scrutiny notice.

## Audited Claims & Verbatim Quotes

Three Table 1 rows were audited as `contingency` checks. Each check takes the printed counts, the printed percentages, and the printed group sizes from the Total row (757, 893, 784, 299) and the pooled size (2,733). The verbatim quotes come from `routine.py desk quote`, and each one contains the row it checks.

- chk-1, Sex row: "Number (%) female 405 (53.5) 451 (50.5) 427 (54.5) 158 (52.8) 1,441 (52.7)". Five percentages are checked: four groups and pooled.
- chk-2, Asthma status row: "Number (%) of cases 433 (57.2) 549 (61.5) 351 (44.8) 156 (52.2) 1,489 (54.5)". Five percentages are checked.
- chk-3, Recruitment center rows: "San Francisco Bay Area 757 (100) 0 (0) 348 (44.4) 109 (36.5) 1,214 (44.4)" through "Houston 0 (0) 3 (0.3) 153 (19.5) 44 (14.7) 200 (7.3)". Twenty group-specific percentages and five pooled percentages are checked, 25 cells in total.

The Results text gives the group sizes as "African American (AA; n = 757), Puerto Rican (PR; n = 893), Mexican American (MX; n = 784) or other Latino American (LA; n = 299)" and the total as 2,733, which match the Table 1 Total row. These are the denominators used.

## Deterministic Forensic Verification

Method. Each printed percentage was recomputed as count divided by denominator, times 100, and compared with the printed value at its printed decimal place (one decimal for every cell). The kernel was `contingency`, percentage mode, with `reported_percentages` entries (count, denominator, reported_pct, decimals). No p-value or margin comparison was requested, because none is printed.

Rows run and sealed. 35 percentage cells were run across three checks (5 + 5 + 25) and all three checks were sealed. All 35 cells reproduce at the printed one-decimal precision. The verdict is REPRODUCED_CLEAN, with three substantive checks, each a printed count and printed percentage reconciled to a printed denominator.

Closest cells to a rounding boundary. The cells that sit nearest a half-unit boundary are: the recruitment cell San Francisco, LA group, 109 of 299 (exact 36.455, printed 36.5; distance to the rounding boundary 0.005); 158 of 299 (exact 52.843, printed 52.8, distance 0.007) in the Sex row; 86 of 299 (exact 28.763, printed 28.8) in the recruitment rows; 22 of 893 (exact 2.464, printed 2.5); and 3 of 893 (exact 0.336, printed 0.3). All pass, and each is within half a unit of its printed value. 427 of 784 (exact 54.464, printed 54.5) is also near a boundary and passes.

Count sums, not sealed. The four group counts reconcile to the Total row: female 405 + 451 + 427 + 158 = 1,441; cases 433 + 549 + 351 + 156 = 1,489; and the group sizes 757 + 893 + 784 + 299 = 2,733. The recruitment-centre rows also sum to each group size and, across groups, to the pooled column (1,214, 330, 845, 144 and 200, which sum to 2,733). These are count-only reconciliations with no printed percentage tested by them, so they are not substantive. The centre rows are also not sealed as a conservation check, because the paper does not state that each participant was recruited at one centre. The percentages in chk-3 do not depend on that statement, so they are sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity. For a printed percentage at one decimal, a cell is consistent when its exact percentage lies within 0.05 of the printed value. For the 25 recruitment cells the denominators are the group sizes printed in the Total row, and the pooled denominator is 2,733. No other denominator was tested. The exact values and distances listed above are the only rounding bounds reported.

Which values were printed, derived, or read from images. All counts, percentages, group sizes and the pooled total are printed in the cached text. The exact percentages, the rounding distances and the reconciliation totals are derived by the audit. No value was read off a figure image. The mechanism diagram is descriptive and contains no effect sizes.

## Falsification Checks & Alternative Explanations

The alternative that the printed percentages used a different denominator, such as the number of participants with a non-missing value for each variable, was not tested, because the paper prints no such counts. The printed percentages reproduce with the Total-row sizes, so no alternative is needed to explain the table. The methods quote for each check is the Results sentence that names the four group sizes and the total.

No cell lies exactly on a half-unit boundary (the smallest distance is 0.005 percentage points), so half-up and half-even rounding give the same printed value for every cell.

The audit did not check the sample definition, the case-control ascertainment or the genotyping QC, because none of these is a printed count that can be recomputed from Table 1.

## Limitations & Scope of Verdict

The verdict covers the Table 1 percentages only. Most of the paper's quantitative claims, listed below, rest on analyses whose counts, standard errors or supplementary tables are not in the cached text, so they could not be recomputed and were not sealed.

- Abstract prevalences of ancestry-specific eQTLs (30% African, 8% Indigenous American), the 89% allele-frequency share, and the 79% increase in gene-trait associations across 28 traits have no printed numerators or denominators.
- Results give 28.1%, 27.3%, 3.3% and sample sizes n = 212 and n = 610 for anc-eQTL cut-off sensitivity, with no counts that would let those percentages be bound.
- The 70 unique anc-eQTLs and 59% tier-3 figure: 41 of 70 gives 58.6%, which rounds to 59%, so the printed value is consistent with 41, but no tier-3 count is printed, so no check binds it.
- Heritability estimates (h2 = 0.094, 0.071, 0.059 and the ancestry-specific values) have no standard errors or intervals.
- The TWAS cross-validation mean of 0.157 and the Wilcoxon p-value of 2.2 x 10^-103 have no printed per-gene distribution or test statistic.
- The Table 1 median and IQR rows cannot be recomputed from printed summaries.
- Supplementary Tables 1 and 4-14 and the supplementary figures were not parsed in this run.

The verdict makes no statement about the genetic conclusions, the TWAS methods, the eQTL calling pipeline, or the code repositories. Only the printed Table 1 values and their recomputation are within scope. The verdict is REPRODUCED_CLEAN, and it is limited to the three checks listed above.
