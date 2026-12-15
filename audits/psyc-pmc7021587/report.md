# Audit Report: Live-animal imaging of native haematopoietic stem and progenitor cells.

- Work ID: `psyc-pmc7021587`
- Track: `psych-behavior`
- DOI: `10.1038/s41586-020-1971-z`
- PMCID: `PMC7021587`
- Journal: Nature

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7021587, recorded in `source_snapshot.json` with SHA-256 `3ddbcfb50909b35526cda11912dcc83ce007e7f65880e47ea03b7e31569a8283`. The paper, published in Nature in 2020, reports live-animal imaging of native hematopoietic stem and progenitor cells in mouse calvarial bone marrow, including responses after cyclophosphamide/G-CSF and 5-fluorouracil treatment.

The XML carries two tables, Extended Data Table 1 (counts) and Extended Data Table 2 (a qualitative comparison). Its caption reads "Table of observed MFG-HSC behaviors in Cyclophosphamide / GCSF treated mice. N=4 mice." The table has rows labelled N=1 to N=4 and three printed columns: total cells, paired cell interactions, and mobilized cells. It also has a printed Total row and a printed Percentage row. The audit covered the arithmetic of this table. The figure legends contain group sizes and p-value annotations, which were read but not recomputed, as explained below.

Each number in this report is labelled as printed (taken from the paper), derived (computed here), or bounded (computed from printed rounding).

## Audited Claims & Verbatim Quotes

The printed table reads "N=1 16 2 0 N=2 44 8 0 N=3 86 32 6 N=4 46 4 1 Total 192 46 7 Percentage 24.0% 3.6%". Two claims follow from this layout. The first is that the per-row counts in each column add to the printed Total row. The second is that the printed percentages equal the paired and mobilized totals divided by the Total-column total of 192.

The falsification anchor is the one methods sentence about cell counting: "To quantify the number of cells per BM cavity ( Figures 4g , h ), Mds1 GFP/+ Flt3Cre and Mds1 GFP/+ cells were manually counted." The methods do not separately define the column categories or the meaning of the row label N. The audit therefore takes the printed category labels and the caption as given.

## Deterministic Forensic Verification

Four checks were run through the deterministic kernels in `tools/forensics`. All four returned REPRODUCED_CLEAN.

Check chk-1 used the `supplement_conservation` kernel in denominator mode on the Total column. The four per-row values 16, 44, 86 and 46 (all printed) sum to 192 (derived), which equals the printed Total of 192. The gap is 0.

Check chk-2 applied the same kernel to the paired-interaction column. The per-row values 2, 8, 32 and 4 (all printed) sum to 46 (derived), equal to the printed Total of 46. The gap is 0.

Check chk-3 applied the same kernel to the mobilized-cell column. The per-row values 0, 0, 6 and 1 (all printed) sum to 7 (derived), equal to the printed Total of 7. The gap is 0.

Check chk-4 used the `contingency` kernel on the 4 by 3 printed matrix (rows N=1 to N=4; columns total, paired, mobilized). The derived column totals are 192, 46 and 7, which match the printed Total row. The kernel then tested the printed percentages. The paired percentage is 46 / 192 = 23.958 (derived), which rounds to the printed 24.0. The mobilized percentage is 7 / 192 = 3.646 (derived), which rounds to the printed 3.6. The printed column header of the first column is "Total Cells", so paired and mobilized cells are subsets of that column rather than separate categories, and the matrix is not a contingency table of mutually exclusive cells. The kernel was therefore used only for its margin and percentage tests, and no chi-square or Fisher p-value was computed or is printed. The margin part of chk-4 repeats chk-1 to chk-3; the new content of chk-4 is the two percentage tests.

Rounding bounds. All counts are integers, so the ratios are exact and carry no measurement rounding. The only rounding is in the printed percentages. The printed 24.0 covers the interval 23.95 to 24.05, and the derived 23.958 lies 0.008 above the lower edge. The printed 3.6 covers 3.55 to 3.65, and the derived 3.646 lies 0.004 below the upper edge. Both printed values reproduce, but the mobilized value is close to the rounding boundary.

Derived arithmetic recorded but not counted. Per-row shares of 192 are 8.3 percent, 22.9 percent, 44.8 percent and 24.0 percent for the total column. The per-row paired shares are 12.5 percent, 18.2 percent, 37.2 percent and 8.7 percent. The unweighted mean of those four paired shares is 19.15 percent (derived), which does not match the printed 24.0 percent. This is recorded only as an alternative-denominator test in the falsification section.

Figure-level statistics were not counted. The legends cite p-value annotations, including a Mann-Whitney annotation with the thresholds "*p < 0.0189; **p = 0.0015,****p< 0.0001", and a set of two-tailed unpaired t tests. The test statistics and degrees of freedom are not printed, so the p-values cannot be recomputed from the paper. The legend threshold "*p < 0.0189" is an unusual cutoff, and it was noted without being counted as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation chain. Printed per-row counts are summed by column, and the column sums are compared with the printed Total row. The printed percentages are then compared with the column totals divided by 192.

Sensitivity thresholds. Count checks have zero tolerance, because integer counts are exact. A change of one cell in any per-row count would make the column sum differ from the printed Total by 1, and the check would flag. For the percentage checks, the kernel accepts only the half-up and half-even one-decimal roundings of the exact ratio. For the paired percentage, the exact ratio 23.958 gives only 24.0 as an accepted value, so a printed value of 23.9 or 24.1 would have flagged. For the mobilized percentage, the exact ratio 3.646 gives only 3.6 as an accepted value, so a printed value of 3.5 or 3.7 would have flagged.

As a counterfactual, a printed paired total of 47 instead of 46 would have produced a column-sum gap of 1 and would have flagged chk-2. The paired percentage would also no longer match, because 47 / 192 = 24.479 (derived) rounds to 24.5, not to the printed 24.0.

## Falsification Checks & Alternative Explanations

The first alternative explanation is a different denominator for the percentages. For the paired percentage, the only integer denominator that rounds to 24.0 in the range from 40 to 400 is 192, so the printed paired value pins the denominator to the printed Total. For the mobilized percentage, denominators from 192 to 197 all round to 3.6, so the mobilized value alone does not fix the denominator. The printed paired value and the printed Total together make 192 the only denominator consistent with both percentages.

The second alternative explanation is that the percentages are averages of per-row shares. The unweighted mean of the four per-row paired shares is 19.15 percent (derived), and the unweighted mean of the four per-row mobilized shares is 2.29 percent (derived). Neither reproduces the printed 24.0 or 3.6, so the printed percentages are consistent with pooled totals over 192 and not with an average of row-level shares.

The third alternative explanation is that the row label N denotes something other than a mouse index. The caption states N=4 mice, and four row labels are printed. Under any interpretation of the row label, the column sums still reproduce the printed totals, so the arithmetic result does not depend on the row label.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the four recomputed checks on Extended Data Table 1. The Methods do not define the paired-interaction category or the mobilized-cell category, and the audit did not check whether those categories are coded consistently across mice. The counts and percentages are reproduced exactly, but their meaning rests on the printed labels and caption. The audit did not recompute the figure-level p-values because the test statistics are not printed. The second printed table in the XML, Extended Data Table 2, is a qualitative comparison and contains no counts or statistics. No values were read from figure images, and the precheck counted two supplementary items, which were not read for this audit. The mechanism diagram is schematic.
