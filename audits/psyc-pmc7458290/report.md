# Audit Report: Perception of medical students and residents about virtual interviews for residency applications in the United States.

- Work ID: `psyc-pmc7458290`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0238239`
- PMCID: `PMC7458290`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7458290` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7458290&retmode=xml` (SHA-256: `dc8681b33f550d06d02505106fdd8e45a9a9b7365782cc428822db25eeb31ffd`)

The target study is a cross-sectional electronic questionnaire conducted in Texas, United States, with the invitation link active from March 2019 to February 2020. The printed sample is 1711 medical students and 113 residents (Table 1 totals). The text reports approximate response rates of 25.54% for students and 14.16% for residents; both reproduce from the printed counts divided by the stated population sizes of 6,700 students and 798 residents (derived). The study was published in PLoS One in 2020. The canonical source is the PMC JATS XML listed above, and every quotation in this report was taken from that source with the audit tooling. The audit used four tables (Tables 1 to 4) and no figures, so no values were read off a figure image.

## Audited Claims & Verbatim Quotes

The audited arithmetic concerns the subgroup rows of Table 4, which reports the mean total agreement score (possible range 11 to 55) for each subgroup of each respondent group, and the total row for that group. The student medical-school split is printed in Table 4 as follows.

> Medical School • American Medical School 30.5±5.7 <0.01 29.5±4.6 0.009 • Foreign Medical School 32.27±5.8 32.17±5.9

The matching counts in Table 1 are printed as follows.

> • American Medical School 1113 65 72 63.7 • Foreign Medical School 598 35 41 36.3

The printed student and resident totals, which the counted partitions must reproduce, in Table 4 are as follows.

> Total 31.66±5.83 30.47±5.26 0 . 03

The methods sentence that governs which variables entered the univariate comparison reads: "Gender, race, location of medical school, cost, and distance of travel were included in the univariate model." The totals and subgroup means in this report are labelled as printed, derived, or read from a figure. No values were read from a figure image, because the paper contains no figures (figure count 0 in precheck).

## Deterministic Forensic Verification

Four subgroup partitions in Table 4 are counted as checks and were run through the subgroup weighted-mean conservation mode. For each partition the subgroup means were entered at their printed precision and the n values were taken from Table 1. The total mean was held at its two-decimal printed value.

The student race partition has seven subgroups whose Table 1 counts sum to 1711, and its derived n-weighted mean is 31.665, inside the printed total interval of 31.655 to 31.665. The student spending partition has seven bands summing to 1711 with a derived mean of 31.663. The student distance partition has six bands summing to 1711 with a derived mean of 31.663. The resident medical-school partition (72 plus 41 = 113) gives a derived mean of 30.469 against a printed resident total of 30.47. The kernel also checks that the printed total standard deviations are compatible with the within-group and between-group variance of each partition, and all four checks pass. The sex partition is not used because its printed subgroups omit the 8 students and 3 residents who reported another sex, so their n values sum to 1703 and 110 rather than 1711 and 113. All derived values are computed from the printed means and counts, not from any figure.

Table 4 P values were also recomputed with a pooled-variance t test from the printed means and standard deviations. The resident medical-school P (printed 0.009) reproduces as 0.0087, and the student-versus-resident total P (printed 0.03) reproduces as 0.035. These P recomputations are reported for context and are not separate kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a weighted average: a total row must lie at the n-weighted mean of the subgroup means of any complete partition of the same respondents. Three student partitions and one resident partition satisfy this within rounding, so no counterfactual is needed for the counted checks.

The student medical-school split is the one partition that does not reproduce as printed. The printed American-graduate mean of 30.5 (n = 1113) and foreign-graduate mean of 32.27 (n = 598) combine to a derived weighted mean of 31.12 (31.1186), and allowing each printed mean its rounding interval gives 31.084 to 31.153, which does not reach the printed total interval of 31.655 to 31.665. If the two means are instead read against the opposite rows (32.27 for the 1113 American graduates and 30.5 for the 598 foreign graduates), the derived weighted mean is 31.651, and with each mean allowed its rounding interval the derived range is 31.631 to 31.672 (derived), which contains the printed total. Equivalently, holding the foreign-graduate mean at 32.27, the American-graduate mean that reproduces the total is 31.33 (derived), which corresponds to an American share of 34.5%, close to the 35.0% foreign share printed in Table 1.

## Falsification Checks & Alternative Explanations

Each counted check carries the methods quotation required for a clean verdict. The partitions were chosen so that their Table 1 counts sum to the group total, which rules out undisclosed missing subgroup membership for those checks.

The student medical-school split was reviewed as a candidate finding and was not counted. A row-label or column transposition of the two subgroup means (or of the two Table 1 counts) is a transcription-level explanation that reproduces the printed total within rounding, and the total itself is reproduced by three other student partitions. The P value for this row (printed below 0.01) is unaffected by which row each mean sits on. Because a typo-level transcription explanation is available and the other cells contradict the printed pairing, this discrepancy is reported here and not counted. The printed precision of 30.5 (one decimal, where the neighbouring student cells use two) is noted without inference.

The following discrepancies were also seen but are not counted. In Table 2, the P value for item 10 (printed 0.03) does not match the row's own means: the pooled t statistic from the printed means and SDs is -0.23 with a derived P of about 0.81 (Welch 0.83). Because the digits 0.03 and 0.83 differ in one position and the same row's means contradict the printed P, this is treated as a single-cell typo. Several other Table 2 P values differ from the pooled-variance recomputation by 0.01 to 0.12 without changing the significance decision (items 1, 3, 4, 8), and item 6 reproduces under Welch but not pooled.

In Table 1, the student sex row for "Other" prints 0.4%, while 8 of 1711 is 0.47% (derived); the difference is below the 0.2 point tolerance. The resident distance counts (2, 12, 26, 12, 26, 13) sum to 91, while the printed percentages reproduce on a denominator of 113 and there is no total row. The resident spending counts sum to 82, and the printed percentages (for example 20.7% and 50.0%) reproduce on 82 rather than 113. In Table 4, the resident spending row for 15,000 to under 20,000 dollars prints a mean of 35 with SD 0, while Table 1 lists zero residents in that band and one in the next band, which shows a dash in Table 4; this looks like a one-row offset.

## Limitations & Scope of Verdict

The verdict is limited to arithmetic that can be recomputed from the printed values in the JATS XML of this paper. The raw survey data are not available, so the audit cannot determine which pairing of the student medical-school means and counts was recorded in the analysis. The checks cover the subgroup conservation of Table 4 for four partitions; the multivariate model is described in the text but no coefficients are printed, so it was not checked. The text reports values not present in any table, including an average travel distance of 2,737.98 miles and average spending of 4995.23 dollars for residents and a 15% prior virtual-interview rate; these were not checkable against a table and are not part of the verdict. The verdict does not address the questionnaire design, sampling frame, or the study's conclusions.
