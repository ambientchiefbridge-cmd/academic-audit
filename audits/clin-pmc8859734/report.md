# Audit Report: Full endoscopic versus open discectomy for sciatica: randomised controlled non-inferiority trial.

- Work ID: `clin-pmc8859734`
- Track: `clinical-trials`
- DOI: `10.1136/bmj-2021-065846`
- PMCID: `PMC8859734`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

This audit covers a multicentre randomised controlled non-inferiority trial run at four hospitals in the Netherlands. The abstract reports 613 enrolled patients aged 18 to 70 years, with a predetermined set of 125 learning-curve cases in the percutaneous transforaminal endoscopic discectomy arm excluded from the primary analyses. The analysed groups are percutaneous transforaminal endoscopic discectomy (PTED, n=179) and open microdiscectomy (n=309). The primary outcome is self-reported leg pain on a 0 to 100 visual analogue scale at 12 months, against a non-inferiority margin of 5.0.

The printed tables cover baseline characteristics (Table 1), outcomes at 2 weeks, 6 weeks, 6 months and 12 months (Table 2), and surgical outcomes, complications and analgesic use on an intention-to-treat basis (Table 3). The canonical sources are the PubMed Central JATS full text, `pmc_pmc8859734` (SHA-256 `60c86731d661dd12b062c599126975ac92422d0fda1811811180dd11f3d2681e`), and the ClinicalTrials.gov record NCT02602093, `ctgov_nct02602093` (SHA-256 `9e52cdc52738f2991d89a24de375cc33f5ce38b8c06a7d31a8bfe3940cb501cf`). The registry record was cached but was not compared with the paper's registered outcomes in this pass, so no `registry_diff` check was run.

## Audited Claims & Verbatim Quotes

Three groups of printed values were audited. The first is the baseline and surgical count tables, where each count and its printed integer percentage were recomputed against the printed denominator. The second is the set of 12-month adjusted odds ratios for the four dichotomised Likert outcomes in Table 2. The third is the denominator statement that 613 enrolled patients split into 179 PTED patients analysed, 309 open microdiscectomy patients analysed and 125 excluded learning-curve cases.

The methods sentence on the odds ratios reads "We used logistic mixed models to analyse the dichotomised Likert-type scales." The Table 2 footnote states that for Likert scales "proportions are shown with odds ratio, adjusted for centre". The verbatim source locator for every sealed check is stored in `proof.json`, and each locator was produced by `desk.py quote` against the cached JATS text.

Values in this report are labelled as follows. Printed values are the numbers in the paper's tables and text. Derived values are the percentages, geometric means and rounding bounds computed by the audit. No value was read from a figure image; the three figures were not used.

## Deterministic Forensic Verification

Count-percentage pairs: 98 printed pairs were recomputed as count divided by the printed denominator, rounded half-up to the printed integer. The pairs cover the binary rows of Table 1 (denominators 179 and 309), the four Table 2 proportion rows in both arms at each of four time points (printed denominators 169, 170, 163 and 168 for PTED and 240, 249, 235 and 245 for open microdiscectomy), and the Table 3 count rows (denominators 171 and 249, and the printed analgesic-use denominators of 169, 241, 163, 236, 168 and 244). Result: 98 computed, 0 mismatches. Pairs printed as "<1" were not tested because the printed bound carries no integer.

Rows run and sealed: 7 checks were run and all 7 were sealed, each with verdict REPRODUCED_CLEAN.

1. Table 3 timing of mobilisation, columns 171 and 249: the printed category counts sum to each column total and the four integer percentages reproduce (derived 100, 84 and 16).
2. Table 3 day of discharge, columns 171 and 249: the category counts sum to each column total and the five integer percentages reproduce (derived 94, 6, 6, 92 and 2).
3. to 6. Table 2, 12-month odds ratios: 2.7 (1.4 to 5.2) for recovered from symptoms, 2.0 (1.0 to 3.7) for recovered from leg pain, 2.6 (1.4 to 4.8) for satisfied with change, and 2.6 (1.3 to 5.0) for satisfied with result. For each, the geometric mean of the two printed limits is derived and compared with the printed estimate, with every printed value allowed its half-unit (0.05) rounding range. Derived geometric means are 2.698, 1.924, 2.592 and 2.550 respectively.
7. Denominator reconciliation: 613 enrolled equals 179 plus 309 plus 125 declared excluded learning-curve cases, which is an exact match with no residual.

Rows run and not counted. The Table 1 herniation-level rows for PTED (179) and open microdiscectomy (309) sum exactly to their group sizes and their printed integer percentages reproduce. They were not counted as conservation checks because the paper does not state that the level categories are mutually exclusive. The Table 3 position-of-herniation rows sum to 171 for PTED, but to 250 for open microdiscectomy against a printed group size of 249. The paper's footnote states that one herniation was both intraforaminal and extraforaminal, which accounts for the one-case excess; the row was not counted. The remaining 12 odds ratios in Table 2 (2 weeks, 6 weeks and 6 months) were tested by hand against rounding bounds and are consistent, but they were not sealed. The Table 2 additive differences with confidence intervals were not run as checks because the paper states that those intervals come from 1000 bootstrap samples with the bias-accelerated procedure, so asymmetric intervals are an expected result.

Rows that sit near a threshold. The 12-month odds ratio 2.6 (1.3 to 5.0) has a derived geometric mean of 2.550, which differs from the printed 2.6 by 0.0505. That is just beyond one half-unit, but the feasible range of the geometric mean under rounding of the two limits (2.488 to 2.611) overlaps the printed estimate range (2.55 to 2.65), so the row is consistent and was sealed. The 12-month odds ratio 2.0 (1.0 to 3.7) differs from its derived geometric mean (1.924) by 0.077, and the feasible range of its geometric mean (1.862 to 1.984) overlaps the printed estimate range (1.95 to 2.05).

Two errors in the printed table that no check covers. Table 2 gives the 12-month PTED median for the quality-of-life visual analogue scale as 76.5 with an interquartile range of 61.8 to 68.8, so the printed median lies above its printed upper quartile. Table 2 gives the 2-week open microdiscectomy SF-36 mental component median as 42.7 with an interquartile range of 42.9 to 53.4, so the printed median lies below its printed lower quartile. A median cannot lie outside its own quartiles, so at least one printed number in each cell is wrong. None of the audit's check types tests the order of a median and its quartiles, so neither cell appears among the sealed checks, and the clean verdict does not extend to them. In each cell a change to one digit would restore the order (for example an upper quartile of 88.8, or a median of 47.7), which fits a transcription error, but the paper does not show which number is wrong. Both cells are secondary outcomes, and the primary leg-pain outcome does not use them.

Repeated values. The odds ratio tuple 1.2 (0.7 to 2.2) appears in two different 2-week rows, and 1.3 (0.7 to 2.4) appears at 2 weeks and 6 weeks in the satisfied-with-change row. In each case the counts and percentages differ, so no whole row is duplicated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a log-scale odds ratio with a symmetric interval, the geometric mean of the two confidence limits equals the estimate. Each printed value carries one decimal, so the estimate and each limit can differ from their true values by at most 0.05. Under those bounds, the geometric mean of the limits can take a range of values, and the printed estimate is consistent when that range overlaps the estimate's own rounding interval. For the four sealed 12-month rows, the derived geometric means are 2.698 for 2.7 (1.4 to 5.2), 1.924 for 2.0 (1.0 to 3.7), 2.592 for 2.6 (1.4 to 4.8) and 2.550 for 2.6 (1.3 to 5.0). The largest gap between a derived mean and its printed estimate is 0.077, for 2.0 (1.0 to 3.7).

The kernel flags a row only when three conditions all hold: the two rounding ranges do not overlap, the derived and printed values differ by more than the larger of 2.5 half-units (0.125 at one decimal) and 3 percent of the estimate, and the difference is at least 0.35 standard errors on the log scale. For all four sealed rows the rounding ranges overlap, so the first condition already fails and the result does not depend on the wider tolerance. A value that would reproduce a printed estimate exactly would need limits whose geometric mean equals that estimate; the 12-month rows already satisfy this within rounding, so no alternative denominator or model was required to explain them. The 613-patient denominator reconciles without any alternative exclusion beyond the one the paper declares.

## Falsification Checks & Alternative Explanations

Alternative explanation for the Table 3 position overage: one herniation counted in two categories. This is the paper's own footnote, and it accounts exactly for the one-case excess in the open microdiscectomy column, so the row was not counted.

Alternative explanation for the Table 1 herniation rows: multi-level herniations counted in more than one level. The column sums equal the group sizes exactly, which is consistent with one level per patient, but the paper does not state mutual exclusivity, so the rows were not counted as conservation checks.

Alternative explanation for the asymmetric 2-week leg-pain difference of minus 0.5 with interval minus 4.5 to 3.8: bias-accelerated bootstrap intervals on the linear mixed model. The paper states that method, so the asymmetry is expected and no check was run.

Alternative explanation for the repeated odds ratio tuples: coincidence at one-decimal precision. The counts and percentages in each repeated row differ, so the rows are not copies of one another.

Alternative explanation for the two median and interquartile range ordering violations: a typesetting or transcription error in the printed table. No printed value in the text or elsewhere in the table allows the correct value to be recovered. The printed cells are wrong as they stand, whatever the cause.

Sample-size paragraph. The text states an expected mean difference of 5 and a margin of 5.0 in the same sentence and labels the margin as the expected difference. A sample size of 306 cannot be recomputed from the stated inputs without knowing which quantity the authors used as the design difference, so the paragraph is recorded as ambiguous and was not checked.

## Limitations & Scope of Verdict

The verdict covers the JATS full text of this trial and the printed contents of Tables 1 to 3 and the abstract. The three figures were not used, and the supplementary material, the modified intention-to-treat analyses and the learning-curve sensitivity analyses were not read. The cached ClinicalTrials.gov record was not compared with the paper's registered primary outcome or analysis plan, so no statement is made about registry concordance.

REPRODUCED_CLEAN here means that seven substantive checks passed and that 98 printed count-percentage pairs reproduced. It is not a statement about whether the trial's conclusions are clinically justified, whether the non-inferiority margin of 5.0 is appropriate, or whether the statistical model was the best choice. It is also not a statement that every number in Table 2 is right: the two cells whose median lies outside its own interquartile range contain an error that this audit identified but could not test with a sealed check or correct. The sample-size paragraph remains ambiguous.
