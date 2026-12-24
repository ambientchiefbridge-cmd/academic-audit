# Audit Report: Human challenge study with a Shigella bioconjugate vaccine: Analyses of clinical efficacy and correlate of protection.

- Work ID: `clin-pmc8054157`
- Track: `clinical-trials`
- DOI: `10.1016/j.ebiom.2021.103310`
- PMCID: `PMC8054157`
- Journal: EBioMedicine

## Target Work & Canonical Source Anchors

The target is a 2021 EBioMedicine report of a Phase 2b human challenge study of the Flexyn2a Shigella bioconjugate vaccine. Sixty-seven volunteers were enrolled: 34 vaccinees and 33 placebo recipients in the safety population, and 30 and 29 in the challenge (ITT) population. The canonical source is the PMC JATS full text. Two ClinicalTrials.gov records are cached; only NCT02646371, the registration of this study, was used, for the enrollment and primary-outcome comparison. The second record (NCT04056117) describes a separate Kenyan trial and was not used in any check.

- `pmc_pmc8054157` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8054157&retmode=xml` (SHA-256: `9caf293abf252992eaabd928c4115f85e3c02dc2ff5eb03a3194cdafc14ddbef`)
- `ctgov_nct02646371` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02646371` (SHA-256: `10f801e91b45a9b4311382856baaae8bb2fdd5e11cd283f19fc4aeb64e4cee93`)
- `ctgov_nct04056117` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04056117` (SHA-256: `cee03172e2dea49476e5a87eaa24a2e6bed0510792f327818a35c2e5d9686989`)

## Audited Claims & Verbatim Quotes

The paper's central claims were extracted with `desk.py quote`. Each quoted phrase is copied from the tool output.

- Primary endpoint, Results: "13/30 vs. 18/29; p = 0.11; 95% CI -15 to 62.6".
- Severe-disease efficacy, Results: "8/30 vs 16/29; p = 0.02 95%CI 5.3 to 77.9".
- Table 3, More Severe Shigellosis row: "8 (27.6) 16 (53.3) 51.7 (5.3 to 77.9) 0.015".
- Adverse events, Results: "10/34, 30.3% (95% CI: 15.6-48.7%) in placebo recipients".
- Challenge strain shedding, Results: "Forty-three of 59 volunteers shed ... 22 (73%) placebo recipients and 21 (72%) Flexyn2a recipients".
- More severe diarrhoea, Results: "VE=72%; 2/30 vs 7/29; p = 0.07; 95%CI -9.5 to 64.3".
- Shedder CFU means, Results: "6.20 (95% CI 5.68 to 6.72) and 5.79 (5.27 to 6.31) log10CFU/g".
- Table 4, CI row: "5.48 to 6.92" (Flexyn2a total) and "5.06 to 6.52" (placebo total).

The Methods state that vaccine efficacy was calculated as (AR placebo - AR vaccinee) / AR placebo, with exact unconditional confidence intervals, and that attack rates were compared with an unconditional exact one-sided Barnard test.

## Deterministic Forensic Verification

Rows run: 15 kernel checks were run and all 15 were sealed. Eight are sealed as FINDING_CONFIRMED (four contingency checks, three claim-consistency checks and one interval-containment check). Seven are sealed as REPRODUCED_CLEAN and are substantive: two contingency checks on the Table 1 gender blocks, one contingency check on the Table 4 detectable-CFU counts, two subgroup weighted-mean checks on the Table 1 age means, and two subgroup weighted-mean checks on the Table 4 CFU means. The verdict is FINDING_CONFIRMED, so the two-check minimum for a clean verdict does not apply.

Sealed findings:

| Check id | Kernel verdict | Printed | Recomputed |
|---|---|---|---|
| chk-t3-more-severe-pct | CONTINGENCY_MARGIN_IMPOSSIBILITY | 8 (27.6), 16 (53.3) over N = 30, 29 | 26.7 and 55.2 |
| chk-text-ae-placebo-10-of-34 | CONTINGENCY_MARGIN_IMPOSSIBILITY | Results: 10/34 = 30.3% | 29.4% (10/34); 30.3% matches n = 33 |
| chk-text-shed-placebo-22-of-29 | CONTINGENCY_MARGIN_IMPOSSIBILITY | Results: 22 (73%) of N = 29 | 75.9% (22/29) |
| chk-text-shed-flexyn-21-of-30 | CONTINGENCY_MARGIN_IMPOSSIBILITY | Results: 21 (72%) of N = 30 | 70.0% (21/30); 72.4% matches n = 29 |
| chk-text-severe-diarrhoea-ci | REGRESSION_CI_STAT_IMPOSSIBILITY | Results: VE=72%, 95% CI -9.5 to 64.3 | VE 72.4% lies above the upper bound 64.3 |
| chk-text-shed-total-43-vs-table | CLAIM_CONSISTENCY_MISMATCH | Results total 43 | Table 4 arm counts 21 + 20 = 41 |
| chk-text-cfu-ci-flexyn | CLAIM_CONSISTENCY_MISMATCH | Results CI 5.68 to 6.72 | Table 4 CI 5.48 to 6.92, same mean 6.20 |
| chk-text-cfu-ci-placebo | CLAIM_CONSISTENCY_MISMATCH | Results CI 5.27 to 6.31 | Table 4 CI 5.06 to 6.52, same mean 5.79 |

Sealed clean checks: chk-t4-detect-pct-counts (21/30 = 70.0%, 20/29 = 68.97%); chk-t4-flexyn-pooled-mean-sd (weighted mean 6.204, pooled SD 1.592); chk-t4-placebo-pooled-mean-sd (weighted mean 5.795, pooled SD 1.562); chk-t1-safety-age-mean (35.516 against printed 35.5); chk-t1-challenge-age-mean (35.419 against printed 35.4); chk-t1-safety-gender-2x2 and chk-t1-challenge-gender-2x2 (all row totals, column totals and printed percentages reproduce).

Counts checked by hand and not sealed: Table 1 race block (five categories, both samples: each block sums exactly to its arm N, and the printed percentages reproduce); Table 2 (12 adverse-event rows: mild plus moderate equals any in both arms, and all 72 printed percentages reproduce); Table 4 CIs; the eight Table 5 geometric-mean ratios (each reproduces to one decimal). In total, 120 printed percentage cells across Tables 1, 2 and 4 were reconciled by script, with no failures.

Vaccine efficacy recomputed from the printed counts (30 vaccinees, 29 placebo) reproduces for all eight endpoint rows: 30.2, 51.7, 37.5, 72.4, 51.7, 47.9, 14.7 and 21.7 percent, matching the printed values at one decimal.

Rows that miss or sit near a threshold: the Table 3 more-severe p-value (printed 0.015; Barnard pooled 0.0158, unpooled 0.0231); the Table 3 any-diarrhoea VE (21.746, which rounds to 21.7 and is 0.004 from the 21.75 boundary); the Table 4 placebo cohort 1 upper CI (printed 6.91, which lies inside the rounding range 6.909 to 6.926); the Table 4 Flexyn2a cohort 2 lower CI (printed 4.49, which lies inside the rounding range 4.487 to 4.504); the Table 1 safety age mean (35.516 against printed 35.5, inside a half-unit of 0.05).

Discrepancies seen but not sealed: the Table 3 p-values for all eight rows, because the paper states a one-sided Barnard test but not its statistic variant or nuisance grid, and the kernel has no Barnard mode (see the Limitations section for the computed values); the Table 3 VE confidence intervals, which are exact unconditional intervals with no kernel mode; the Table 5 ratio confidence intervals and p-values, which need per-arm SDs and degrees of freedom that are not printed; and the Table 5 Day 55 lower bound typeset as "64..54", read as 64.54.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the primary finding is a denominator swap in one row of Table 3. The header prints Flexyn2a N = 30 and placebo N = 29. The More Severe Shigellosis counts are 8 and 16, so the printed percentages should be 26.7 (8/30) and 55.2 (16/29). The printed 27.6 and 53.3 are what those counts give over the reversed denominators: 8/29 = 27.6 and 16/30 = 53.3. The printed VE of 51.7% matches the counts over the header denominators, 1 - (8/30)/(16/29) = 51.67%. Over the reversed denominators the VE would be 1 - (8/29)/(16/30) = 48.28%, which rounds to 48.3 and does not match the printed 51.7. The printed percentages therefore cannot be explained by a denominator swap that also leaves the VE unchanged.

Rounding bounds. The printed 27.6 allows a true value in [27.55, 27.65), which excludes 26.67; the printed 53.3 allows [53.25, 53.35), which excludes 55.17. For the text placebo headache figure (30.3%), the allowed range [30.25, 30.35) contains 10/33 = 30.30 and excludes 10/34 = 29.41. For the shedding percentage (73%), the allowed range [72.5, 73.5) contains 22/30 = 73.33 and excludes 22/29 = 75.86. For the CFU confidence intervals, the half-unit tolerance on the mean (0.005) and SD (0.005) was propagated through the t interval. Every Table 4 interval printed to two decimals lies inside the propagated range, so none of the six intervals is a finding.

Counterfactual values. Had the text reported 22/29 placebo shedders, the percentage would be 75.9%. Had Table 4 printed 22 placebo detectable-CFU subjects, the arm total would be 43 and the text total would reproduce. Had the text CFU intervals been computed with an SD of 1.59 at n = 21, the half-width would be 0.72, giving 5.48 to 6.92, as printed in Table 4.

Source of each value. Printed values come from the JATS tables and the Results text. Derived values (recomputed proportions, VE, weighted means, pooled SDs, interval bounds) were computed in Python by the author of this report. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Table 3 more-severe percentages. The benign alternatives considered were a swapped denominator (which reproduces the printed percentages but gives VE 48.3%, not the printed 51.7%), truncation rather than rounding (26.6 and 55.1, which still do not match), and a different Flexyn2a denominator alone (8/N rounds to 27.6 only for N = 29, so the printed 27.6 can match no other Flexyn2a denominator, and the printed VE then fails). None clears the check. Because the paper states the header N values, the mismatch is between printed percentages and printed counts.

Text placebo adverse-event denominator. Table 2 prints placebo n = 33 and 10 (30.3) for headache. The Results text prints 10/34. The rerun over denominator 33 reproduces 30.3%, which shows the printed percentage belongs to Table 2's denominator, but the text itself states 34, so the rerun clears only the table and not the text sentence. The check stays sealed.

Shedding percentages 22 (73%) and 21 (72%). Denominator 30 reproduces 73% for placebo and denominator 29 reproduces 72% for Flexyn2a, but Table 4 prints placebo N = 29 and Flexyn2a N = 30, the reverse. Table 4 itself prints 21 (70) for Flexyn2a. No benign reading clears either check.

More severe diarrhoea interval. The point estimate reproduces from the printed counts (72.4%), so the mismatch lies in the interval. An exact interval can be asymmetric, but it contains its own point estimate. The consensus-definition row of Table 3 prints -9.6 to 64.3 for a VE of 37.5%, so the text interval nearly equals one belonging to a different endpoint. Table 3 prints no interval for more severe diarrhoea, so the intended interval is not recoverable from the paper.

Shedding total 43. The text total equals its two printed arm counts (22 + 21). Table 4 prints 21 and 20 detectable-CFU subjects. A different shedding definition could in principle change the counts, but the paper defines no second shedding count, so no reading reproduces 43 from Table 4. The check stays sealed.

Text CFU confidence intervals. The alternatives tested were a normal (z = 1.96) interval instead of t, which gives 5.52 to 6.88 for Flexyn2a and 5.11 to 6.47 for placebo, neither matching the text; and a different SD basis, which the text would need to be 1.14 (Flexyn2a) and 1.11 (placebo), against printed SDs of 1.59 and 1.56. Neither alternative clears the check. An unstated analysis population could in principle explain the difference, and the report records this as an open possibility rather than a reproduced result.

The clean checks have no finding to clear. Their alternatives were checked directly: the means are over subjects with detectable CFU (weights 9, 12, 10 and 10), which is the only weighting that reproduces the printed totals.

## Limitations & Scope of Verdict

This verdict covers the five printed tables, the Results text sentences that restate table values, the adverse-event and shedding paragraphs, and the cached registration of NCT02646371. It does not cover the supplement, which was listed by precheck but not parsed, or the Shigellosis Disease Score, Spearman correlations and figure-level values (weight and number of loose stools, Fig. 3; disease score, Fig. 5), which cannot be recomputed from printed numbers. No figure image was read.

The one-sided Barnard p-values could not be reproduced with scipy's barnard_exact in either pooled or unpooled form. Computed values were 0.101 (primary, printed 0.11), 0.016 or 0.023 (more severe, printed 0.015), 0.054 (consensus, printed 0.07), 0.070 or 0.232 (more severe diarrhoea, printed 0.065), 0.0075 (early antibiotics, printed 0.0093), 0.067 or 0.078 (IV fluids, printed 0.053), 0.316 or 0.300 (moderate-severe diarrhoea, printed 0.34) and 0.164 or 0.199 (any diarrhoea, printed 0.16). The paper states the test but not the statistic variant or nuisance grid, so no p-value is sealed as a finding. The exact unconditional confidence intervals for vaccine efficacy were likewise not reproduced.

The responder percentages in Table 5 (26 of 34 and 27 of 33) reproduce Clopper-Pearson intervals (58.83 to 89.25 and 64.54 to 93.02). The paper does not name its interval method, so this is recorded as consistent and not sealed.

The headline efficacy result, 51.7% against more severe shigellosis, recomputes from the printed counts and is labelled as not affected by the sealed findings. The eight sealed findings concern printed percentages, one adverse-event denominator, a shedding total and three text confidence intervals. The overall verdict is FINDING_CONFIRMED, and the severity tier is tier 2 (table and text arithmetic).
