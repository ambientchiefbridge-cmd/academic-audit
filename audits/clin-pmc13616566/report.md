# Audit Report: Short animated storytelling social contact videos and addiction stigma (three-country randomised trial)

- Work ID: `clin-pmc13616566`
- Track: `clinical`
- Registration: ClinicalTrials.gov NCT06705205
- Journal: eClinicalMedicine (CC BY-NC-ND 4.0)

## Target Work & Canonical Source Anchors

The audited article reports an online three-arm randomised controlled trial in the UK, USA and South Africa. Adults aged 18 to 49 were recruited through an online panel between July 10 and July 24, 2025. The primary outcome is stigma towards people with addiction, measured with the 18-item Attribution Questionnaire (AQ-18) immediately after exposure (T1) and two weeks later (T2). The canonical source is the PubMed Central JATS XML record `pmc_pmc13616566`, with the ClinicalTrials.gov record `ctgov_nct06705205` as a second pinned source. The supplementary tables (S1 and S2) and supplementary figure S1 are cited by the article but were not retrieved.

## Audited Claims & Verbatim Quotes

The Results state that 13,500 participants were recruited, of whom 13,397 (99%) completed T1, and give country totals of UK n = 4469, USA n = 4494 and South Africa n = 4434. Table 1 gives arm totals of n = 4495, 4505 and 4397 and categorical characteristics with a p-value for each. Table 2 gives T1 and T2 means and SDs for four outcomes with ANOVA p-values. The Results also report ratios of means for stigma, for example 0.91 at T1 with soundtrack, 0.94 at T1 without soundtrack, 0.96 at T2 with soundtrack and 0.98 at T2 without soundtrack. The registry record lists the same primary outcome and an enrolment count of 13,397 (ACTUAL).

## Deterministic Forensic Verification

Overall verdict: REPRODUCED_CLEAN. The bundle holds nine checks, and all nine pass. Two are denominator-conservation checks (supplement conservation) on the 13,397 participants who completed the first survey: one splits them by randomised arm (4,495, 4,505 and 4,397) and one by country (4,469, 4,494 and 4,434). Six more (chk-04 to chk-09) add the Table 1 location and gender counts within each arm and compare them with the printed arm total. The last (chk-03) compares the registered primary outcome and enrolment with the paper.

All eight conservation checks pass. The arm totals sum to 13,397, and the country totals sum to 13,397. The arm totals are the denominators for the printed Table 1 percentages. Each of the 126 categorical percentage cells in Table 1 was recomputed as count divided by its arm total, and every cell reproduces at the printed precision. The Location rows of Table 1 also reproduce the country totals in the Results text by arm (1466 + 1526 + 1503 = 4495, and so on).

The registry comparison (chk-03) found that the registered primary outcome is the AQ stigma scale at immediately post-intervention and two weeks, the same as the published primary outcome. The registered enrolment (ACTUAL) is 13,397, equal to the published analysed n.

Derived percentages from the printed counts reproduce: female 7,435 of 13,397 is 55.5% (printed 55%), employed 10,827 of 13,397 is 80.8% (printed 81%), beyond high school 11,835 of 13,397 is 88.3% (printed 88%), and T1 completion of 13,397 of 13,500 is 99.2% (printed 99%).

Row count. Nine checks were sealed. The other seven categorical blocks in Table 1 were added by hand in every arm, and each sums to its arm total. One hand-checked row, the baseline hopefulness p-value, does not reproduce and is unsealed. It is described under Falsification Checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding is sealed, so no counterfactual value is needed. For the Table 1 p-values, the Pearson and likelihood-ratio forms give the same two-decimal value in all nine blocks, so the test choice does not change any printed p-value.

For the T1 ANOVA p-values in Table 2, a one-way ANOVA computed from the printed means, SDs and Table 1 arm totals gives p below 1e-22 for every outcome, consistent with the printed <0.0001. The T2 p-values cannot be tested, because the T2 analysed n per arm is not printed.

## Falsification Checks & Alternative Explanations

The nine categorical p-values in Table 1 are not sealed. Their decimals are printed with a middle dot (for example "0·64"), which the kernel cannot bind as a number. Recomputed by hand from the printed counts, the Pearson p-values are 0.6366, 0.8486, 0.8249, 0.8767, 0.1284, 0.4602, 0.9873, 0.3956 and 0.8118, and each rounds to the printed value (0.64, 0.85, 0.82, 0.88, 0.13, 0.46, 0.99, 0.40, 0.81). The likelihood-ratio p-values agree at two decimals. The Table 1 note names chi-square tests. None of the nine fails.

The baseline hopefulness p-value in Table 1 does not reproduce by hand. The table note names analysis of variance for the continuous scores. The printed means (65·2, 65·5, 64·8), SDs (22·7, 22·5, 22·7) and arm totals give p = 0.34. Moving every mean and SD across its rounding range gives p from 0.24 to 0.46, and the table prints 0·22 (derived). Fewer respondents on this item would generally raise the recomputed p, not lower it, but the item-level n is not printed. This row is unsealed because its values are middle-dot decimals, which cannot be bound. It is a baseline comparison and does not enter the primary result. The other three baseline rows are consistent within rounding: stigma 0.32 (printed 0·32), warmth 0.92 (range 0.81 to 0.98, printed 0·90), and optimism, where rounding of the means leaves almost any p possible (printed 0·72).

The 126 Table 1 percentage cells are not sealed, for the same reason. All of them reproduce by hand, as stated above.

The Table 2 T1 ANOVA p-values are consistent with the printed means, SDs and arm totals (p below 1e-22 in each case, printed <0.0001). The T2 p-values (optimism 0.56, hopefulness 0.29) are not tested, because the T2 analysed n per arm is not printed and the means are printed to one decimal.

The published ratios of means are model-adjusted. The primary models use log-link Gaussian GLMs with country fixed effects, and the sensitivity models add baseline scores. The raw ratios of the Table 2 arm means reproduce the printed ratios at two decimals: 76.7/84.0 = 0.913 (0.91), 79.1/84.0 = 0.942 (0.94), 82.3/85.9 = 0.958 (0.96), 84.0/85.9 = 0.978 (0.98), 57.5/52.2 = 1.10 (1.10) and 56.4/52.2 = 1.08 (1.08). Adjusted estimates cannot be reproduced from printed means, so these ratios are not sealed.

The registry start date (actual start 2025-07-03) precedes the paper's statement that enrolment began on July 10, 2025. The registry field and the paper's enrolment description may use different definitions. This is a timing observation, not a kernel discrepancy, and it is not sealed. The registry was last updated 2025-09-01, after the primary completion date of 2025-08-22. No amendment is disclosed in the paper, and no archived version was retrieved to compare.

The 92% T2 completion rate and the country-level T2 completion rates (91%, 90%, 94%) cannot be tested without T2 n's. The power calculation (Cohen's d = 0.1, 1500 per arm per country) depends on an unstated test and alpha and is not tested.

## Limitations & Scope of Verdict

The verdict covers the arm and country denominators of Table 1 and the Results text, the location and gender counts within each arm, and the registry comparison of primary outcome and enrolment. The nine categorical p-values, four baseline-score p-values and 126 percentage cells in Table 1 were checked by hand and are not sealed. It does not cover the adjusted ratios of means, the T2 analyses, or the supplementary material, which was not retrieved. The Table 1 p-values and percentages were checked by hand rather than by the kernel, because the middle-dot decimals cannot be bound. The dataset is stated to be available on request and was not retrieved. Nothing in this bundle addresses the clinical conclusions beyond the printed numbers.
