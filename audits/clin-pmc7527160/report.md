# Audit Report: Ivosidenib in Isocitrate Dehydrogenase 1-Mutated Advanced Glioma.

- Work ID: `clin-pmc7527160`
- Track: `clinical-trials`
- DOI: `10.1200/jco.19.03327`
- PMCID: `PMC7527160`
- Journal: Journal of clinical oncology : official journal of the American Society of Clinical Oncology

## Target Work & Canonical Source Anchors

The target is a multicenter, open-label, phase I dose escalation and expansion study of oral ivosidenib in patients with mutant IDH1 solid tumors. This report covers only the glioma cohort, which the text gives as 66 patients out of 168 enrolled across tumor types. The study start is given as March 2014 and the data cutoff as January 16, 2019.

Three source anchors were used. `pmc_pmc7527160` is the JATS XML full text (SHA-256 `22a8bb1f474c536cb01f125c3b1670f5d09404a586a3c82db65d533810b7f698`). `ctgov_nct02073994` is the ClinicalTrials.gov record for the phase I study (SHA-256 `2fed09886e1b91bb35212d71655ea33f6594ccb7f22c56ca7a03ddd11315deba`). `ctgov_nct03343197` is the ClinicalTrials.gov record for the separate perioperative study cited in the discussion (SHA-256 `5d9ea50759aefd79ad89be235d713e9b808ec7864ad17ef0b7c1029299acd045`). The precheck found three tables and two figures in the article. All three tables are JATS graphic images (`JCO.19.03327t1.jpg` to `JCO.19.03327t3.jpg`) and were not in the cached sources, so their cell values were not read.

## Audited Claims & Verbatim Quotes

Two claims from the results text were sealed as checks. The first states that stable disease was the best response in 30 of 35 patients with nonenhancing tumors (85.7%) and in 14 of 31 patients with enhancing tumors (45.2%). The second states that tumor measurements decreased from baseline in 22 of 33 nonenhancing tumors (66.7%) and in 9 of 27 enhancing tumors (33.3%). The second claim's denominators of 33 and 27 are also printed in the figure 1 legend as the evaluable patients with measurable disease.

Both claims were located with `desk.py quote`, and the verified passages are the `source_locator` values stored in `proof.json`. The first passage reads, in part, "best response of stable disease observed in 30 of 35 patients with nonenhancing tumors (85.7%) and 14 of 31 patients with enhancing tumors (45.2%". The second reads, in part, "tumor measurements decreased from baseline in 22 of 33 nonenhancing tumors (66.7%) and in 9 of 27 enhancing tumors (33.3%".

## Deterministic Forensic Verification

Rows run: 2 contingency checks. Rows sealed: 2. Both returned REPRODUCED_CLEAN, and neither row flagged a discrepancy. Both checks test percentage reproduction on printed counts and denominators. No p value is printed for either comparison, so neither check tests a statistical decision.

Printed values used: 30, 35, 85.7, 14, 31, 45.2, 22, 33, 66.7, 9, 27 and 33.3. Derived values used: 5 (35 minus 30), 17 (31 minus 14), 11 (33 minus 22) and 18 (27 minus 9). The derived values are subtractions from printed totals and were not printed in the article.

Recomputed percentages and rounding intervals at one decimal place: 30/35 is 85.714%, and the printed 85.7 covers 85.65 to 85.75. 14/31 is 45.161%, and the printed 45.2 covers 45.15 to 45.25. 22/33 is 66.667%, and the printed 66.7 covers 66.65 to 66.75. 9/27 is 33.333%, and the printed 33.3 covers 33.25 to 33.35. All four recomputed values lie inside their intervals. Three of them sit close to an edge: 45.161 is 0.011 above the lower bound, 66.667 is 0.017 above its lower bound, and 33.333 is 0.017 below its upper bound.

Other arithmetic recomputed from the results text, outside the sealed checks: 30 plus 14 equals 44, which matches the printed overall stable disease count of 44 (66.7%). 1 plus 44 plus 21 equals 66, and 21/66 is 31.8%, matching the printed value. 15/66 is 22.7%, and 15 patients still on treatment is the sum of 12 nonenhancing and 3 enhancing patients given in the figure 1 legend. The abstract's objective response rate of 2.9% in 35 nonenhancing patients equals 1/35. I recomputed 26 printed percentage values in the results text, and all 26 reproduce at one decimal place. The three tables themselves were not read, so table-level sums were not checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a printed percentage with one decimal place, the kernel tolerance is a half unit of 0.05 percentage points. A row flags only when the derived and printed values differ by more than 2 times that half unit, which is 0.1 percentage point. The derived values differ from the printed values by 0.014 point (85.7), 0.039 point (45.2), 0.033 point (66.7) and 0.033 point (33.3). None of these would flag under that rule.

Counterfactual counts: with denominator 35, the only integer count that yields 85.7% is 30, since 29/35 is 82.9% and 31/35 is 88.6%. With denominator 31, the only integer count that yields 45.2% is 14, since 13/31 is 41.9% and 15/31 is 48.4%. With denominator 33, the only integer count that yields 66.7% is 22, since 21/33 is 63.6% and 23/33 is 69.7%. With denominator 27, the only integer count that yields 33.3% is 9, since 8/27 is 29.6% and 10/27 is 37.0%. A change of one count in any of these cells moves the percentage well beyond the tolerance.

## Falsification Checks & Alternative Explanations

The natural alternative denominators were tested. For the stable disease check, the measurable-disease denominators of 33 and 27 would give 30/33 = 90.9% and 14/27 = 51.9%, neither of which matches the printed values. For the tumor decrease check, the full cohort denominators of 35 and 31 would give 22/35 = 62.9% and 9/31 = 29.0%, neither of which matches the printed values. The text states each denominator explicitly, so the sealed checks use the stated values.

Observations outside the sealed checks, listed for the reader. Each one has no kernel check behind it.

1. Enrollment. The registry record NCT02073994 lists an actual enrollment of 174, with a last update on February 17, 2026. The text states that 168 patients were enrolled across tumor types at a January 2019 cutoff. A registry comparison on this record returned REGISTERED_ENDPOINT_DIVERGENCE only because it set the 66 glioma patients against the whole-study registered count of 174. The paper states the glioma subset, so the divergence depends on the denominator. The 6-patient gap between 174 and 168 is not explained in the text, and the registry update postdates the cutoff.
2. Dose-level counts. The text gives 1, 6, 4, 5 and 4 patients at five escalation doses, for a total of 20. It also describes sequential 3-patient cohorts under a 3 plus 3 design. Four of the five counts are not multiples of three, and the text does not describe cohort reassignment.
3. Historical MRIs. The text says each expansion patient needed at least 3 historical MRI examinations, and it reports 63 historical MRIs for 24 patients. The minimum implied count is 72. The text does not define whether an examination is the same unit as an MRI scan.
4. Tumor growth. The text reports growth of 26% (95% CI 9% to 46%) before treatment and 9% (95% CI 1% to 20%) on treatment, with a model-based change of minus 14% (95% CI minus 25% to minus 0.4%). The naive ratio 9/26 minus 1 is minus 65.4%. The paper's estimate comes from a mixed-effects model, so the printed rates do not fix the printed change.
5. Treatment-related grade 3 or higher events. The text says these occurred in 2 patients and lists four event types, which is a wording point and has no numeric check.

## Limitations & Scope of Verdict

The verdict covers two contingency checks on printed counts and percentages in the results text. It does not cover the three tables, which are image files that were not read, or the five figures apart from the figure 1 legend text. It does not cover the progression-free survival estimates or their confidence intervals, because no test statistic is printed for them. The registry historical snapshots were not retrieved, so no pre-completion registry comparison was run. No supplement files were listed in the media manifest, and the precheck flagged no retraction, expression of concern, or prior public scrutiny.

Each observation in the list above rests on a definition or denominator that the paper does not fully state, so each is listed for the reader rather than tested by a kernel check. The verdict of REPRODUCED_CLEAN applies only to the two sealed checks in this bundle.
