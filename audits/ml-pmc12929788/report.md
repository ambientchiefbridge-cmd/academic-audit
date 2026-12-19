# Audit Report: Evaluation of large language models for diagnostic impression generation from brain MRI report findings: a multicenter benchmark and reader study.

- Work ID: `ml-pmc12929788`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-026-02380-4`
- PMCID: `PMC12929788`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- Source: `pmc_pmc12929788` (`jats_xml`), `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12929788&retmode=xml`, SHA-256 `c53fe402ce699e43772d312fcbc183aec905552b3ba6888037b9947520cde3f6`.
- Publisher metadata in the JATS file: received 2025-09-08, accepted 2026-01-15, published 2026-01-22.
- Design as described in the Methods: a benchmark of 10 large language models on brain MRI reports from three medical centers, and a real-world reader study. The Methods state that "A total of 4,293 cases were used for the benchmark study, and 500 cases for the reader study." The reader study involved six radiologists (three junior, three senior).
- Printed tables examined: Table 1 (demographic and clinical characteristics of the whole data set) and Table 2 (performance of radiologists with and without AI assistance). Supplementary Table S1 is cited in the Results text and was not examined in this pass.
- Values in this report are of three kinds. Printed values come from Table 1, Table 2 or the quoted text. Derived values (sums, differences, percentages and rounding bounds) were computed by the auditor in Python from printed values. No values were read from figure images.

## Audited Claims & Verbatim Quotes

Quotes used in this report, taken from the JATS source through `desk.py quote`:

- Methods: "A total of 4,293 cases were used for the benchmark study, and 500 cases for the reader study."
- Results: "The benchmark cohort included 4293 brain MRI reports with 9973 annotated neurological diagnoses from three medical centers."
- Table 1 footnote: "Data reported as numbers of patients, with percentages in parentheses."

Four claims were sealed as deterministic checks. Each is a count-sum reconciliation of one Table 1 split against its printed total:

- C01 (`claim_consistency`, flow): benchmark age groups 591 (18-44 years), 1616 (45-64 years) and 2086 (65 years and older) against the printed total of 4293.
- C02 (`claim_consistency`, flow): reader-study age groups 93, 127 and 280 against the printed total of 500.
- C03 (`claim_consistency`, flow): benchmark sex groups 2052 (female) and 2241 (male) against the printed total of 4293.
- C04 (`claim_consistency`, flow): reader-study sex groups 244 (female) and 256 (male) against the printed total of 500.

## Deterministic Forensic Verification

Rows run: four kernel checks (C01 to C04), all four sealed, all with the verdict REPRODUCED_CLEAN. Each split closes exactly to its printed total with zero residual. Derived sums: 591 + 1616 + 2086 = 4293; 2052 + 2241 = 4293; 93 + 127 + 280 = 500; 244 + 256 = 500. The part counts are bound to the Table 1 cells, and the printed totals are bound to the Results sentence (benchmark, 4293) and the Methods sentence (reader study, 500). The unit is recorded as people, matching the footnote's "numbers of patients".

Percentages (derived, not sealed as separate checks). Recomputed against the printed totals, every printed one-decimal percentage in the four splits reproduces:

- Benchmark age: 13.77 gives 13.8; 37.64 gives 37.6; 48.59 gives 48.6.
- Benchmark sex: 47.80 gives 47.8; 52.20 gives 52.2.
- Reader-study age: 18.6, 25.4 and 56.0 reproduce exactly.
- Reader-study sex: 48.8 and 51.2 reproduce exactly.

Other Table 1 rows, reconciled by hand and not sealed:

- Diagnosis rows, benchmark (16 rows including Normal): derived sum 9973, equal to the printed total. Percentages reproduce. Not sealed, because the table does not state that the categories are mutually exclusive, so the rows are not treated as a partition.
- Diagnosis rows, reader study (15 rows): derived sum 1348, equal to the printed total. Percentages reproduce. Not sealed, for the same reason.
- Contrast-enhanced MRI (621, 14.5%; reader study 103, 20.6%) and hospitalized patients (2252, 52.5%; reader study 277, 55.4%): the printed percentages of the stated totals reproduce. These rows are not partitions and were not scored.
- Results sentence "10.2% (438/4293) of reports": 438 divided by 4293 is 10.20%, which reproduces. Not scored.

Table 2 difference column (differences derived from printed endpoints; bounds are the extremes of the printed rounding intervals):

- AUROC: 0.969 minus 0.910 equals 0.059, printed +0.059. Bounds [0.058, 0.060]. Within bounds.
- AUPRC: 0.893 minus 0.774 equals 0.119, printed +0.119. Bounds [0.118, 0.120]. Within bounds.
- Sensitivity (%): 94.3 minus 83.7 equals 10.6, printed +10.7. Bounds [10.5, 10.7]. Within bounds, at the upper edge (94.35 minus 83.65 equals 10.70). Listed under near-threshold rows.
- Specificity (%): 99.4 minus 98.3 equals 1.1, printed +1.1. Bounds [1.0, 1.2]. Within bounds.
- Accuracy (%): 90.6 minus 74.6 equals 16.0, printed +16. Bounds [15.9, 16.1]. Within bounds.
- Reading time (s): 53 minus 61 equals -8, printed -8. Bounds [-9, -7]. Within bounds.

These six differences were not sealed. The runbook counts only the Table 1 count sums as substantive here, and a difference column is a derived presentation of printed values.

Table 2 intervals (containment only, not substantive): each printed point estimate lies inside its printed 95% interval. On each row's own scale, interval midpoints differ from the printed point estimates by 0.1 or less, except reading time, where the midpoints are 62 (without AI) and 52 (with AI) against printed 61 and 53. That reading-time gap is a containment-only observation and was not scored.

Not recomputed: the Table 2 p-values. The paper states that sensitivity and specificity were compared with GEE, AUROC with the DeLong test, AUPRC with a bootstrap comparison, and accuracy with McNemar's test. These require per-case data that are not printed.

Counts for this paper: four kernel rows run and four sealed. Six Table 2 difference rows and six Table 2 interval rows (each in two columns) were reconciled and not sealed. Diagnosis rows, benchmark and reader, and the contrast-enhanced and hospitalized rows were reconciled by hand and not sealed.

Near-threshold rows (each reproduces; listed for transparency):

- Table 1 benchmark age 591: derived 13.767 against the lower edge 13.75 (margin 0.017 points).
- Table 1 contrast-enhanced 621: derived 14.465 against the lower edge 14.45 (margin 0.015 points).
- Table 1 benchmark age 1616: derived 37.643 against the upper edge 37.65 (margin 0.007 points).
- Table 1 hospitalized 2252: derived 52.458 against the lower edge 52.45 (margin 0.008 points).
- Table 2 sensitivity difference: derived range [10.5, 10.7] contains printed 10.7 at its upper edge.

Discrepancies seen but not counted:

- Unit wording: the Table 1 footnote says "Data reported as numbers of patients," the row label reads "No. of report," the Methods say "cases," and the Results say "reports." The sums are unit-independent, so no check was altered, but the unit is stated inconsistently.
- The sensitivity difference at the upper rounding edge reproduces and is not a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four sealed flow checks. Each printed group is summed against its printed total, and the residual is zero in every case. Because every split closes exactly, no alternative count is implied by the printed totals for these four rows.

Sensitivity to rounding. Each printed one-decimal percentage has a rounding interval of width 0.1 points. The nearest margins were 0.007 points (benchmark age 1616) and 0.008 points (hospitalized 2252). Each still reproduces. The reader-study percentages sit at exact one-decimal values, so their interval margin is 0.05 points.

Sensitivity of the Table 2 sensitivity difference. The printed +10.7 is reproduced only when both inputs are taken at the extremes of their printed rounding intervals (94.35 minus 83.65 equals 10.70). This is a rounding-only reconciliation. The printed endpoints themselves are not tested against any per-case data.

Values that are printed: all Table 1 counts and percentages, all Table 2 point estimates and intervals, and the Methods and Results totals. Values that are derived: all sums, differences, percentages recomputed from counts, and rounding bounds. Values read off a figure image: none.

## Falsification Checks & Alternative Explanations

- Alternative denominator for the age and sex splits. A subset of non-missing responses could in principle produce a different denominator. The paper does not disclose any missing or excluded age or sex values, and each printed split closes to the printed total with zero residual, so no alternative denominator is needed to reproduce the rows.
- Unit ambiguity (patients versus reports). Sum checks depend only on the counts, not on the unit label, so the four checks hold under either reading. The wording inconsistency is recorded above and was not counted.
- Diagnosis categories. The printed category rows close exactly to the printed totals. The table does not state that the categories are mutually exclusive, so under the runbook they are not treated as a partition, and no sealed check depends on them.
- Table 2 difference column. Each difference reproduces within printed rounding. Because these differences are derived from printed endpoints, they add no independent test and were not scored.
- Inferential statistics. The Table 2 p-values depend on GEE, DeLong, bootstrap and McNemar computations on per-case data. No alternative test or correction could be checked against printed values alone, so no alternative explanation was ruled in or out for those p-values.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the four Table 1 count-sum reconciliations (age and sex splits in both the benchmark and reader-study columns). Each closes exactly to its printed total, and the printed one-decimal percentages reproduce.

The verdict does not cover the Table 2 inferential statistics (AUROC, AUPRC, sensitivity, specificity and accuracy p-values), which need per-case data that are not printed. It does not cover the diagnosis-category rows, which were reconciled but not scored, or the contrast-enhanced and hospitalized rows. It does not cover Supplementary Table S1, which was not examined in this pass. The code repository cited in the paper (FrankZhangRp/BrainMIND) was not inspected. The verdict makes no statement about the clinical validity of any model or of the reader-study results.
