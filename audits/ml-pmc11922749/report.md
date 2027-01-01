# Audit of PMC11922749: machine-learning prediction of checkpoint inhibitor efficacy

## Target Work & Canonical Source Anchors

The target is Yoo and colleagues' article "Prediction of checkpoint inhibitor immunotherapy efficacy for cancer using routine blood tests and clinical data" (Nature Medicine, 2025; DOI 10.1038/s41591-024-03398-5; PMCID PMC11922749). The canonical source is the JATS XML of the open-access article. The check uses only the main text and the figure legends that are present in that XML. Each check quotes that text through the verified quote locator.

![Mechanism of the audit: printed cohort counts and hazard-ratio intervals are checked against their own denominators and midpoints](diagrams/mechanism.svg)

The article has four Extended Data tables. In the cached XML, each one is an image reference with a caption and no cell text, so the cell values of Extended Data Tables 1 to 4 were not read. The image files were not retrieved. The article also lists supplementary files (Supplementary Figs. 1 to 8 and Supplementary Tables 1 to 3). These were not retrieved either, so no supplementary statistic is used here. The six main figures are image files and were not read. No value in this audit comes from a figure.

## Audited Claims & Verbatim Quotes

Four cohort paragraphs print counts with percentages for their most common cancer types: the MSK-I training and hold-out cohort (N = 2,035), the MSK-II cohort (N = 2,104), the MSK non-ICI cohort (N = 6,629) and the MSHS cohort (N = 1,159). Each printed count was compared with its printed percentage. Each paragraph also prints the cohort size, either in the same paragraph or, for the MSK non-ICI cohort, in the Results introduction. That size is the denominator of the check. The quotes are the printed sentences, for example "NSCLC ( n = 666, 32.73%)" in the MSK-I paragraph, with "Of 2,035 patients, the median age" as the denominator locator.

Five hazard ratios with 95% confidence intervals are printed in the Results: 0.25 (0.18 to 0.34) and 0.48 (0.37 to 0.63) in the hold-out paragraph, 0.38 (0.34 to 0.43) in the MSK-II paragraph, and 0.25 (0.18 to 0.34) and 0.41 (0.33 to 0.50) in the MSHS paragraph. Each is checked by the log-scale midpoint rule, using the printed ratio and the printed interval limits.

The cohort-size arithmetic in the text was also checked by hand. The training and hold-out sizes add to 2,035 (1,628 + 407). The therapy counts add to 9,745 (3,793 + 5,253 + 72 + 627). The four cohort sizes add to 9,745 (2,035 + 2,104 + 4,447 + 1,159). The hold-out and MSK-II sizes add to 2,511 (407 + 2,104). The ten trial sizes add to 4,447. The feature counts also reconcile: 48 features (2 + 8 + 15 + 23), 13 removed, 47 with under 30% missing, 7 excluded, and 40 tested (15 + 23 + 2). These sums are count-only and were not sealed as checks.

## Deterministic Forensic Verification

Nine checks were run and sealed. Four are contingency checks in reported-percentages mode, one per cohort, with 20 printed percentages in total (5 per cohort). Five are log-scale hazard-ratio midpoint checks. All nine passed. Each of the nine counts as substantive.

For the contingency checks, each printed percentage was recomputed as its count divided by the printed denominator and then rounded to the printed decimals. The results were 32.73, 11.25, 10.32, 8.26 and 5.45 for MSK-I; 35.88, 7.41, 7.32, 7.18 and 6.51 for MSK-II; 17.50, 16.96, 12.37, 11.36 and 8.16 for MSK non-ICI; and 26.23, 24.25, 11.04, 8.11 and 5.69 for MSHS. All 20 reproduce at the printed decimals. The exact quotients are listed in the counterfactual summaries. The "most abundant" lists are not partitions of their cohorts, so no totals or p values were entered.

For the hazard-ratio checks, the log-scale midpoint of each printed interval (the square root of the product of its limits) rounds to the printed ratio in all five cases. The computed midpoints are 0.2474 (rounds to 0.25), 0.4828 (0.48), 0.3824 (0.38), 0.2474 (0.25) and 0.4062 (0.41). Those two 0.25 values correspond to the hold-out and MSHS paragraphs. They are separate cohorts, and the identical printed values were recorded as an observation, not as a finding.

One further hazard ratio, 0.16 (0.14 to 0.19) in the MSK-II paragraph, was checked by hand. Its midpoint is 0.1630 and rounds to 0.16. Its interval width is exactly 0.05, which is the containment-only limit, so no check was sealed for it and it is not counted.

Rows run: 25 in the nine sealed checks (20 percentages and 5 hazard-ratio midpoints), plus 1 hand-checked hazard ratio that was not sealed. Rows passed: 25 of 25 sealed rows, and the hand-checked ratio also reproduces. Rows sealed: 9 checks. The count of checks in the verification output is stated in the reply to the caller and matches the checks list in proof.json. The text checks listed under "Audited Claims" were not sealed because they are count-only sums. The following rows were not checked by any kernel: the clinical-benefit risk-group percentages (55.96%, 28.64%, 12.12%; 65.09%, 52.20%, 32.89%), the P values that accompany them, and all AUC values.

## Counterfactual Mechanism & Sensitivity Analysis

For the cohort percentages, the check asks whether the printed counts and denominators reproduce the printed percentages. If another denominator were used, the percentages would not reproduce at the printed decimals. For example, 1,160 out of 6,629 gives 17.4989 and rounds to 17.50, while 1,160 out of 6,600 would give 17.5758 and round to 17.58. The printed value therefore fixes the denominator to 6,629 for the non-ICI paragraph. The same reasoning fixes 2,035 for MSK-I, 2,104 for MSK-II and 1,159 for MSHS.

For the hazard ratios, a midpoint that differs from the printed ratio by more than its rounding allowance would indicate an asymmetric interval or a transcription difference. None of the five intervals shows that pattern. The largest difference between a computed midpoint and its printed ratio is 0.0038 (0.4062 against 0.41), which is inside the half-unit of 0.005 at two decimals. The other four differences are 0.0024 to 0.0030.

The sensitivity of the verdict to the unverified items is limited. The AUC values are the headline of the paper, and none of them could be recomputed from the text. A different AUC at the printed precision would not change the percentage and hazard-ratio results reported here. The verdict is therefore a clean reproduction of the checkable arithmetic and does not extend to the predictive performance claims.

## Falsification Checks & Alternative Explanations

Each check carries a methods or design quote. For the cohort percentages, the quote describes the clinical variables collected from the cohort, or the MSK non-ICI cohort statement. For the hazard ratios, the quote names the Cox proportional hazards model, which is the usual source of log-scale intervals. The checks were not sealed if the paper named an adjusted, exact or bootstrap interval method, because the midpoint rule does not apply to those. The Methods name only Cox proportional hazards and Kaplan-Meier methods for the ratios, so the midpoint rule was applied.

An alternative explanation for a failed percentage would be a smaller denominator, such as an exclusion of patients with missing data. No failed percentage arose, so that alternative was not needed. Another alternative would be that the cancer-type lists are incomplete. That would not change the printed percentages, because each percentage uses the cohort size as its denominator.

The paragraph containing the cancer-type list for the MSK non-ICI cohort sits under the MSK-II heading in the cached XML. The paragraph also prints 2,912 males (43.93%), which can only be a count from the 6,629-patient non-ICI cohort. The check therefore uses 6,629 as the denominator. This placement was recorded as an observation and is not a discrepancy in the counts.

One hazard ratio and its interval are identical in two cohorts. The value 0.25 with interval 0.18 to 0.34 appears in the hold-out paragraph and in the MSHS paragraph. The two cohorts are described as separate groups, so identical values are possible. The repeated value was not sealed as a finding, because no kernel check fails on it.

The abstract gives TMB median AUC(t) values of 0.503 and 0.543 and a TMB clinical-benefit AUC of 0.573 in the second internal test set. These values appear only in the abstract of the cached XML. The results print the hold-out TMB clinical-benefit AUC of 0.546, which matches the abstract. The abstract's three TMB values are not traceable to the main text in the cached XML, and they were not sealed, because no printed table or recomputation is available to test them.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic in the main text only. It does not cover the predictive performance of the model. The AUC and AUC(t) values, the clinical-benefit risk-group percentages and their P values (3.22 x 10^-11 and 2.35 x 10^-11, both Fisher exact tests), and the C-index values depend on patient-level predictions or counts that are not printed in the cached text. None of them was recomputed.

The Extended Data Tables 1 to 4 and the supplementary files were not available in the cached source. Their cell values, including the cohort characteristics and the trial information, were not checked. The verdict is therefore a reproduction of the printed main-text arithmetic, with two checks that cover 20 percentages and five hazard-ratio intervals.

The verification used a JATS XML rendering of the article. A difference between this rendering and the published PDF, for example in a superscript or a symbol, could change a printed number. The quotes were verified against the cached XML, and the values were compared with the same text.

The count of checks in the verification output is nine. Nine checks meet the two-check minimum for a clean verdict, and each of them is substantive.
