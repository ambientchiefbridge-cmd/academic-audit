# Audit Report: Full endoscopic versus open discectomy for sciatica: randomised controlled non-inferiority trial.

- Work ID: `clin-pmc8859734`
- Track: `clinical-trials`
- DOI: `10.1136/bmj-2021-065846`
- PMCID: `PMC8859734`
- Journal: BMJ (Clinical research ed.)

Correction (2026-12-23): this audit was first published as reproducing cleanly; it now records one confirmed discrepancy. Table 2 and the Results text print different upper quartiles for the same 12-month quality-of-life result (68.8 and 86.8). The first version saw that the table cell was impossible, but said that no check could cover it and that nothing in the text showed the correct value. Both statements were wrong: the text repeats the result with a possible range, and the two can be compared directly. The seven checks sealed earlier are unchanged.

## Target Work & Canonical Source Anchors

This audit covers a multicentre randomised controlled non-inferiority trial run at four hospitals in the Netherlands. The abstract reports 613 enrolled patients aged 18 to 70 years, with a predetermined set of 125 learning-curve cases in the percutaneous transforaminal endoscopic discectomy arm excluded from the primary analyses. The analysed groups are percutaneous transforaminal endoscopic discectomy (PTED, n=179) and open microdiscectomy (n=309). The primary outcome is self-reported leg pain on a 0 to 100 visual analogue scale at 12 months, against a non-inferiority margin of 5.0.

The printed tables cover baseline characteristics (Table 1), outcomes at 2 weeks, 6 weeks, 6 months and 12 months (Table 2), and surgical outcomes, complications and analgesic use on an intention-to-treat basis (Table 3). The canonical sources are the PubMed Central JATS full text, `pmc_pmc8859734` (SHA-256 `60c86731d661dd12b062c599126975ac92422d0fda1811811180dd11f3d2681e`), and the ClinicalTrials.gov record NCT02602093, `ctgov_nct02602093` (SHA-256 `9e52cdc52738f2991d89a24de375cc33f5ce38b8c06a7d31a8bfe3940cb501cf`). The registry record was cached but was not compared with the paper's registered outcomes in this pass, so no `registry_diff` check was run.

## Audited Claims & Verbatim Quotes

Four groups of printed values were audited. The first is the baseline and surgical count tables, where each count and its printed integer percentage were recomputed against the printed denominator. The second is the set of 12-month adjusted odds ratios for the four dichotomised Likert outcomes in Table 2. The third is the denominator statement that 613 enrolled patients split into 179 PTED patients analysed, 309 open microdiscectomy patients analysed and 125 excluded learning-curve cases. The fourth is the set of 12-month secondary outcomes that the Results text repeats from Table 2.

For the PTED group at 12 months, Table 2 prints the quality-of-life score as "76.5 (61.8-68.8)". The Results text prints "76.5 (interquartile range 61.8-86.8)".

The methods sentence on the odds ratios reads "We used logistic mixed models to analyse the dichotomised Likert-type scales." The Table 2 footnote states that for Likert scales "proportions are shown with odds ratio, adjusted for centre". The verbatim source locator for every sealed check is stored in `proof.json`, and each locator was produced by `desk.py quote` against the cached JATS text.

Values in this report are labelled as follows. Printed values are the numbers in the paper's tables and text. Derived values are the percentages, geometric means and rounding bounds computed by the audit. No value was read from a figure image; the three figures were not used.

## Deterministic Forensic Verification

Count-percentage pairs: 98 printed pairs were recomputed as count divided by the printed denominator, rounded half-up to the printed integer. The pairs cover the binary rows of Table 1 (denominators 179 and 309), the four Table 2 proportion rows in both arms at each of four time points (printed denominators 169, 170, 163 and 168 for PTED and 240, 249, 235 and 245 for open microdiscectomy), and the Table 3 count rows (denominators 171 and 249, and the printed analgesic-use denominators of 169, 241, 163, 236, 168 and 244). Result: 98 computed, 0 mismatches. Pairs printed as "<1" were not tested because the printed bound carries no integer.

Eight checks are sealed. Checks 1 to 7 have verdict REPRODUCED_CLEAN, and check 8 has verdict CLAIM_CONSISTENCY_MISMATCH.

1. Table 3 timing of mobilisation, columns 171 and 249: the printed category counts sum to each column total and the four integer percentages reproduce (derived 100, 84 and 16).
2. Table 3 day of discharge, columns 171 and 249: the category counts sum to each column total and the five integer percentages reproduce (derived 94, 6, 6, 92 and 2).
3. to 6. Table 2, 12-month odds ratios: 2.7 (1.4 to 5.2) for recovered from symptoms, 2.0 (1.0 to 3.7) for recovered from leg pain, 2.6 (1.4 to 4.8) for satisfied with change, and 2.6 (1.3 to 5.0) for satisfied with result. For each, the geometric mean of the two printed limits is derived and compared with the printed estimate, with every printed value allowed its half-unit (0.05) rounding range. Derived geometric means are 2.698, 1.924, 2.592 and 2.550 respectively.
7. Denominator reconciliation: 613 enrolled equals 179 plus 309 plus 125 declared excluded learning-curve cases, which is an exact match with no residual.
8. 12-month PTED quality of life, Table 2 against the Results text (`claim_consistency`, matched mode): the median (76.5) and lower quartile (61.8) agree, and the printed interquartile ranges do not (61.8-68.8 against 61.8-86.8). The upper quartiles differ by 18.0 points, against a combined rounding allowance of 0.1. Impact: does not affect the headline. Severity: tier 2, table arithmetic.

The sealed check compares the two ranges as printed. A numeric comparison of the upper quartiles, 68.8 and 86.8, returns the same mismatch. The other 12-month results repeated in the text (leg pain, Oswestry Disability Index, back pain, the open microdiscectomy quality-of-life values, the SF-36 differences and the four odds ratios) agree with Table 2.

Rows run and not counted. The Table 1 herniation-level rows for PTED (179) and open microdiscectomy (309) sum exactly to their group sizes and their printed integer percentages reproduce. They were not counted as conservation checks because the paper does not state that the level categories are mutually exclusive. The Table 3 position-of-herniation rows sum to 171 for PTED, but to 250 for open microdiscectomy against a printed group size of 249. The paper's footnote states that one herniation was both intraforaminal and extraforaminal, which accounts for the one-case excess; the row was not counted. The remaining 12 odds ratios in Table 2 (2 weeks, 6 weeks and 6 months) were run through the same odds-ratio check and are consistent within rounding; they are not among the sealed checks. The Table 2 additive differences with confidence intervals were not run as checks because the paper states that those intervals come from 1000 bootstrap samples with the bias-accelerated procedure, so asymmetric intervals are an expected result.

Rows that sit near a threshold. The 12-month odds ratio 2.6 (1.3 to 5.0) has a derived geometric mean of 2.550, which differs from the printed 2.6 by 0.0505. That is just beyond one half-unit, but the feasible range of the geometric mean under rounding of the two limits (2.488 to 2.611) overlaps the printed estimate range (2.55 to 2.65), so the row is consistent and was sealed. The 12-month odds ratio 2.0 (1.0 to 3.7) differs from its derived geometric mean (1.924) by 0.077, and the feasible range of its geometric mean (1.862 to 1.984) overlaps the printed estimate range (1.95 to 2.05).

Order of medians and quartiles. A median cannot lie outside its own quartiles, and every median in Tables 1 to 3 was compared with its printed range. Two cells in Table 2 fail. The first is the quality-of-life cell in check 8, where the median of 76.5 lies above the printed upper quartile of 68.8. The range in the text, 61.8 to 86.8, contains the median, so the table value is the one in error. The second is the 2-week open microdiscectomy SF-36 mental component score, printed as 42.7 with an interquartile range of 42.9 to 53.4, so the median lies below its lower quartile. At least one number in that cell is wrong. The audit's check types do not test this ordering, and the text does not repeat the values, so this second error is reported here without a sealed check. Changing one digit would restore the order (for example a median of 47.7 or a lower quartile of 32.9), but the paper does not show which number is wrong. Both cells are secondary outcomes, and the primary leg-pain outcome does not use them.

Repeated values. The odds ratio tuple 1.2 (0.7 to 2.2) appears in two different 2-week rows, and 1.3 (0.7 to 2.4) appears at 2 weeks and 6 weeks in the satisfied-with-change row. In each case the counts and percentages differ, so no whole row is duplicated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the quality-of-life result, replacing the 68.8 in Table 2 with the 86.8 in the text removes the mismatch and puts the median inside its range. The two values contain the same digits with the first two exchanged, so a transposition in the table is the likely explanation. The between-group difference of minus 6.2 (minus 9.2 to minus 3.2) is printed identically in both places and comes from a mixed model of the scores, not from the printed quartiles, so the correction would not change it.

For a log-scale odds ratio with a symmetric interval, the geometric mean of the two confidence limits equals the estimate. Each printed value carries one decimal, so the estimate and each limit can differ from their true values by at most 0.05. Under those bounds, the geometric mean of the limits can take a range of values, and the printed estimate is consistent when that range overlaps the estimate's own rounding interval. For the four sealed 12-month rows, the derived geometric means are 2.698 for 2.7 (1.4 to 5.2), 1.924 for 2.0 (1.0 to 3.7), 2.592 for 2.6 (1.4 to 4.8) and 2.550 for 2.6 (1.3 to 5.0). The largest gap between a derived mean and its printed estimate is 0.077, for 2.0 (1.0 to 3.7).

The kernel flags a row only when three conditions all hold: the two rounding ranges do not overlap, the derived and printed values differ by more than the larger of 2.5 half-units (0.125 at one decimal) and 3 percent of the estimate, and the difference is at least 0.35 standard errors on the log scale. For all four sealed rows the rounding ranges overlap, so the first condition already fails and the result does not depend on the wider tolerance. A value that would reproduce a printed estimate exactly would need limits whose geometric mean equals that estimate; the 12-month rows already satisfy this within rounding, so no alternative denominator or model was required to explain them. The 613-patient denominator reconciles without any alternative exclusion beyond the one the paper declares.

## Falsification Checks & Alternative Explanations

Alternative explanation for the Table 3 position overage: one herniation counted in two categories. This is the paper's own footnote, and it accounts exactly for the one-case excess in the open microdiscectomy column, so the row was not counted.

Alternative explanation for the Table 1 herniation rows: multi-level herniations counted in more than one level. The column sums equal the group sizes exactly, which is consistent with one level per patient, but the paper does not state mutual exclusivity, so the rows were not counted as conservation checks.

Alternative explanation for the asymmetric 2-week leg-pain difference of minus 0.5 with interval minus 4.5 to 3.8: bias-accelerated bootstrap intervals on the linear mixed model. The paper states that method, so the asymmetry is expected and no check was run.

Alternative explanation for the repeated odds ratio tuples: coincidence at one-decimal precision. The counts and percentages in each repeated row differ, so the rows are not copies of one another.

Alternative explanations for the quality-of-life mismatch: a different population, time point or type of interval. The median, the lower quartile, the comparison group's values and the between-group difference are the same in the table and the text, and the Table 2 footnote says that interquartile ranges are shown. None of these alternatives accounts for the difference, and none would allow a median above its own upper quartile.

Alternative explanation for the SF-36 mental component cell: a typesetting or transcription error in the printed table. No printed value elsewhere in the text or tables allows the correct number to be recovered. The cell is wrong as it stands, whatever the cause.

Sample-size paragraph. The text states an expected mean difference of 5 and a margin of 5.0 in the same sentence and labels the margin as the expected difference. A sample size of 306 cannot be recomputed from the stated inputs without knowing which quantity the authors used as the design difference, so the paragraph is recorded as ambiguous and was not checked.

## Limitations & Scope of Verdict

The verdict covers the JATS full text of this trial and the printed contents of Tables 1 to 3 and the abstract. The three figures were not used, and the supplementary material, the modified intention-to-treat analyses and the learning-curve sensitivity analyses were not read. The cached ClinicalTrials.gov record was not compared with the paper's registered primary outcome or analysis plan, so no statement is made about registry concordance.

The verdict is FINDING_CONFIRMED, and it rests on one quartile of a secondary outcome that differs between Table 2 and the text. The finding does not bear on the primary non-inferiority result. The seven clean checks and the 98 reproduced count-percentage pairs show that those printed values are internally consistent. They do not show whether the trial's conclusions are clinically justified, whether the non-inferiority margin of 5.0 is appropriate, or whether the statistical model was the best choice. The SF-36 mental component cell contains an error that this audit identified but could not test with a sealed check or correct. The sample-size paragraph remains ambiguous.
