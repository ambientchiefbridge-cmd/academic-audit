# Audit Report: Prognostic value of a left atrioventricular coupling index in pre- and post-menopausal women from the Multi-Ethnic Study of Atherosclerosis.

- Work ID: `nutr-pmc9719991`
- Track: `nutrition-epi`
- Journal: Frontiers in cardiovascular medicine (2022)
- PMCID: `PMC9719991`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC9719991, cached at audit time. The study is a cohort analysis of 2,087 women from the Multi-Ethnic Study of Atherosclerosis who had baseline cardiac magnetic resonance imaging and follow-up outcome data. The exposure is a left atrioventricular coupling index (LACI), the ratio of left atrial to left ventricular end-diastolic volume. Outcomes are atrial fibrillation, heart failure, coronary heart disease death and hard cardiovascular disease, analysed with Cox proportional hazards models over a mean follow-up of 13.2 years. The printed tables are Table 1 (baseline characteristics by event category), Table 2 (unadjusted and adjusted hazard ratios for the LACI and other cardiac parameters), and Table 3 (hazard ratios stratified by menopausal status and hormone-therapy use). The registration NCT00005487 is cited, and the ten supplementary files were not retrieved.

Group sizes used by the checks are printed in the text: 2,087 women, 415 pre-menopausal and 1,672 post-menopausal, 1,110 post-menopausal women using hormone therapy and 562 not using it, and 315 women with at least one event. The event categories (83, 176, 71 and 155) sum to the 485 events reported in the Results.

## Audited Claims & Verbatim Quotes

Claim A, primary result. Adjusted hazard ratio for the LACI per 1 SD: atrial fibrillation 1.70 (1.51-1.90); heart failure 1.62 (1.33-1.97); coronary heart disease death 1.36 (1.10-1.68); hard cardiovascular disease 1.30 (1.13-1.51). These four adjusted rows reproduce (see the deterministic section). Quote: "1.70 (1.51-1.90) < 0.001 0.82 (0.80-0.85)".

Claim B, Table 1 total and CHD-column percentages. Quote: "Education <High school 374 (21.1) 23 (27.7) 52 (29.5) 21 (29.2) 43 (27.7)".

Claim C, Table 1 age. Quote: "Age, years 53.6 ± 10.0 68.1 ± 8.6 69.4 ± 8.1 70.0 ± 8.2 66.0 ± 9.1". The Results give the whole cohort as "mean age 61.2 ± 10.1 years".

Claim D, LACI distribution. Quote: "Pre-menopausal women had a lower LACI than post-menopausal women (15.0 ± 7.0 vs. 18.2 ± 8.7%, p < 0.001)". The overall mean is quoted as "the mean LACI was 17.6 ± 8.0%".

Claim E, hormone-therapy comparison. Quote: "Among post-menopausal women, women using HT had a lower LACI than women not using HT (17.0 ± 9.0 vs. 18.8 ± 8.0%, p < 0.001".

## Deterministic Forensic Verification

Kernel runs. The hazard-ratio rows of Tables 2 and 3 were each run through the log-ratio midpoint test (72 rows: 56 in Table 2 and 16 in Table 3). Eleven rows fail: two in Table 2 (unadjusted atrial fibrillation, LACI and peak LA strain) and nine in Table 3. The remaining 61 rows pass. Table 1 was run through the contingency percentage test for every count and percentage pair (8 rows by 5 columns, 40 cells): seven cells in the CHD death column fail, and 33 pass. Table 1 education counts were summed for each column: two blocks are short of the printed n (no-event and AF columns) and are listed as unsealed below. The Table 3 group sizes were compared with the Results: both disagree. The Results' means and SDs were run through the subgroup conservation test for the three text comparisons listed above; all three fail, and the pre-/post-menopausal overall mean passes.

Counts from the verify output after the final seal: 27 checks in total. Twenty-three are FINDING_CONFIRMED (11 ratio rows, 7 CHD-column percentages, 2 Table 3 group sizes, 3 text means and SDs). Four are REPRODUCED_CLEAN (the adjusted primary hazard ratios for the four outcomes). Passing rows not sealed as separate checks: 61 of 72 ratio rows, and 33 of 40 Table 1 cells, which are recorded as explained in the examination inventory.

Leads. The leads scan returned one count-percentage lead, for the sentence "2,087 (58.0%)", which is 2,087 of 3,601 = 57.96%, a rounding case. It returned three estimate-versus-CI leads: the unadjusted atrial fibrillation LACI row (sealed), the unadjusted atrial fibrillation peak-strain row (sealed), and the Table 3 adjusted atrial fibrillation row with a point estimate outside its printed limits (sealed).

Sealed finding, Table 3 adjusted atrial fibrillation row. The printed estimate 1.68 lies above its own printed upper limit 1.58. Any interval that contains its estimate needs an upper limit of at least 1.675.

Sealed finding, ratio rows. For the ten other failing ratio rows, the geometric midpoint of the printed limits differs from the printed estimate by more than the kernel's tolerance, with a log-scale asymmetry z of 0.35 to 2.78 (the kernel flags at 0.35 or above when the intervals do not overlap after rounding). Each midpoint and gap is in the check's counterfactual summary.

Sealed findings, CHD death column of Table 1. Seven cells do not reproduce on the column n of 71: education <High school (21, printed 29.2%, exact 29.58%), high school and associate degree (38, printed 53.7%, exact 53.52%), college (12, printed 17.1%, exact 16.90%), hypertension (44, printed 62.4%, exact 61.97%), diabetes (17, printed 24.2%, exact 23.94%), smoking (12, printed 16.3%, exact 16.90%), and hypertension medication (39, printed 55.2%, exact 54.93%). Denominator search: the count 21 reproduces 29.2% only on 72, 12 reproduces 17.1% only on 70, and the other five cells reproduce on no integer denominator up to 2,087, so no single denominator explains the column.

Sealed findings, hormone-therapy group sizes. The Results give 1,110 post-menopausal women using HT and 562 not using it. Table 3 gives 1,110 for post-menopausal women without HT use. Table 3 also gives 977 for pre-menopausal women or post-menopausal women with HT use, while the Results counts for those groups sum to 415 + 1,110 = 1,525. The two checks show one disagreement from both sides: 415 + 562 = 977, so exchanging the two counts in one place would reconcile them.

Unsealed, education blocks. In the no-event column the three education counts sum to 1,762 against 1,772, and in the AF column to 175 against 176. Women may have left this item unanswered, and the paper prints no missing count or block total for it. The percentages reproduce on 1,772 and 176.

Sealed findings, text means. (i) The printed total mean age of 61.2 for 2,087 women cannot be reached: the 1,772 no-event women have mean 53.6, and even if all 315 event women were 84 years old, the weighted mean is 58.19. (ii) The overall LACI SD of 8.0 is below the pooled value of 8.48 implied by the pre-menopausal (15.0 ± 7.0, n = 415) and post-menopausal (18.2 ± 8.7, n = 1,672) group values; the feasible range after rounding is 8.43 to 8.54. (iii) The post-menopausal mean of 18.2 is not reproduced by the HT-user and non-user means as the Results pair them: 1,110 at 17.0 and 562 at 18.8 give 17.61. With the two counts exchanged, as in Table 3, the mean is 18.19 and reproduces, but the pooled SD is then 8.34 to 8.44 and the printed 8.7 fails the same test.

Hand checks, not sealed. The participant flow 2,248 - 21 - 77 - 63 = 2,087 reconciles. The 485 events equal the four outcome counts summed. The menopausal split 415 + 1,672 = 2,087, and the HT split 1,110 + 562 = 1,672, reconcile, with percentages 19.9, 80.1, 66.4 and 33.6 reproduced. The pre-/post-menopausal overall mean of 17.6 reproduces from 15.0 and 18.2 (17.56). The adjusted hazard ratios were tested as listed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks fall into three groups. The first group is the hazard-ratio rows in Table 2 and Table 3. Under the paper's stated Cox models, a Wald-type interval is symmetric on the log scale, so the printed estimate should sit at the geometric midpoint of its limits within rounding. The paper names no exact, profile or bootstrap interval, so the symmetric test applies. The midpoint gaps are listed in each check. The Table 3 adjusted atrial fibrillation row has an estimate outside its limits, which no symmetric or asymmetric method can produce.

The second group is the CHD-death column of Table 1. The printed counts and percentages were checked against the column n of 71. Seven cells fail, and the denominator search shows that no single integer denominator explains them. The counts, not the denominator, are the likeliest point of failure, but the paper does not allow this to be decided from the printed values alone.

The third group is the group sizes and mean arithmetic. The HT counts in the Results and in Table 3 are reversed relative to each other. The age and SD checks use printed means and group sizes only; the age check uses the upper bound of 84 years for the event women as the most favourable value.

Sensitivity. Using the midpoint test, the eleven failing ratio rows have gaps from the printed estimate of 0.02 to 0.32 on the ratio scale. The 2.05 (1.68-2.37) row in Table 2 (unadjusted heart failure, LACI) lies at a gap of 0.055 from its midpoint of 1.995, below the kernel threshold, and is recorded as unsealed. None of the sealed findings alters the four adjusted primary hazard ratios, which pass.

## Falsification Checks & Alternative Explanations

Alternative 1, asymmetric interval method. If the paper used profile-likelihood or bootstrap limits, the midpoint test would not apply. The Methods name only Cox models and say nothing about the interval method, so this alternative is not ruled out by the text. It would explain the ratio-row findings only if every flagged row used such a method. The adjusted primary rows, which pass, are consistent with the symmetric form, and the Table 3 estimate outside its limits cannot be explained by any interval method.

Alternative 2, denominator. For the CHD-column percentages, the column n of 71 was replaced by every integer up to 2,087 in turn. Denominators that reproduce a printed value exist only for two cells (72 and 70), and those cannot be used for the whole column.

Alternative 3, missing education. The Methods say 63 women with missing covariates were excluded, and education is an adjustment covariate, but they do not say which covariates were screened. Unanswered education items remain a possible explanation of the shortfalls of 10 and 1, so those blocks are unsealed.

Alternative 4, reversed hormone-therapy counts. If the Results exchanged the two counts (562 users and 1,110 non-users), Table 3 would be right, and the post-menopausal mean of 18.2 would also reproduce (18.19). The SD of 8.7 would then fail (8.34 to 8.44). If Table 3 has the labels reversed instead, the mean of 18.2 fails. The paper does not say which place is right, and under either reading at least one printed value does not reproduce.

Alternative 5, rounding. Each sealed finding was recomputed with the rounding bounds of its printed inputs. The age, SD and HT-mean checks fail under the full bounds; the ratio rows fail under the kernel's half-unit tolerance; the percentage cells fail at the printed precision.

Unsealed items. Table 2 unadjusted heart failure (2.05, 1.68 to 2.37) is a near-threshold midpoint row inside the kernel's tolerance. The two education blocks may contain unanswered items. Printed p values were compared by hand with a Wald p from each interval. Several differ, among them the adjusted CHD death row, 1.36 (1.10-1.68), printed as p < 0.001 in the Abstract and Table 2, where the interval gives 0.0034 to 0.0057, and the unadjusted hard CVD row for LV EDVi, 0.93 (0.81-1.06), printed as p = 0.45, where the interval gives 0.24 to 0.35. The paper does not name the test behind its p values, and a likelihood-ratio or score test can differ from a Wald test, so these are not deterministic. The C-statistics, NRI and IDI cannot be recomputed from printed values. The supplementary tables were not retrieved. The registration NCT00005487 was not compared with the report.

## Limitations & Scope of Verdict

The verdict rests on the printed tables and text. The raw MESA data and the supplementary files were not retrieved, so the derived group counts and the model fits cannot be checked against source data. The findings are arithmetic on printed values: hazard-ratio midpoints, percentages on printed counts, group sizes, and means and SDs of subgroups. The verdict does not claim that the underlying analysis was wrong, only that the printed values do not reproduce from one another under the stated conditions. The adjusted primary hazard ratios reproduce, and the headline status of the findings is unclear for the stratified Table 3 and the hormone-therapy statement, which depend on the Table 3 labels.
