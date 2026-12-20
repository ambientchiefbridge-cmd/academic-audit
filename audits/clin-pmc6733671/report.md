# Audit Report: Effects of a Mobile Health Intervention to Promote HIV Self-testing with MSM in China: A Randomized Controlled Trial.

- Work ID: `clin-pmc6733671`
- Track: `psych-behavior`
- DOI: `10.1007/s10461-019-02452-5`
- PMCID: `PMC6733671`
- Journal: AIDS and behavior (2019)
- Trial registration: NCT03569462


## Target Work & Canonical Source Anchors

The target is a pilot randomized controlled trial of a WeChat-delivered HIV self-testing and prevention program (WeTest) among men who have sex with men in Hefei, China. Of 193 men screened, 100 met the criteria. Participants were randomized 50 to intervention and 50 to control, and outcomes were self-reported at baseline and at six months. The canonical source is the PMC JATS full text, and the trial is registered as NCT03569462. Precheck reported 3 tables, 1 figure, no supplement files, no retracted references, and no flagged NHST, fabrication, or regression leads. All values used in the checks are printed in the JATS tables. No figure image was read for any value.

## Audited Claims & Verbatim Quotes

The audit covers the baseline and follow-up 2x2 comparisons in Table 1 (occupation) and Table 2 (any HIV test, oral HIV self-test use, trust in the oral self-test, photo submission, and trust at follow-up), together with the Wilcoxon rank-sum Z values for the times-of-HIV-test row in Table 2. The methods state that categorical baseline differences were described using Chi square tests and that ordinal differences were described using the Wilcoxon rank-sum test, quoted verbatim as "described using Chi square tests" and "Wilcoxon rank-sum test". The Table 2 rows are quoted from the JATS table block, including "Any HIV Test Yes 31 (62.0) 29 (58.0) 0.17 0.68 46 (92.0) 34 (68.0) 9.00 < 0.01" and "Times of HIV test received 0 19 (38.0) 21 (42.0) - 0.35 0.73 4 (8.0) 16 (32.0) - 2.91 < 0.01".

## Deterministic Forensic Verification

Method. Each 2x2 table was tested with an uncorrected Pearson chi-square, which is the variant the methods describe. The Wilcoxon statistic was recomputed from the grouped counts as a Mann-Whitney U with a normal approximation and tie correction. All computations were run outside the kernel first and then sealed through the kernel.

Rows sealed: 10 checks, all reproducing. Eight contingency checks: Table 1 occupation (chi-square 4.88 recomputed as 4.88, p = 0.027, printed 0.03); Table 2 baseline any HIV test (chi-square 0.17, p = 0.683, printed 0.68); baseline oral self-test (1.77, p = 0.183, printed 1.78 and 0.18); baseline trust (1.07, p = 0.300, printed 0.30); follow-up any HIV test (9.00, p = 0.003, printed below 0.01); follow-up oral self-test (11.77, p = 0.0006, printed below 0.01); follow-up photo submission (40.96, p below 0.0001, printed below 0.01); follow-up trust (5.69, p = 0.017, printed 0.02). Two Wilcoxon checks: baseline |Z| = 0.35, p = 0.727, printed 0.35 and 0.73; follow-up |Z| = 2.91, p = 0.004, printed 2.91 and below 0.01.

Percentages. Every printed percentage in Table 1 and in the Table 2 rows other than those listed below was recomputed from its printed count and denominator and matches to one decimal place.

Discrepancies listed and not counted:

1. Table 2, baseline casual or commercial partner condom use, control group: the counts 9 (23.1) and 29 (76.9) are printed against a row total of 38. Nine over 38 is 23.7 percent and 29 over 38 is 76.3 percent. The printed percentages reproduce with a total of 39 and a count of 30 for "Not every time" (30/39 = 76.9). The printed chi-square of 1.28 reproduces with 29, so the chi-square and the percentage disagree. This is a single-cell discrepancy and is listed as such.

2. Table 2, baseline receptive anal sex condom use, intervention group: the counts 2 (6.5) and 29 (95.5) over a denominator of 31 give 6.5 and 93.5 percent. The printed 95.5 would make the two percentages sum to 102. This is a single-cell discrepancy and is listed as such.

3. Table 2, baseline main partner condom use, control group: 2 over 43 is 4.65 percent, printed 4.6. Table 2, baseline main partner condom use, control group "Not every time": 41 over 43 is 95.35 percent, printed 95.4. Both differ from the printed value by less than 0.2 points and are listed for transparency.

4. Table 1, sexual orientation: the printed chi-square of 1.04 (p = 0.31) differs from the recomputed chi-square of 0.93 (p = 0.33). The significance decision is unchanged.

5. Small chi-square rounding differences: Table 2 baseline oral self-test (1.77 recomputed, 1.78 printed), follow-up photo submission (40.96 exact, 40.97 printed), and follow-up main partner condom use (0.002 recomputed, 0.01 printed). The p-values match.

6. Enrolment flow: 193 men were screened and 100 met the criteria, so 93 were excluded. The listed reasons are 70, 2, 2, 3 and 8, which sum to 85. The text then describes 8 additional participants who tested HIV-positive at baseline and were excluded. Table 1 and the Results paragraph describe 100 enrolled participants with 50 per arm. These statements cannot all hold at once as written. The flowchart (Figure 1) was not read as an image, so it was not used to resolve this.

Table 3. The adjusted GEE estimates were checked only for internal consistency. For each row, the CI midpoint on the log scale matches the printed RR to within 0.01, and the chi-square implied by the CI matches the printed Wald chi-square to within about 0.06 in every row except the follow-up time row for insertive anal sex condom use. In that row the CI-implied value is 22.00 to 22.09 across the rounding range of the printed CI bounds, against a printed 22.38. The printed p-value (below 0.01) and the significance decision are unchanged, so this single discrepancy is listed and not counted. The other printed p-values match. These were recomputed outside the kernel and are not sealed as checks. The adjusted models themselves cannot be recomputed because individual-level data and covariate estimates are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how each printed count set reaches its chi-square and p-value, and how the single-cell percentage discrepancies sit outside that path. Changing the test variant would alter the results. A Yates continuity correction, for example, would move the follow-up oral self-test chi-square from 11.77 to 10.34 and the baseline any-test p-value from 0.68 to 0.84. The methods describe the uncorrected chi-square, so the uncorrected variant is the one sealed. The Fisher exact p-values agree with the sealed values for every follow-up row. For the baseline casual-partner row in discrepancy 1, the printed chi-square of 1.28 would be the value under a total of 38, which is the printed row total, while the printed percentages require a total of 39. The two printed values cannot both be correct under one denominator.

## Falsification Checks & Alternative Explanations

Benign alternatives tested: the uncorrected and continuity-corrected chi-square, the exact Fisher test, and the denominators implied by each printed percentage. Each sealed check reproduces under the uncorrected variant the methods describe, so no alternative is needed to pass a sealed check. The rows listed as discrepancies were not reproduced under the printed denominators, and for those rows the alternative denominator is the only explanation that reconciles the percentages with the counts. That explanation is stated as the implied count and is not used to pass or fail any check.

The enrolment discrepancy has two readings. If the eight HIV-positive participants were among the 93 excluded, the listed reasons would still sum to 85, so the discrepancy would remain, and the analysed sample of 100 would then conflict with the description of those eight as excluded after baseline testing. The paper does not state which reading applies.

## Limitations & Scope of Verdict

The verdict covers the ten checks above, which are the contingency and Wilcoxon statistics that the paper reports at printed precision. It does not certify the adjusted GEE estimates in Table 3, the efficacy claims, or the condom-use findings, which depend on adjusted models that cannot be recomputed from the printed summaries. The sample is a 100-person pilot with self-reported outcomes and a non-representative recruitment process, as the authors state. The supplementary files are absent from the source. The discrepancies above are listed as open items for the authors to address. They do not change the sealed statistics, but a reader should weigh the enrolment and single-cell percentage discrepancies when judging the descriptive tables.
