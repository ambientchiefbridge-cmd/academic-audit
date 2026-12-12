# Audit Report: Physiologic profiling using plasma renin activity and aldosterone on blood pressure control among Ghanaian stroke survivors: A pilot trial.

- Work ID: `clin-pmc12803734`
- Track: `clinical-trials`
- DOI: `10.1016/j.neuros.2025.100013`
- PMCID: `PMC12803734`
- Journal: Equity neuroscience

## Target Work & Canonical Source Anchors

- `pmc_pmc12803734` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12803734&retmode=xml` (SHA-256: `081e76a76af6cd9b82087a26e53ea8c1c5086698c72bfdc55e554e96e9cf8f32`)

The target is a pilot, open-label, two-arm randomized trial of 60 stroke survivors with uncontrolled resistant hypertension at one tertiary center in Ghana. The paper reports 30 participants per arm. Its primary outcome is the proportion with blood pressure below 140/90 mmHg at month 6, analyzed by intention-to-treat with a chi-squared test. The canonical source contains four tables and one figure, which the precheck identified as a CONSORT-style flow diagram. The precheck found no NCT identifier, no registry-linked endpoints, and one supplement file. No figure values were used in any check. Every number below is either printed in the JATS XML tables or text, or derived by the auditor from those printed values with a script run in the auditor's scratch folder.

## Audited Claims & Verbatim Quotes

The methods state that the primary outcome was analyzed with a chi-squared test. The verbatim sentence is "proportions were compared using Chi-squared test" (methods section). The primary result is reported in the text as 19/30 (63.3 %) versus 11/30 (36.7 %) with p=0.04. The Table 2 row reads "BP < 140 /90 mmHg, month 6 19 (63.3) 11 (36.7) 0.04". The month-1 row reads "BP < 140 /90 mmHg, month 1 17 (56.7) 8 (26.7) 0.02".

The text reports, for the eGFR subgroup, "those with baseline eGFR < 60 ml/min had a RR of 0.41 (95 %CI: 0.17 -0.99), p = 0.048 of achieving BP control at month 6." The matching Table 3 row reads "eGFR <60 5/14 (0.36) 7/11 (0.64) 0.41 (0.17-0.99) 0.048", where the counts are uncontrolled/total.

The hospitalization sentence reads "There were numerically more hospitalizations in the intervention arm 4 (13.3 %) vs 1 (3.3 %) in the usual care arm, p = 0.16."

The Table 4 row reads "Physiologic profiling intervention 0.34 (0.12-0.96) 0.04". The text describes that odds ratio as "The odds ratio (95 %CI) of not achieving BP control < 140 / 90 mm Hg was 0.34 (0.12 -0.96) in favor of the intervention arm."

## Deterministic Forensic Verification

Four contingency checks were run on the printed 2x2 counts. Each recomputed p-value uses the uncorrected Pearson chi-square, the Yates-corrected chi-square, and the two-sided Fisher exact test, all derived by the auditor.

1. Month-6 BP control, counts 19/11 and 11/19. The uncorrected p is 0.0389, which rounds to the printed 0.04. The check reproduces.
2. Month-1 BP control, counts 17/13 and 8/22. The uncorrected p is 0.0184, which rounds to the printed 0.02. The check reproduces.
3. Hospitalizations, counts 4/26 and 1/29. The uncorrected p is 0.1611, which rounds to the printed 0.16. The check reproduces.
4. eGFR below 60 subgroup, counts 5/9 and 7/4 (uncontrolled and controlled, intervention then usual care, from Table 3 denominators 14 and 11). The uncorrected p is 0.1654, the Yates p is 0.3252, and the Fisher p is 0.2377, all derived. None of these rounds to the printed 0.048, and all three are above the 0.05 threshold stated in the methods. The printed statement of significance is therefore not reproduced from the printed counts. The check returns DECISION_P_MISMATCH and is the basis of the overall finding.

Rounding bounds were computed rather than assumed. For check 4 the printed p of 0.048 at three decimals has a window of 0.0475 to 0.0485, and the nearest recomputed variant (0.1654) lies far outside that window. The printed RR of 0.41 has a rounding window of 0.405 to 0.415. The RR computed from the printed counts is 5/14 divided by 7/11, equal to 0.5612 (derived), and it falls outside that window. Its log-scale Wald 95 % CI is 0.244 to 1.291 and its Wald p is 0.174, all derived.

Other values in the paper were not counted as verified checks. The month-6 continuous outcomes do not print an analysis denominator. Recomputed Welch p-values for the month-6 change in systolic BP were 0.53 with n=30 per arm and 0.54 with the completer counts of 29 and 27, against a printed p of 0.27. Because the analytic n is not printed, this difference was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the counts used in the eGFR subgroup check. For the counterfactual, the printed p of 0.048 would require a count configuration that the printed denominators do not produce. The auditor did not search for an alternative configuration beyond the printed counts, because the printed counts are the only inputs available.

Under the printed denominators, the smallest recomputed p-value across the three variants is 0.1654, which is 0.1179 above the printed value of 0.048 (derived). The printed RR of 0.41 is 0.1512 below the recomputed RR of 0.5612 (derived). Table 4 odds ratios were examined as a sensitivity question. From the printed month-6 counts of 19/30 and 11/30, the crude odds ratio of not achieving control for intervention versus usual care is 0.3352, with a Woolf 95 % CI of 0.1173 to 0.9580 (derived). This matches the printed 0.34 (0.12 to 0.96). The reciprocal, 2.9835 (1.0439 to 8.5271), is the odds ratio of achieving control. The printed Table 4 heading reads "BP < 140/90", so the direction of the reported odds ratio is stated in the text as "not achieving" and is not restated in the table.

## Falsification Checks & Alternative Explanations

The eGFR result has several benign explanations that the source could address. First, the subgroup denominators in Table 3 sum to 29 for the intervention arm and 28 for the usual care arm, not 30 each. If eGFR values were missing for some participants, the subgroup test would use a different population than the one printed, and the printed p could reflect a different denominator. The paper does not describe missing-data handling for the eGFR variable in the text reviewed. Second, the subgroup analyses are described as exploratory, and no multiplicity adjustment is described; this does not explain the printed p-value, since an unadjusted p of 0.048 would still not reproduce from these counts. Third, the printed p could have been computed by a test not named in the methods. The variants tested were the uncorrected chi-square, the Yates chi-square, and the Fisher exact test. A Wald test on the log RR gives p = 0.174 (derived), which also does not match. The check set therefore does not identify a test that reproduces 0.048.

Other printed values that did not reproduce were recorded as discrepancies and were not counted. The female control denominator is 15 in Table 3 but 14 in Table 1, where the male control count is 16 and the male control denominator is 15 in Table 3. The female RR printed as 0.58 does not match the printed counts, which give 0.5303 (derived). The ischemic RR printed as 0.65 does not match the printed counts, which give 0.6857 (derived). The printed percentage in the primary-education control cell, "13/18 (72.2)", is not expressed as a proportion like the other cells. In Table 4 the atrial fibrillation and cigarette smoking rows are identical (2.15, 0.36 to 12.76, p 0.40), although the baseline counts for those two factors differ. The Table 4 column headed "Adjusted OR" repeats the unadjusted values, and no adjustment model is named in the methods. These observations are reported because they bear on the same tables, but they were not treated as confirmed defects.

## Limitations & Scope of Verdict

The verdict covers the recomputation of printed 2x2 counts and printed p-values in Tables 2 and 3 and one text statement. It does not evaluate the randomization, the trial protocol, adherence, or the clinical interpretation. The check depends on the printed denominators. If the source contains unpublished denominators, missing-data handling, or a different analytic population for the eGFR subgroup, the finding may change. The supplement and the figure images were not used. The finding is provisional, as required for a FINDING_CONFIRMED verdict, and the auditor has not verified it against the trial dataset, which is not available in the cached material.
