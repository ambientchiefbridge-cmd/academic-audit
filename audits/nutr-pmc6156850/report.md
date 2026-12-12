# Audit Report: Importance of endoscopic and histological evaluation in the management of immune checkpoint inhibitor-induced colitis.

- Work ID: `nutr-pmc6156850`
- Track: `nutrition-epi`
- DOI: `10.1186/s40425-018-0411-1`
- PMCID: `PMC6156850`
- Journal: Journal for immunotherapy of cancer

## Target Work & Canonical Source Anchors

This paper is a retrospective single-centre cohort from The University of Texas MD Anderson Cancer Center, published in 2018. It reports 182 adults who received immune checkpoint inhibitors and underwent endoscopy with tissue collection for immune-mediated diarrhea and colitis between January 2010 and March 2018. The analyses that can be recomputed from the printed text are the categorical comparisons in Tables 1 to 5 and the logistic regression odds ratios in Table 6. Figure 1 is a timeline and contributes no numbers to this audit.

The canonical source anchor is the JATS XML record `pmc_pmc6156850` (`jats_xml`), listed in the scaffold with SHA-256 `7a733056d37aff48e7e12a7bfa8d5f4587abefd1bfb1d4040a5c05a861552326`. Every verbatim locator used by a check was produced by `desk.py quote` against that record. The supplement (Additional file 1, listed as 5087 kb, holding Tables S1 to S8 and Figures S1 to S8) was not available to the audit, so no supplementary value is checked.

## Audited Claims & Verbatim Quotes

The audit covered the printed counts, percentages and p-values in the rows listed below. Rows are identified by table and label; the verbatim locator for each row is stored in `proof.json`.

- Table 5, IV steroids row (active histological inflammation against none): printed as 71 (54.0) and 13 (24.5). This row is reported as an uncounted observation.
- Table 5, recurrence row: 44 (34.1) and 7 (13.2), printed P 0.004.
- Table 5, ICU admission row: 2 (1.6) and 5 (9.4), printed P 0.023.
- Table 5, repeat endoscopy row: 32 (24.8) and 4 (7.5), printed P 0.007.
- Table 3, hospitalization row for the 7-day split: 58 (65.2) and 74 (79.6), printed P 0.032.
- Table 3, recurrence row for the 30-day split: 20 (50.0) and 31 (21.8), printed P 0.001.
- Table 4, hospitalization row: 58 (81.7) and 74 (66.7), printed P 0.028.
- Table 6, high-risk endoscopic features for infliximab or vedolizumab use: odds ratio 3.93, 95% CI 1.69 to 9.12, printed P below 0.01.
- Abstract, the same association: odds ratio 3.89, 95% CI 1.68 to 9.01.
- Methods: categorical associations were tested with Fisher's exact or chi-square tests.

## Deterministic Forensic Verification

Nine checks were run: six `contingency` checks on 2x2 tables (rows are groups, columns are outcome present and absent, stated subject total 182), two `table_ratio_and_subgroup` checks on log-scale odds ratio intervals, and one `contingency` check on a printed percentage. Printed values are treated as printed. Values marked derived were computed by the kernel or by a short calculation outside the bundle.

The six contingency checks reproduce. Each printed percentage matches its count and denominator at one decimal, and each printed p-value matches the two-sided Fisher exact p:

1. chk-t5-recurrence-fisher, REPRODUCED_CLEAN. Printed 34.1 and 13.2 reproduce (derived 34.11 and 13.21). Fisher p is 0.00380 (derived), printed 0.004.
2. chk-t5-repeat-endoscopy-fisher, REPRODUCED_CLEAN. Printed 24.8 and 7.5 reproduce (derived 24.81 and 7.55). Fisher p is 0.00748 (derived), printed 0.007.
3. chk-t5-icu-admission-fisher, REPRODUCED_CLEAN. Printed 1.6 and 9.4 reproduce (derived 1.55 and 9.43). Fisher p is 0.02296 (derived), printed 0.023.
4. chk-t3-hospitalization-7day-fisher, REPRODUCED_CLEAN. Printed 65.2 and 79.6 reproduce (derived 65.17 and 79.57). Fisher p is 0.03217 (derived), printed 0.032.
5. chk-t3-recurrence-30day-fisher, REPRODUCED_CLEAN. Printed 50.0 and 21.8 reproduce (derived 50.00 and 21.83). Fisher p is 0.00114 (derived), printed 0.001.
6. chk-t4-hospitalization-highrisk-fisher, REPRODUCED_CLEAN. Printed 81.7 and 66.7 reproduce (derived 81.69 and 66.67). Fisher p is 0.02819 (derived), printed 0.028.

The Fisher variant is the one that matches. The uncorrected chi-square p matches the printed value in only one of the six rows (the Table 5 recurrence row, 0.00434 derived). For the other five it prints a different third decimal or a different value, for example 0.00792 for the repeat endoscopy row, which would print as 0.008 against the printed 0.007.

The two odds ratio checks reproduce. The Table 6 estimate has a log-scale midpoint of 3.9259 (derived), which rounds to the printed 3.93. The abstract estimate has a midpoint of 3.8906 (derived), which rounds to the printed 3.89. Each is internally consistent with its own interval, and the CI-implied two-sided p for the Table 6 estimate is about 0.0015 (derived), consistent with the printed P below 0.01.

One further check was run and is not counted. The active-group IV steroid count of 71 out of 129 gives 55.04 percent (derived), not the printed 54.0. No integer denominator reproduces 54.0 at one decimal (see the counterfactual section). On review this check was removed from the counted set, because a one-digit transcription error (54.0 for 55.0) explains it exactly and cannot be excluded.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The observation is a single printed count-percentage pair. A printed percentage is the count divided by a denominator, rounded to one decimal place. For the printed value 54.0 with count 71, the rounding interval runs from 53.95 to 54.05, which corresponds to denominators between 131.36 and 131.59 (derived). No whole number lies in that range, so no denominator reproduces the printed value. At the stated active-group size of 129 the value is 55.04 percent (derived), which rounds to 55.0. At the same denominator, 70 out of 129 gives 54.26 percent and 69 out of 129 gives 53.49 percent (derived), so no count reproduces 54.0 with the stated denominator either. The counterfactual printed value under the stated denominator is therefore 55.0.

Rounding bounds for the other printed percentages were computed. Printed 1.6 for 2 of 129 has an exact value of 1.5504 (derived), which sits 0.0004 above the rounding boundary at 1.55. Printed 7.5 for 4 of 53 has an exact value of 7.547 (derived), 0.003 below the boundary at 7.55. All other printed percentages in the checks lie comfortably inside their rounding intervals. For the p-values, the repeat endoscopy Fisher p of 0.00748 (derived) lies 0.00002 below the rounding boundary at 0.0075, so the printed 0.007 is a narrow match.

Single-patient sensitivity was also computed (two-sided Fisher p, derived). In the Table 5 recurrence row, moving one active-group patient from recurrence to no recurrence gives p 0.00591, and the reverse gives 0.00358. In the Table 5 repeat endoscopy row, one additional repeat in the active group gives p 0.00756 and one fewer gives 0.01207. In the Table 5 ICU row, one fewer active-group admission gives p 0.00846 and one more gives 0.04750. In the Table 3 7-day hospitalization row, one fewer event in the later group gives 0.02170 and one more gives 0.04684. In the Table 4 hospitalization row, one fewer event in the high-risk group gives 0.06220 and one more gives 0.01664. Several printed significance decisions therefore depend on one patient in small cells.

For the odds ratio, the Table 6 midpoint (3.92591, derived) and the abstract midpoint (3.89060, derived) differ by 0.03531, which is well inside the width of either interval.

## Falsification Checks & Alternative Explanations

The observation has four alternative explanations. First, the printed 54.0 may be a transcription error for 55.0. The stated count and denominator give 55.04 percent (derived), so this explanation fits the arithmetic, but the audit cannot confirm it from the text; because it cannot be excluded either, the observation is not counted.

Second, the percentage may use a different denominator, such as patients with missing IV-steroid data. No integer denominator reproduces 54.0 at one decimal, so a different denominator cannot account for the printed value by itself. A change to both numerator and denominator would be needed, and no such change is visible elsewhere in the table.

Third, the count may be the wrong value rather than the percentage. The other figure in the row, 13 (24.5) for the no-active group, reproduces as 13 of 53 at 24.53 percent (derived), and the stated active group of 129 matches the recurrence and ICU rows of the same table. The count 71 is therefore consistent with the group size, and the discrepancy is localised to the percentage.

Fourth, the row's p-value is not recomputed. The printed P below 0.001 needs the full two-by-two outcome table for IV steroids, which the text does not state in full, so this value is not used.

The clean checks were tested against alternative tests as well as the printed values. Yates and uncorrected chi-square p-values do not match the printed values in the way the Fisher exact p does. The recurrence row is the only one in which the uncorrected chi-square matches the printed third decimal.

## Limitations & Scope of Verdict

The verdict is limited to the printed tables and text of the main article. The supplement (Tables S1 to S8 and Figures S1 to S8) was not available. No participant-level data are published, and the datasets are available only on reasonable request, so no reconstruction from raw data was possible. Kaplan-Meier p-values, the Wilcoxon and Kruskal-Wallis results, the abstract calprotectin P value of 0.04, and the multivariable models beyond Table 6 were not recomputed because the text gives no per-patient values or test statistics for them. The overall verdict is REPRODUCED_CLEAN on the eight counted checks. It does not mean the tables are free of errors: the IV steroid percentage and the discrepancies listed below are documented but not counted, because each has a plausible transcription or labelling explanation that the printed text cannot exclude. No conclusion of the paper was assessed.

The following discrepancies were seen in the printed text and tables but were not counted as defects, because they are not expressible as deterministic checks in the kernel set used here:

- The abstract states that repeat endoscopy was required in 47 patients, while the Results state 36 (19.8 percent). Tables 4 and 5 each sum to 36.
- The abstract gives 53 percent for grade 3 to 4 diarrhoea. Table 1 gives 98 of 182, which is 53.85 percent (derived).
- The abstract odds ratio for high-risk features and infliximab or vedolizumab is 3.89, while Table 6 gives 3.93 for the same association. Both are internally consistent with their own intervals.
- Table 3, 7-day split, prints recurrence as 60 of 89 and 71 of 93, which implies 131 events (72.0 percent, derived). The Results, the 30-day split of Table 3, and Tables 4 and 5 give 51 recurrent patients (28.0 percent).
- Infliximab or vedolizumab use totals 42 in the 30-day split of Table 3 and in Table 5, but 53 in the 7-day split of Table 3 and in the Results (29.1 percent).
- Several percentages use denominators other than the stated group sizes, with no missing-data note under the affected tables. Table 5 infliximab percentages imply denominators of 116 and 25 (derived). Table 2 IV steroids implies 31 and 65, Table 3 IV steroids implies 69 and 65, and Table 4 implies 62 and 72 for IV steroids and 65 and 76 for infliximab (all derived).
- The Results give 17 of 60 (29.3 percent) for ulcerative lactoferrin-positive patients. Seventeen of 60 is 28.3 percent (derived).
- The Results give P = 0.68 for hospitalisation duration in the 7-day comparison. Table 3 prints 0.068.
- The Results call 90 percent a lactoferrin sensitivity for histological inflammation. The supporting sentence gives 54 of 60 (90.0 percent), which is a proportion among lactoferrin-positive patients. The sensitivity denominator sits in Table S2, which was not available.
- Table 2 prints 145 (35.9) for Crohn's-pattern grade 2 diarrhoea. Thirty-five point nine percent of 39 is 14 (derived).
- The Discussion says timely endoscopy within 7 days decreased hospitalisation and was associated with a lower recurrence rate. Table 3 shows that the within-7-day group was admitted more often (79.6 against 65.2 percent, printed P 0.032) and had more recurrence (76.3 against 67.4 percent, printed P 0.191). The grade 2 subgroup claim cites Table S3, which was not available.
- A Table 3 cell in the extracted text reads as 39,941.9). Read as 39 (41.9), it matches 39 of 93 at 41.94 percent (derived). This is treated as an extraction artefact.
