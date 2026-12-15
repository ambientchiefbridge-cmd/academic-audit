# Audit Report: A Randomized Controlled Pilot Trial of a Behavioral Physical Activity Intervention for Pregnancy Hyperglycemia.

- Work ID: `clin-pmc12659981`
- Track: `clinical-trials`
- DOI: `10.1155/jp/7485092`
- PMCID: `PMC12659981`
- Journal: Journal of pregnancy

## Target Work & Canonical Source Anchors

- `pmc_pmc12659981` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12659981&retmode=xml` (SHA-256: `96808f94f4e32bd3883816b5f8aab50dbb93eb8a8d1b45beb3ca6a417a3de164`)
- `ctgov_nct06125704` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06125704` (SHA-256: `f1db2f135d07dc4df3f5f5b21fa5b0433050e17452e184d976b7fb387bc3579f`)

The target is a 2025 randomized pilot trial, reported in the Journal of pregnancy, of a counseling program that promoted moderate-intensity walking or stepping in people with gestational glucose intolerance or gestational diabetes. The trial is registered as NCT06125704. The Methods describe a parallel, one-to-one randomized design with blocked allocation (block size 4). They also state that the trial relaunched in August 2020 after a redesign, and that the target sample size was reduced to 20. The Results and Table 1 report 20 randomized participants, with 10 in each arm.

The audit anchors on the PMC JATS full text, whose hash is recorded above, and on the ClinicalTrials.gov record listed in the same snapshot. No value was taken from the ClinicalTrials.gov record. The cache contains no supplement file (precheck reports zero supplements), and no figure image was opened.

## Audited Claims & Verbatim Quotes

The audit tested whether the printed Table 1 counts reconcile with the stated arm sizes. The claims tested were that the two arms were of equal size, that the education and employment counts in each arm sum to that size, and that the printed percentages equal those counts divided by the arm size. Verbatim passages were extracted with the desk quote tool and are stored in `proof.json` as source locators.

The Methods passage used as the falsification anchor for both checks is: "the target sample size was reduced to 20". The randomization passage is: "blocked (size 4) to ensure equal sample sizes between groups".

The education row of Table 1 reads, in the verified table text: "Postgraduate degree 8 (80) 2 (20)", with the technical/trade and 4-year rows immediately before it. The employment row reads: "Full-time (≥ 35 h/week) 5 (50) 7 (70)" followed by "Part-time (< 35 h/week) 4 (40) 0 (0)" and "Not employed outside the home, not looking for work 1 (10) 3 (30)".

Printed values are the Table 1 counts, percentages, and the N = 20 and n = 10 headers. Derived values are the column sums and the percentages recomputed from counts. No value was read from a figure image.

## Deterministic Forensic Verification

Two substantive checks were run in the denominator-conservation mode of the supplement-conservation check type. Each check tests whether the subgroup counts form a partition of the stated total.

Check chk-1 covers education across both arms. The main total is 20 (printed in the Table 1 header). The six subgroup counts are 2, 0, 8 for the physical activity arm and 2, 6, 2 for the control arm. Their sum is 20 (derived), so the difference from the printed total is 0. The printed percentages reproduce: the physical activity arm gives 20%, 0%, and 80%, and the control arm gives 20%, 60%, and 20%, each derived as the count divided by 10. Because every denominator is 10, each printed integer percentage is exact and no rounding interval applies.

Check chk-2 covers employment across both arms. The six counts are 5, 4, 1 for the physical activity arm and 7, 0, 3 for the control arm. Their sum is 20 (derived). The printed percentages 50, 40, 10, 70, 0, and 30 reproduce exactly from the counts divided by 10.

Both checks meet the substantive-check standard for denominator reconciliations with reproducing percentages, so the REPRODUCED_CLEAN verdict rests on these two checks. Other printed statistics in Tables 2 and 3 were examined. They are model-based (log-transformed or adjusted) and their degrees of freedom, covariance terms, or standard errors are not printed in a form that allows a deterministic recomputation, so they are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic. Each arm holds 10 participants, so each printed count is a whole number of participants and each printed percentage is a multiple of 10 percent. Changing one participant in any single cell would move that cell's percentage by 10 points and would change the partition total by 1.

Using the kernel tolerance, a row is flagged only when the derived and printed values differ by more than 2 times the half-unit of the printed integer. For an integer percentage the half-unit is 0.5 point, so the flag threshold is 1.0 point. A one-participant change in any cell moves its percentage by 10 points, which exceeds that threshold, so such a change would be flagged in both checks. No change to any printed value is needed for the printed numbers to reproduce, so no counterfactual value is proposed.

A denominator sensitivity was also computed. The text reports 19 participants with follow-up data (95%). If the Table 1 percentages had been computed on those 19, the 2 participants in the physical activity arm with a given education category would give 2/19, or 10.5%, rather than the printed 20%. The printed percentages therefore correspond to the 20-participant baseline set, not the follow-up set.

## Falsification Checks & Alternative Explanations

The first alternative explanation considered is that the counts describe a different set, such as the 17 participants randomized in the December 2020 to September 2021 window. The table caption and headers state N = 20 and n = 10 per arm, and the partitions reproduce only at those totals, so this explanation does not account for the printed numbers.

The second alternative is an undisclosed exclusion or missing-data adjustment. Both partitions sum to 20 with zero declared exclusions, so no exclusion is needed to reconcile them.

Whole-row duplication was checked. The education and employment rows contain distinct value tuples, with no copied row and no cloned test statistics, so no cloned-tuple concern arises.

Discrepancies seen but not counted, and kept out of the checks:

1. Table 2, device-based walk/run activity. The printed change values of 0.90 min/day (physical activity arm) and -1.58 min/day (control arm) equal the ratios 9.21/10.18 (about 0.905) and 13.20/8.33 (about 1.585) rather than the follow-up minus baseline differences of the displayed means (+0.97 and -4.87). Table 2 footnote a states that the outcome was log-transformed and the back-transformed values are shown, so an arithmetic difference of displayed means need not match. The text reports the values as minutes per day. This is a presentation and units question, not a counted check.

2. Neonatal sample counts. The Results state that 16 of 17 randomized participants had neonatal anthropometric measurements, and a later paragraph states that 17 neonates had measurements. Table 3 lists n = 10 for each arm, and the weight-for-gestational-age row lists n = 7 and n = 10. The counts differ by one between sentences, and the analysis window for each count is not identified. This is noted, not counted.

3. Power statements. The text gives 44 participants (22 per group) for an interaction effect size of 0.44 and 32 participants (16 per group) for subscapular skinfolds. The power model, the number of repeated measures, and the assumed correlation are not printed, so these figures cannot be recomputed deterministically.

4. Table 3 p-values. For weight-for-gestational-age Z, the printed adjusted difference of -0.81 and standard error of 0.43 give a t statistic between about 1.85 and 1.92 across rounding bounds. For subscapular skinfolds, the printed -0.87 and 0.44 give a t between about 1.94 and 2.01. The Kenward-Roger degrees of freedom are not printed, so the p-values of 0.07 were not recomputed.

5. Table 2 p-values for device-based walk/run change (0.14) and for the questionnaire walk/run comparison (0.04) also depend on standard errors or degrees of freedom that are not printed, so they were not recomputed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is scoped to the two Table 1 partition checks: education and employment counts across the two arms of 10. It does not assess the trial's efficacy, the Table 2 or Table 3 model estimates, the power calculations, the neonatal results, the randomization or blinding procedures, or the feasibility conclusions. The cache contains no supplement, and no figure image was read. The ClinicalTrials.gov record was not used for any value. Precheck found three tables, one figure, one NCT identifier, one funding group, and no retracted references or external checks. The model-based statistics cannot be recomputed deterministically from the printed values because degrees of freedom, covariance structure, and standard errors are not printed in full. Two substantive checks meet the minimum for REPRODUCED_CLEAN, and the verdict is limited to them.
