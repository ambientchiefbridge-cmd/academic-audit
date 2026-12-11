# Audit Report: Vascular complications in patients with type 2 diabetes: prevalence and associated factors in 38 countries (the DISCOVER study program).

- Work ID: `clin-pmc6260731`
- Track: `clinical-trials`
- DOI: `10.1186/s12933-018-0787-8`
- PMCID: `PMC6260731`
- Journal: Cardiovascular Diabetology (2018)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC6260731, cached locally and pinned by SHA-256 `6b8a33aac0ff7cbc26a54d35f78b138ef1351910578d04cbcd63319a4c2e0cd1`. The article is a 2018 observational study of 15,992 adults with type 2 diabetes starting second-line glucose-lowering therapy, recruited across 38 countries in six WHO regions. The paper names two ClinicalTrials.gov records, NCT02322762 and NCT02226822. The registry record for NCT02322762 lists an actual enrollment of 15,992, which equals the paper's total (registry field, printed). The NCT02226822 record lists an actual enrollment of 1,869 for the Japanese component (registry field, printed). The paper does not state how the two records relate to the 15,992 figure, so that relationship was not checked.

The editorial metadata give a received date of 2018-07-30, an acceptance date of 2018-11-06 and a publication date of 2018-11-28. The 99-day turnaround was derived from the first two dates and matches the metadata. The XML contains two tables and two figures. Tables 1 and 2 were transcribed from the JATS markup. No figure image was opened, so no value in this report was read from a figure. The data-availability statement names AstraZeneca's data-sharing policy, and the funder listed in the metadata is AstraZeneca. A funding and conflict-of-interest check was not run. The precheck citation screen returned HTTP 400, so no reference-level retraction result is reported.

## Audited Claims & Verbatim Quotes

Table 1 reports the regional breakdown of patient characteristics, with the total column and six regional columns (Africa n = 812, Americas n = 2002, South-East Asia n = 3360, Europe n = 3479, Eastern Mediterranean n = 2182, Western Pacific n = 4157). The ethnicity block lists "Caucasian 3917 (25.6)" and so on, and the "If Asian" subgroup rows give the breakdown of the Asian category. The Table 1 footnote reads: "Percentages calculated for all patients with data available; unreported data are excluded." The Western Pacific column reports "3993 (96.1)" for Asian ethnicity, and its subgroup rows read "1549 (38.8)" for Chinese, "79 (2.0)" for South Asian, "341 (8.5)" for East Asian and "2025 (50.7)" for Other Asian. The age row reads "Age, years, mean (SD) 57.2 (12.0)". The Methods state: "Descriptive data are presented as numbers (percentages), means (standard deviations [SD]), and medians (interquartile ranges [IQR]), as appropriate."

The audit tests three groups of these printed values: the regional sums of every count row in Tables 1 and 2, the ethnicity rows against their totals, and the pooled age summary against its six regional summaries. It also tests the Asian subgroup breakdown against the printed Asian counts in each region.

## Deterministic Forensic Verification

Three checks were run with the repository kernel.

1. Check c1, contingency on the Total-column Asian subgroups (Chinese 1604, South Asian 2602, East Asian 433, Other Asian 2971), with the printed Asian total of 7610 as the row total. The subgroup counts sum to 7610 (derived), and their shares of 7610 are 21.08, 34.19, 5.69 and 39.04 percent (derived), which round to the printed 21.1, 34.2, 5.7 and 39.0. The kernel returns REPRODUCED_CLEAN.
2. Check c2, contingency on the seven ethnicity categories across the six regional columns, with the printed Total column as reported row totals. Every row sums to its printed total (derived), and the kernel returns REPRODUCED_CLEAN. The kernel reports no p-value check here because none was printed.
3. Check c3, subgroup weighted-mean conservation for age. The six regional sizes sum to 15,992 (derived), the implied pooled mean is 57.256 (derived), and the kernel's feasible pooled SD range is 11.956 to 12.077, which includes the printed 12.0. The kernel returns REPRODUCED_CLEAN.

Two further arithmetic checks were run outside the kernel, and their results are recorded here without being counted. First, every count row in Tables 1 and 2 has regional counts that sum exactly to the printed Total column (derived; 0 mismatches across all count rows). Second, the regional columns of the Asian subgroup breakdown were compared with the regional Asian counts. In the Western Pacific the subgroups (1549, 79, 341, 2025) sum to 3994 (derived) against a printed Asian count of 3993, one more. In Europe the subgroups (2, 9, 5, 3) sum to 19 (derived) against a printed Asian count of 20, one fewer. The two offsets run in opposite directions and cancel in the Total column, which is consistent with one patient placed in a different regional subgroup column. A one-patient difference of this kind is a transcription-level inconsistency, so it was recorded and not counted as a defect.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the subgroup arithmetic for the Asian ethnicity breakdown in two regions, and the all-region total that agrees with the printed Asian total of 7,610. In the Western Pacific the subgroups sum to 3994 against a printed parent count of 3993, a difference of +1 (derived). In Europe the subgroups sum to 19 against a printed parent count of 20, a difference of -1 (derived). Across all regions the subgroup totals sum to 7610 (derived), which matches the printed Asian total, so the two regional offsets cancel in the total.

If the Western Pacific parent count were 3994 rather than 3993, the printed 96.1% would still hold, because 3994 / 4157 = 96.08% (derived) and 3993 / 4157 = 96.06% (derived) both round to 96.1. Both possible denominators also reproduce the printed subgroup percentages (38.8, 2.0, 8.5 and 50.7), because 1549, 79, 341 and 2025 each round to the same printed value at either 3993 or 3994 (derived). The printed subgroup percentages therefore do not identify which of the two counts is intended.

For the age summary, allowing each regional mean its 0.05 rounding half-width gives an implied pooled mean between 57.206 and 57.306 (derived). The printed 57.2 is at the lower edge of that range, so it is consistent only with regional means near their lower rounding limits. This is a narrow pass and is reported as such.

## Falsification Checks & Alternative Explanations

All three checks carry the methods sentence on descriptive statistics as their methods quote. The Table 1 footnote states that unreported data are excluded, which lowers denominators but cannot raise a subgroup count above its parent. The footnote does not state whether the "If Asian" subgroups are mutually exclusive. The ethnicity rows of the same table are exclusive, since their totals sum to 15,317 (derived), which supports single assignment, but the rule for the Asian subgroups is not printed. The Total-column subgroup check reproduces exactly under single assignment.

Alternative explanations for the Western Pacific offset include a transcription error in one of the four subgroup counts, a transcription error in the parent count, a single patient with two Asian subgroup codes, and a patient counted in the parent count but excluded from one subgroup. Each would produce a difference of exactly one patient, and the printed values cannot distinguish among them. Because the Europe offset of -1 cancels the Western Pacific offset of +1 in the Total column, the most direct reading is a single patient entered in the wrong regional column. Neither offset was counted.

The ethnicity check is clean on row totals only, and does not test any percentage. The age check tests a pooled mean and SD, not the individual regional values, and it passes only within rounding.

## Limitations & Scope of Verdict

The overall verdict is that the audited values reproduce. It rests on three checks: the Total-column Asian subgroup breakdown, the ethnicity rows across regions, and the pooled age summary, which passes only near the edge of rounding. The one-patient regional offsets in the Asian subgroup columns are recorded and not counted. The verdict is not a judgment about the study's findings, its sample, or its conclusions.

Most percentages in Tables 1 and 2 were not recomputed against their cell-specific denominators, because the paper does not print those denominators and states that unreported data are excluded. When region sizes are used as denominators, many printed percentages do not match exactly, and the difference is consistent with small amounts of missing data. For example, 1856 / 3479 = 53.35% (derived), so the printed 53.4% requires a denominator of 3478 or fewer. These cells were not counted.

The regression results, hazard or rate ratios, the country-level supplementary table S3, the sensitivity analyses and the registry outcomes were not checked. The registry entries were read only for enrollment and outcome text, not for amendments. No figure image was opened.
