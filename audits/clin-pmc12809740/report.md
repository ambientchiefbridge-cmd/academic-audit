# Audit Report: Botulinum toxin for endometriosis-associated chronic pelvic pain: a randomised, double-masked, parallel, phase 2 trial.

- Work ID: `clin-pmc12809740`
- Track: `clinical-trials`
- DOI: `10.1016/j.eclinm.2025.103740`
- PMCID: `PMC12809740`
- Journal: EClinicalMedicine

## Target Work & Canonical Source Anchors

- `pmc_pmc12809740` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12809740&retmode=xml` (SHA-256: `7565b990f670fa5ac2a0ab4b93c853a19fa209e5b1bd05f65d783f0756de211b`)
- `ctgov_nct01553201` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01553201` (SHA-256: `eb5b58bd8f132c720c7a212ace5f637768d2f25845d7c64e041b28be57fc826b`)

The target is a randomised, double-masked, parallel, phase 2 trial of intramuscular pelvic floor onabotulinumtoxinA (100 Units in 4 mL) against saline placebo in women with endometriosis-associated chronic pelvic pain and pelvic floor muscle spasm. The paper states that 30 women were randomised and that results are reported for 29 (15 in the botulinum toxin group, 14 in the placebo group). Recruitment ran from July 24, 2014 to May 8, 2018. The journal record shows receipt on 2025-08-17, acceptance on 2025-12-16 and publication on 2026-01-05. The primary outcome is a binary self-reported benefit at one month, analysed with Fisher's exact test. All numbers in this bundle come from the PMC JATS full text. The ClinicalTrials.gov snapshot is cached, but no check in this bundle depends on it.

## Audited Claims & Verbatim Quotes

Four claim groups were checked. Each quoted passage was extracted with `desk.py quote` and carries a verified source locator in `proof.json`.

1. Primary outcome, Abstract: "At 1 month, significantly more women in the toxin group reported benefit (11 (73%) of 15 vs 4 (29%) of 14; p = 0.027)."
2. Adverse events within one month, Results: "transiently worsened pelvic pain (2 (13%) of 15 in the BoNT group; 0 (0%) of 14 in the placebo group; p = 0.48) and mild urinary symptoms (3/15 (20%) in the BoNT cohort; 0/14 (0%) in the placebo cohort; p = 0.22)."
3. Table 1 (baseline characteristics): the count and percentage blocks for current pain medication, pelvic floor muscle spasm and Oswestry disability category, and the raw group means for age, BMI, duration of pelvic pain and pain rating score.

The Methods state that the primary endpoint was analysed with Fisher's exact test, and that categorical data were reported as frequency (percentage) with Fisher's exact tests for between-group comparisons. These sentences are the methods quotes attached to the contingency checks.

## Deterministic Forensic Verification

Checks sealed: 10 (chk-1 to chk-10), all REPRODUCED_CLEAN. Items recorded for review outside the sealed checks: 12, listed below.

- chk-1 (contingency, primary outcome). Table [[11, 4], [4, 10]] with row totals 15 and 14. The BoNT non-benefit count (4) and the placebo non-benefit count (10) are derived from the printed totals. Two-sided Fisher exact p recomputed as 0.0268, against the printed 0.027. The printed percentages 73% and 29% reproduce (11/15 = 73.3%; 4/14 = 28.6%).
- chk-2 (contingency, transient worsened pelvic pain). Table [[2, 13], [0, 14]]. Fisher p recomputed as 0.4828, against the printed 0.48. The printed 13% and 0% reproduce.
- chk-3 (contingency, mild urinary symptoms). Table [[3, 12], [0, 14]], using the printed count of 3. Fisher p recomputed as 0.2241, against the printed 0.22. The count question is listed under item 6 below.
- chk-4 (contingency, Table 1 current pain medication). Column sums 3, 9 and 17 reconcile to the group totals 15 and 14 (total 29). The printed percentages in the params reproduce.
- chk-5 (contingency, Table 1 pelvic floor muscle spasm). Row sums 6, 3, 12, 4 and 4 reconcile to totals 15 and 14 (total 29). The printed percentages in the params reproduce.
- chk-6 (contingency, Table 1 Oswestry category). Row sums 13, 13 and 3 reconcile to totals 15 and 14 (total 29). The printed percentages in the params reproduce.
- chk-7 to chk-10 (subgroup weighted-mean conservation, raw unadjusted means). Age (31.0 with n = 15, 30.7 with n = 14; pooled 30.9), BMI (26.5 and 25.2; pooled 25.9), duration of pelvic pain (12.4 and 10.6; pooled 11.5) and pain rating score (4.7 and 5.0; pooled 4.9). The unrounded weighted means are 30.855, 25.872, 11.531 and 4.845. Each lies within the rounding interval of its printed pooled mean when every printed subgroup mean is allowed its half-unit bound.

Sibling sweep for the count-sum checks. Every categorical block in Table 1 was summed, including blocks not sealed above: race (BoNT 10 + 3 + 1 + 1 = 15; placebo 14; total 24 + 3 + 1 + 1 = 29), hormonal treatment (23 = 11 + 12), Hispanic or Latino ethnicity (4 = 1 + 3), implanted bladder device (1 = 0 + 1), pelvic floor physical therapy (8 = 3 + 5), pain rating score at least 4 (20 = 9 + 11), menstrual pain (26 = 13 + 13, against the footnoted denominator of 28), non-menstrual pain (28 = 15 + 13), and coital pain in the sexually active subgroup (12 = 5 + 7), with avoided intercourse (1 = 1 + 0) and no coital pain (1 = 1 + 0). No column or row sum fails. Percentage misses are listed in items 3 to 5 below.

Items recorded for review outside the sealed checks. These are discrepancies the bundle rules place outside the checks. Each is given with its recomputed value.

1. Pain medication, p = 0.49 (3 of 13 against 1 of 13 with reduced use). The two-sided Fisher p recomputed as 0.593. One-sided Fisher gives 0.297 and uncorrected chi-square gives 0.277. Neither denominator variant (3/15 against 1/14; 3/13 against 1/14) reproduces 0.49. Both values are above 0.05, so the significance decision is unchanged.
2. Pain medication, p = 0.061 (12 of 13 against 8 of 13). The two-sided Fisher p recomputed as 0.160. One-sided Fisher gives 0.080 and uncorrected chi-square gives 0.063. The printed value is not reproduced by the stated Fisher test under any variant tried, and the result is non-significant under each.
3. Table 1, Asian and mixed race, total column: printed 1 (3.5). 1/29 is 3.45 and rounds to 3.4. The miss is 0.05 points, inside the 0.2-point tolerance.
4. Table 1, pelvic floor physical therapy, total column: printed 8 (27.5). 8/29 is 27.59 and rounds to 27.6. The miss is 0.09 points, inside the tolerance.
5. Table 1, implanted bladder device, total column: printed 1 (7.1). With n = 29 the value is 3.4. The printed 7.1 equals the placebo-column value (1/14), so the total cell is contradicted by the total n and by the other cells. This is a single-cell percentage typo.
6. Mild urinary symptoms: the text gives 3/15. Table 2 lists two distinct participants (BTX001 with dysuria; BTX024 with urgency and double voiding, two rows). With two participants the Fisher p is 0.4828, not 0.22. The printed count may count events rather than participants. Chk-3 uses the printed 3. Flagged for the orchestrator as a count-definition question.
7. Paired and between-group ODI results (change 0.3 with 95% CI -4.3 to 4.8, p = 0.90 in the BoNT group; change 2.6 with 95% CI -0.2 to 5.3, p = 0.066 in the placebo group; between-group change -2.3 with 95% CI -7.5 to 2.9, p = 0.37). A t statistic derived from each CI gives p between 0.870 and 0.909, between 0.054 and 0.071, and 0.372 respectively, all consistent with the printed values. The t statistic is derived, not printed, so no check was sealed.
8. Spearman correlations (baseline and nadir ODI, PRS and muscle counts). The sample size is not printed. The printed p values are consistent with n = 29; for example r = 0.38 gives p = 0.042 at n = 29 against 0.040 printed, and r = 0.52 gives 0.0038 against 0.0039. No check was sealed because n is not stated.
9. Discussion sentence: "Seventy-five percent of participants with no benefit after randomised injection had sustained benefit." The text-derived counts are 9 of 10 (placebo) and 2 of 4 (BoNT), which is 11 of 14 = 78.6%. The printed 75% is not an integer share of 14. Flagged for the orchestrator; no contingency form of this statement was run.
10. Results, open-injection benefit: "22 of 27 women reported benefit after open injection" is printed. The same section reports 7 of 14 placebo and 9 of 13 BoNT requesters with benefit at study end (16 of 27), and the Abstract reports 16 of those requesting open injection. The same section also states that nine of ten placebo participants without masked benefit had benefit with open injection, while 7 of 14 placebo requesters had benefit at study end. The time points may differ; the paper does not say. Flagged for the orchestrator.
11. Open-injection events, 3 of 15 (BoNT) and 3 of 14 (placebo) with p > 0.99. The recomputed Fisher p is 1.0, consistent with the printed value. The counts are printed as words ("Three"), so no numeric binding was available and no check was sealed.
12. Sample size: the Methods state 14 per group for 70% against 20% with two-sided alpha 0.05 and 80% power. The normal-approximation calculation gives 14.3 per group, which rounds up to 15. This is a design statement rather than a test statistic.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the sealed checks relate to the printed values. The primary outcome is the headline comparison, and its significance depends on a single count. Recomputing the primary Fisher test with the BoNT benefit cell set to 10 instead of 11 (10 of 15 against 4 of 14) gives p = 0.0656, above 0.05. Setting the BoNT benefit cell to 9 gives p = 0.139. Changing the placebo benefit count to 5 of 14 gives p = 0.066, and to 3 of 14 gives p = 0.009. The significance decision therefore rests on the printed counts in the BoNT benefit cell. These are sensitivity values computed from the printed table, not statements about what the trial recorded.

Rounding bounds: 11/15 has a printed percentage of 73%, whose rounding interval (72.5% to 73.5%) contains 73.3%. 4/14 has a printed 29%, whose rounding interval (28.5% to 29.5%) contains 28.6%. The percentages therefore reproduce within the printed rounding. The pooled Table 1 means reproduce within the rounding intervals of their printed subgroup means, and values printed to one decimal carry a half-unit bound of 0.05.

Printed, derived and figure-read values are kept separate. Printed values are the counts, percentages, p values and means in the text and Table 1 and Table 2. Derived values are the Fisher p values, the weighted means, the sensitivity values, and the t statistics derived from CIs in item 7. No value was read from a figure image, and the figure panels were not used.

## Falsification Checks & Alternative Explanations

The primary Fisher p reproduces only under the two-sided Fisher test that the Methods name. Alternatives were tried for transparency: the one-sided Fisher p is 0.0199, the uncorrected chi-square p is 0.0159 and the Yates-corrected chi-square p is 0.0415. The decision below p = 0.05 holds under each form, while the printed 0.027 matches only the two-sided Fisher test.

For the pain medication rows (items 1 and 2), denominators other than 13 per arm were tried. Under 3/15 against 1/14 the two-sided Fisher p is 0.598; under 3/13 against 1/14 it is 0.326; under 3/15 against 1/13 it is 0.600. For 12/13 against 8/13, the variant 12/15 against 8/14 gives 0.245. None of the denominator variants reproduces the printed values, so the discrepancy is not explained by a different denominator the paper does not rule out.

For the urinary-symptom row (item 6), the printed count of 3 matches the printed p of 0.22. The participant-level count of 2 gives 0.483, which matches the worsened-pain row. The two readings differ in the count, not in the test. This is the only item in the bundle where the choice of count definition moves a checked value, and it is flagged rather than resolved.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the 10 sealed checks only. It says that the printed counts, the Fisher p values and the raw-mean rounding bounds reproduce. It does not assess the trial design, the choice of primary outcome, the validity of the masking, or the clinical interpretation of the findings.

Scope gaps. The paper states that individual de-identified data are available on request, and no individual-level data were available to this audit. The Wilcoxon rank-sum, signed-rank, log-rank, Kaplan-Meier, mixed-model, logistic-regression and paired t-test results were not recomputed, because their inputs are not printed. The supplementary tables (S1 to S4) and supplementary figures (S1 to S5) were not read. The Figure 2 to Figure 4 panels were not used for any value.

Items 1 to 12 above are recorded for the orchestrator. Items 6, 9 and 10 are flagged for review. The discrepancies in items 1 to 5 and 7 to 8 do not change any sealed check. The bundle makes no allegation about intent or character; each item is stated only as printed values and recomputed values.
