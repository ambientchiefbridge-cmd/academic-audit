# Audit Report: Impact of cooking with liquefied petroleum gas compared with traditional cooking practices on perinatal and early neonatal mortality: the Poriborton cluster randomised controlled trial.

- Work ID: `nutr-pmc12911768`
- Track: `nutrition-epi`
- DOI: `10.1136/bmjgh-2025-020391`
- PMCID: `PMC12911768`
- Journal: BMJ global health

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML full text of the article, (source identifier pmc_pmc12911768; SHA-256 recorded in source_snapshot.json). Every quotation, count and percentage in this report was taken from that file. The supplementary tables (S1 to S6) and the figure images were not retrieved, so no value that appears only in a supplement or an image is checked here. The article reports a two-arm cluster randomised trial of LPG stoves against usual cooking in Sherpur, Bangladesh, with 2472 women per arm randomised across 206 clusters and 4592 births in the analysis.

![Mechanism of the audit checks](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the primary outcome (perinatal mortality), the secondary outcomes (stillbirth, early neonatal, neonatal and preterm births), the personal PM2.5 results, the household-size subgroup statements, Table 1 and Table 2. The Results text, the Abstract and Table 2 each state some of the same quantities, and the comparison between them is the main source of the sealed findings.

Primary outcome. The Results paragraph states: "RR 0.82; 95% CI 0.64 to 1.05, p=0.120". Table 2 states "0.83 (0.65 to 1.06) 0.133" for the same perinatal mortality comparison, and the Abstract states "RR 0.83; 95% CI 0.65 to 1.06".

Control-arm deaths. The Results paragraph states: "74 stillbirths and 68 early neonatal deaths in the control arm (142/2314)". Table 2 states "141/2314 (61)" for perinatal mortality and "67/2240 (30)" for early neonatal mortality.

Early neonatal mortality. The Results text states "RR 0.72; 95% CI (0.50 to 1.03); p=0.120". Table 2 states "0.73 (0.50 to 1.05) 0.085" for the unadjusted comparison and "0.73 (0.51 to 1.05) 0.088" for the adjusted comparison.

Birth location. The Results text states "1291/2278 (57.7%) births occurring in a home or non-health facility in the intervention group compared with 1360/2314 (58.8%)".

Primary fuel. The Results text states "2435/2472 (98.5%) and 2432/2472 (98.2%) in the control arm".

PM2.5 mean differences. The Abstract states "mean difference -0.133 (95% CI -0.194 to -0.072)" and "mean difference -0.149 (-0.198 to -0.101)". The Results text states "mean difference -0.133 (-0.194 to 0.072)" and "mean difference -0.149 (-0.198 to 0.101)".

Table 1 and Table 2 rows used as checks are quoted in the check records in proof.json.

## Deterministic Forensic Verification

Fourteen checks were run and all fourteen are sealed in proof.json. Eight are FINDING_CONFIRMED discrepancies and six are REPRODUCED_CLEAN.

Discrepancies sealed as FINDING_CONFIRMED:

1. Birth location, intervention arm. 1291/2278 = 56.67% (derived). The printed value is 57.7%, one percentage point higher. Alternative denominators do not reproduce it: 1291/2262 women gives 57.07% and 1291/2211 live births gives 58.39%. The printed 57.7% implies a count of 1313 to 1315. The control value 1360/2314 = 58.77% (derived) matches the printed 58.8%. Tier 2.
2. Control primary fuel. 2432/2472 = 98.38% (derived), against the printed 98.2%. The printed value implies a count of 2427 or 2428. The printed count 2432 does not match the printed percentage. The intervention value 2435/2472 = 98.50% (derived) matches the printed 98.5%. Tier 2.
3. Primary p value. The Results text gives p=0.120 and Table 2 gives p=0.133 for the same unadjusted comparison. The difference is 0.013 against a tolerance of 0.001. Tier 2.
4. Early neonatal upper confidence limit. The Results text gives 1.03 and Table 2 gives 1.05, a gap of 0.02 against a tolerance of 0.01. Tier 2.
5. Early neonatal p value. The Results text gives p=0.120 and Table 2 gives p=0.085. The gap is 0.035 against a tolerance of 0.001. The adjusted row gives 0.088. Tier 2.
6. Neonatal death rates printed as percentages. The Results text prints 48/2211 (22 %), 68/2240 (30%), 60/2211 (27%) and 79/2240 (35%). The counts give 2.17%, 3.04%, 2.71% and 3.53% (derived). Table 2 prints the same numbers as rates per 1000, and per 1000 live births the counts give 21.7, 30.4, 27.1 and 35.3 (derived). The percent sign is the discrepancy, and it also appears in the Abstract for early neonatal mortality. Tier 2.
7. Personal PM2.5, second time point. The Abstract upper limit is -0.072 and the Results text gives 0.072. A mean difference of -0.133 with a negative lower limit and a positive upper limit would include zero, which the same Results paragraph reports as p≤0.001. Tier 3.
8. Personal PM2.5, final time point. The Abstract upper limit is -0.101 and the Results text gives 0.101, with the same reasoning as check 7. Tier 3.

Checks that reproduced (kernel verdict REPRODUCED_CLEAN):

9. Table 1 women's education, both arms: column sums are 2472 each (derived) and all eight percentages reproduce at one decimal.
10. Table 1 woman's age, both arms: column sums are 2472 each (derived) and all eight percentages reproduce at one decimal.
11. Exclusive self-reported LPG use by household size: 98.36%, 94.84%, 93.12% and 87.50% (derived) round to the printed 98.4, 94.8, 93.1 and 87.5.
12. Table 2 preterm live birth: 21.75% and 21.61% (derived) round to the printed 21.8 and 21.6.
13. Table 2 any preterm birth: 22.30% and 22.00% (derived) round to the printed 22.3 and 22.0.
14. Table 2 early neonatal unadjusted row, symmetry and decision: the kernel found the printed RR 0.73 consistent with its CI and the printed p on the significance decision. Its p magnitude is not tested by the kernel; see the unsealed list below.

Rows run and sealed: 14 run, 14 sealed (8 FINDING_CONFIRMED, 6 REPRODUCED_CLEAN).

Values that reproduce by hand but are not sealed as separate checks: all Table 2 rates per 1000 (for example 115/2278 = 50.5 and 141/2314 = 60.9, printed 50 and 61; 67/2278 = 29.4 and 74/2314 = 32.0, printed 29 and 32; 48/2211 = 21.7 and 67/2240 = 29.9, printed 22 and 30; 60/2211 = 27.1 and 78/2240 = 34.8, printed 27 and 35). The relative risks 0.83, 0.92, 0.73, 0.78 and 1.01 (derived from the printed counts) match Table 2 at two decimals. The text's early neonatal RR of 0.72 is reproduced only with 68 control deaths (derived 0.7151). The arm totals in the flow (4944 recruited, 208 and 174 losses before 28 weeks, one maternal death per arm, and one migration) reconcile to 2262 and 2297 women and 4592 births. The 2278 and 2314 births equal 2262 and 2297 women plus 16 and 17 twin pairs, matching the 32 and 34 multiple-birth infants. Table 1 parity, previous stillbirth, previous child death, household size, occupation, wealth and stove blocks sum to 2472 per arm (derived), and their percentages reproduce at one decimal (derived). These were checked by hand and are not sealed separately.

Unsealed items, with the reason for each:

- Early neonatal unadjusted p. The printed RR 0.73 and CI 0.50 to 1.05 give a Wald p of about 0.096 (derived; range 0.0957 to 0.0970 over printed rounding), against the printed p of 0.085. The kernel tests a p value only against the significance decision, so the magnitude is not tested. The paper states a GEE log-link model with cluster random effects, so the printed p is not claimed to be Wald. Not sealed.
- Control perinatal deaths. The Results text prints 142/2314 (74 stillbirths and 68 early neonatal deaths) and Table 2 prints 141/2314 (74 and 67). The text RR of 0.82 follows from 142 and the table RR of 0.83 from 141 (derived 0.8227 and 0.8285). A one-event difference in an integer count passes the matched-value tolerance, so it is not sealed.
- Neonatal mortality, control count. The Results text gives 79/2240 and Table 2 gives 78/2240. Both round to 35%. The text RR of 0.77 and p of 0.120 match the adjusted row (0.77, 0.55 to 1.07, p 0.121), and the table's unadjusted RR of 0.78 (0.56 to 1.09) follows from 78. The adjustment behind the text sentence is not stated. A one-death difference in an integer count passes the matched-value tolerance, so it is not sealed.
- Primary RR and CI. The text RR 0.82 (0.64 to 1.05) and the table RR 0.83 (0.65 to 1.06) differ by 0.01 in each of three numbers. These differences fall inside the half-unit tolerance, so the kernel reports them as consistent and they are recorded here without a sealed check.
- PM2.5 subset size. The Results state that 309 women had a successful first measurement, while the Methods describe a subset of 150 women per arm, 300 in total. The percentages 98%, 77% and 85% imply denominators of about 315, 309 and 312, none printed. Inconclusive.
- Table 1 cluster mean. The printed cluster means of 24.2 (intervention) and 24.4 (control) differ from 2472/103 = 24.0 (derived) for each arm. No cluster-level counts are printed, so the kernel has no mode to test this. Inconclusive.
- Subgroup results. The adjusted RR of 0.75 (0.56 to 1.00, p 0.047) for smaller households and 0.59 (0.38 to 0.93, p 0.022) for early neonatal deaths cannot be recomputed from printed counts. Household-level births are not printed; the crude RR of 0.76 derived from rates of 54 and 71 per 1000 births is not the adjusted estimate. Figures 2 and 3 were not read from the image.
- PM2.5 scale. The mean difference of -0.133 is not in µg/m³ (the printed medians 47.2 and 60.3 differ by 13.1), and no scale is stated. Not checkable.

## Counterfactual Mechanism & Sensitivity Analysis

Each sealed discrepancy changes one printed value and leaves the others unchanged. The effect on the primary result was computed from the printed counts. Using 142 control deaths, the primary RR is 0.82 (derived 0.8227); using 141, it is 0.83 (derived 0.8285). The Wald p values from the printed intervals are about 0.116 for the text and 0.135 for the table (derived). Neither value is significant at 0.05, so the main conclusion of a non-significant reduction is unchanged under either count.

For the early neonatal outcome, the text's upper limit of 1.03 would make the interval end below the printed 1.05, but both values include 1.00, so the significance decision is unchanged. The text p of 0.120 and the table p of 0.085 are both above 0.05; the adjusted p is 0.088.

For the birth-location percentage, the sealed discrepancy changes a baseline characteristic only. The printed count 1291 is consistent with 56.7%, and the printed 57.7% would require a count of 1313 to 1315 (derived). No outcome in Table 2 is computed from this count.

For the PM2.5 sign differences, the upper limit sign changes the interval from one that excludes zero to one that includes zero. The Abstract interval excludes zero, which is consistent with the p≤0.001 reported in the Results, so the Results text is the value that conflicts with the printed significance claim.

## Falsification Checks & Alternative Explanations

For each discrepancy, the alternative explanations were examined before sealing. For the printed percentages, the alternative denominators were the women per arm (2262 and 2297), the live births (2211 and 2240), and the arm totals. None reproduces the printed value. For the matched p values and CIs, the alternative explanation is a different adjustment. The Results text does not state an adjustment for the early neonatal and primary values, and the paragraph that follows states that adjustment did not alter the estimates; the sealed comparisons assume the unadjusted row. The early neonatal text values reproduce neither the unadjusted nor the adjusted row, so the adjustment cannot explain them.

For the rates printed as percentages, the alternative explanation is that the numbers are per 1000 live births, as in Table 2. That accounts for the numbers but not for the printed percent sign, so the check stays sealed as a unit discrepancy.

For the control perinatal count, which is not sealed, the alternative explanation is that the text's 68 early neonatal deaths follow a different definition from the Table 2 count of 67. The Methods define early neonatal death as death within 7 days of a live birth, and no alternative definition is stated for the text figure. The table's arithmetic (74 + 67 = 141) agrees with its own total, so the text's figure is the one without a stated source.

The clean checks were also examined for an unlisted category. Each Table 1 block sums to exactly the printed randomised N per arm, so no unlisted category is implied for those blocks.

The household-size percentages use households as the unit, which the Results text states. The Table 2 preterm percentages use live births and births respectively, as printed in the footnotes.

## Limitations & Scope of Verdict

The verdict covers only the numbers in the JATS full text. The supplementary tables and figure images were not retrieved, so the household-size subgroup results, the PM2.5 figures and the stove-use supplementary tables were not checked against their source tables. The trial analysis uses a GEE model with cluster random effects; p values and confidence intervals from that model cannot be recomputed exactly from printed counts, so a close match is not a claim of exact reproduction and a mismatch within model approximation is not sealed.

The findings are arithmetic and reporting discrepancies within the paper. None changes the significance decision for the primary or secondary outcomes. The verdict does not address the adequacy of the sample size, the balance of the cluster design, the causal interpretation of the subgroup results, or the stillbirth and neonatal mortality conclusions.
