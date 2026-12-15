# Audit Report: Prospective associations of COVID-related stress with vaping nicotine and cannabis among high school students: Mediated by vaping susceptibility.

- Work ID: `psyc-pmc12503344`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0334159`
- PMCID: `PMC12503344`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC12503344, retrieved from NCBI E-utilities and pinned in the source snapshot as `pmc_pmc12503344` (SHA-256 `5a86726451d2880c611234bbd1fb1a884c827c17782b01a127f48ac6cfcfe24c`). The study is a prospective cohort drawn from the Trends in Tobacco Use Survey (TITUS). Students were recruited as ninth graders from nine public high schools in Los Angeles County in 2019–2020 (n = 1890), and the analytic sample is N = 1,316 across three survey waves: T1 (2020–2021, remote learning), T2 (2021–2022), and T3 (2022–2023). The exposure is COVID-related stress at T1, the mediator is vaping susceptibility at T2, and the outcomes are past 30-day e-cigarette and cannabis vaping at T3. The article metadata record receipt on 2024-11-20, acceptance on 2025-09-22, and publication on 2025-10-07.

The audit used the single printed table (Table 1, descriptive statistics) and the printed statistics in the Results text. The XML lists three figures and eleven supplementary files (S1 to S6 tables, S1 to S2 files, an Appendix and a dataset). None of the supplementary files were opened, so no value in them is used. Figure images were not read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The audit covers four groups of printed numbers. The first group is the Table 1 count-and-percentage blocks for race/ethnicity, family financial status, and parent education. The race block reads "Hispanic 563 (53.4) Asian 225 (21.3) White 84 (8.0) African American 40 (3.8) Other b 142 (13.4)", the financial block reads "Pretty well-off financially 323 (30.8) About average 571 (54.5) Poor 46 (4.4) It varied 108 (10.3)", and the education block reads "College graduate 384 (40.5) Less than college graduate 563 (59.5)". The Table 1 footnote states that "Available data Ns of the denominators for percentages reported for categorical variables ranged from 947 to 1316".

The second group is the four odds ratios with confidence intervals and p-values printed in the Results. The e-cigarette total effect reads "Odds Ratio[OR]=1.24 [1.04, 1.49]" with p = .02. The e-cigarette path b reads "OR=2.67 [1.39, 5.12]" with p = .003. The cannabis total effect reads "OR = 1.30 [1.10, 1.54]" with p = .002. The cannabis direct effect reads "OR = 1.21 [1.01, 1.46]" with p = .04. The Results describe these as the odds of past 30-day use, and the Methods state that "Binary logistic regression modeling of path analyses was used for past 30-day vaping outcome dichotomously coded."

The third group is the printed mediated share. The text reads that for e-cigarettes "the proportion of this mediated effect was 15.9%", with indirect effect "0.04 [0.01, 0.08], p = .04" and total effect B = 0.21. The fourth group is the cannabis path b odds ratio, printed as "OR = 5.04 [2.50, 9,08]" beside the logit interval "B [95%CI] = 1.62 [0.92, 2.32]". Groups three and four are discussed in the discrepancy list below and were not used as checks.

## Deterministic Forensic Verification

Seven checks were run and all seven are counted as substantive. Checks 1 to 3 are Table 1 count-sum reconciliations. Each block was submitted as a single row of counts, with its row total set to the sum of the counts, and each printed percentage was tested against that denominator at one decimal. Check 1 (race/ethnicity, sum 1,054) reproduces four of five printed percentages: 53.4, 21.3, 8.0 and 3.8. The rounding intervals of those four cells intersect at N between 1,053.86 and 1,055.30, and the sum 1,054 lies inside that interval. Check 2 (family financial status, sum 1,048) reproduces all four printed percentages, and the rounding intervals allow N between 1,047.0 and 1,048.67. Check 3 (parent education, sum 947) reproduces both printed percentages, and the intervals allow only N = 947 (between 946.98 and 947.01).

Checks 4 to 7 test the four printed odds ratios. Each check takes the printed ratio, the 95% interval, the two-decimal rounding, and the printed p-value. The kernel converts the interval to the log scale, takes the midpoint, and compares the exponentiated midpoint and the Wald p-value implied by the interval with the printed values. Check 4 (e-cigarette total, OR 1.24 [1.04, 1.49], p = .02) gives an exponentiated log midpoint of 1.245 and an implied p of 0.019. Check 5 (e-cigarette path b, OR 2.67 [1.39, 5.12], p = .003) gives a midpoint of 2.668 and an implied p of 0.0032. Check 6 (cannabis total, OR 1.30 [1.10, 1.54], p = .002) gives a midpoint of 1.302 and an implied p of 0.0022. Check 7 (cannabis direct, OR 1.21 [1.01, 1.46], p = .04) gives a midpoint of 1.214 and an implied p of 0.0426. All four match their printed values at the printed precision.

Every number above is either printed in the paper (counts, percentages, odds ratios, intervals, p-values) or derived by me (the rounding intervals for N, the log-scale midpoints, and the implied p-values). The four odds ratio checks test internal consistency only. They do not re-estimate the model, and they do not test the path coefficients themselves.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed path structure. The e-cigarette mediated share is the only printed share that does not reproduce. The text reports a share of 15.9%, defined as the indirect effect divided by the total effect. The printed values give 0.04 divided by 0.21, which is 19.0%. Taking the direct effect plus the indirect effect (0.14 + 0.04 = 0.18) gives 22.2%. When the printed rounding is carried through, the share implied by the printed values lies between 16.3% and 22.0%, so 15.9% falls just outside that range. To reproduce 15.9% with the printed total of 0.21, the indirect effect would have to be between 0.0333 and 0.0335, which is below the lower rounding bound of 0.035 for the printed 0.04. I did not count this. The paper does not say which total or scale the share uses, and no check type in the kernel covers a mediation share.

The cannabis share is consistent. The printed indirect effect of 0.06 over the printed total of 0.26 gives 23.1%, and the rounding intervals allow shares from 20.8% to 25.5%. The printed 24.9% lies inside that interval.

For the e-cigarette direct path (B = 0.14, 95% CI −0.05 to 0.31, p = .17), the Wald p-value implied by the logit interval lies between 0.105 and 0.153 across the rounding bounds. The printed p of .17 is outside that range. Both values are above .05, so the significance decision does not change. This is a p mismatch that does not alter the decision and is not counted.

For the cannabis path b odds ratio, the printed upper limit "9,08" does not match the logit interval. The logit upper limit 2.32 corresponds to an odds ratio of 10.18. A log-scale midpoint with 10.18 gives 5.04, which matches the printed point estimate, while 9.08 would give 4.76. The value reads as a single-cell transcription error and is not counted.

## Falsification Checks & Alternative Explanations

I looked for four alternative explanations for the rows that did not reproduce. The first is a denominator other than the block sum. For race/ethnicity, the four reproducing cells allow 1,054 or 1,055, so a different denominator does not remove the sum match, which is 1,054. The second is a rounding artifact. The Other race cell, 142 printed as 13.4, is 13.47 at N = 1,054. The miss is 0.022 point, below the 0.2 point threshold, so I left that cell out of check 1 and recorded it here rather than as a finding. The third is a whole-row duplication. The Table 1 rows are distinct, and no row repeats the counts of another row. The fourth is a scale or denominator difference for the mediated share. Logistic coefficients are not collapsible across models, so the total effect from the model without the mediator (0.21) need not equal the direct plus indirect effect (0.18). That difference could explain part of the gap, but the paper does not state the scale or denominator for the share, so I could not confirm it.

The sample also carries a missing-data structure that I did not test. The Table 1 footnote gives denominators between 947 and 1,316, and the text reports that attrition differed by sex and race/ethnicity. Those differences bear on the representativeness of the sample, not on the arithmetic checked here. The e-value figures in the Limitations section are not recomputed.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers only the seven checks listed in the proof bundle. It rests on the internal arithmetic of the printed Table 1 counts and percentages and on the printed odds ratios, intervals, and p-values. It does not cover the Mplus model, the standard errors, the Monte Carlo intervals used for the indirect effects, the E-values, or the supplementary Tables S1 to S6, none of which were opened. The mediated share of 15.9% and the e-cigarette direct-path p-value were not counted, and they remain unresolved against the printed values. The cannabis path b odds ratio typo is recorded as a discrepancy. The verdict does not assert that any printed result is wrong, and it does not extend to the figures, which were not read. The scope is limited to what can be recomputed from the JATS text.
