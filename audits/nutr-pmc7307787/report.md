# Audit Report: Children's use of race and gender as cues to social status.

- Work ID: `nutr-pmc7307787`
- Track: `nutrition-epi` (as assigned in the scaffold; the paper's subject matter is developmental psychology)
- DOI: `10.1371/journal.pone.0234398`
- PMCID: `PMC7307787`
- Journal: PLoS ONE (published 2020-06-22)

## Target Work & Canonical Source Anchors

The canonical source is the cached JATS XML for PMC7307787, anchored in the bundle as `pmc_pmc7307787` (`jats_xml`). The paper reports two pre-registered studies with children aged 3.5 to 6.9 years. Study 1 examines gender as a status cue. Its recruitment sample is stated as N = 215, and the methods state that 10 children were excluded for failing the rope-task comprehension check, leaving a final rope-task N of 195. Table 1 carries the caption "Table includes only participants whose parents reported child gender (n = 195)". Study 2 examines race as a status cue. The text states a final rope-task N of 205 after the same 10 exclusions, and Table 2 carries the caption "Table includes only participants whose parents reported child race (n = 186)". Both studies use a rope task and a wealth-matching task. The analysis is described as R with the lme4 package, using Gaussian models for the rope task and binomial models for the wealth-matching task.

## Audited Claims & Verbatim Quotes

Five printed statistics were audited. Three are Wald z-tests from the mixed models. Two are the row and column totals of the rope-task response tables.

The first claim concerns the link between rope-task and wealth-matching responses in Study 1. The paper states: "the nicer house (a stereotypical response on the wealth-matching task), β = 0.75, SE = 0.33, z = 2.27, p = 0.02." The second claim concerns a main effect of participant gender on wealth-matching responses. The paper states: "(participant gender x age), there was a main effect of participant gender only, β = -0.59, SE = 0.29, z = -1.99, p = 0.05." The third claim concerns the main effect of participant gender on social preference. The paper states: "participant gender x age), we found only a main effect of participant gender, β = -3.89, SE = 0.63, z = -6.14, p < .001."

The fourth and fifth checks use the Table 1 and Table 2 captions, which state the sample restriction, and the printed cell counts in each table. The Study 1 rope-task cells are female 13, 48, 47 and male 7, 57, 23. The Study 2 rope-task cells are minority 22, 49, 45 and White 8, 35, 27.

The analysis-plan sentence used as the methods anchor for every check reads: "Data were analyzed in R using the lme4 package [ 59 ], specifying either a Gaussian (rope task, self status) or binomial (wealth-matching, social preference) distribution."

## Deterministic Forensic Verification

Each z-statistic was converted to a two-sided p-value under the standard normal reference distribution. The printed p-values are reported at two decimal places, or as an upper bound for the third claim, so the comparison uses the rounding interval of the printed value.

Check chk-1 uses z = 2.27. The recomputed two-sided p-value is 0.02321. Rounding the statistic across its printed precision (2.265 to 2.275) gives a range of 0.02291 to 0.02351, which rounds to 0.02 in every case. The printed p = 0.02 is consistent. The p-value is derived, and the z-value is printed.

Check chk-2 uses z = -1.99. The recomputed two-sided p-value is 0.04659. Rounding the statistic across its printed precision (-1.995 to -1.985) gives a range of 0.04604 to 0.04714. The printed p = 0.05 is the two-decimal rounding of values from 0.045 to 0.055, and the whole recomputed range falls inside that interval. The printed p is consistent.

Check chk-3 uses z = -6.14. The recomputed two-sided p-value is 8.25 x 10^-10, which satisfies the printed bound p < .001.

Check chk-4 concerns the Study 1 rope-task table. The row totals are 108 (female) and 87 (male). The column totals are 20 (equal), 105 (stereotypical) and 70 (counter-stereotypical). The grand total of 195 matches both the stated subject count and the Table 1 caption. These totals are derived by summing printed cells.

Check chk-5 concerns the Study 2 rope-task table. The row totals are 116 (minority) and 70 (White). The column totals are 30 (equal), 84 (stereotypical) and 72 (counter-stereotypical). The grand total of 186 matches the stated subject count and the Table 2 caption. These totals are derived by summing printed cells.

No value in this report was read off a figure image. Every printed value comes from the article text or the table cells.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a two-sided test at alpha = 0.05, the critical absolute z-value is 1.96. The reported statistic in chk-2 (|z| = 1.99) exceeds that value by 0.03. A z-value no larger than 1.96 would change the significance decision for that effect, so the margin is narrow. The printed statistic does not fall below the threshold after rounding, because the lower bound of its rounding interval (1.985) also exceeds 1.96. For chk-1 (z = 2.27) the margin is 0.31, and for chk-3 the statistic is far above the threshold.

The rope-task margins in chk-4 and chk-5 are fixed by the printed cells. No alternative cell assignment is needed to reproduce the stated totals. Any change to one cell would change the total, so the stated subject counts constrain the table completely.

## Falsification Checks & Alternative Explanations

The first alternative is a t reference distribution with small degrees of freedom in place of the normal reference. The paper labels every one of these statistics as z, and the mixed-model sample sizes are in the hundreds, so the normal reference is the paper's own labeling and the difference would be small at these sizes. The check uses the normal reference only.

The second alternative is that the printed p-values were computed from a different test, such as a likelihood-ratio test in place of the Wald z-test. The methods anchor names only the lme4 package and the distribution family. It does not name a test for the p-values, so the audit cannot rule this out. The three z-tests reproduce under the Wald interpretation, which is the default reading of the printed z labels.

The third alternative concerns the sample restriction for Table 2. The caption restricts the table to participants whose parents reported race, which gives n = 186. The text reports a rope-task final N of 205. The difference is explained by the caption restriction, and the table's rope-task cells sum to 186, so chk-5 is consistent with the caption.

Several wealth-matching totals do not reconcile with the captions. They are reported below as discrepancies and were not counted as findings.

Discrepancy 1 concerns a one-sample comparison to chance that the text reports as t(203) = -0.42, p = .068. The recomputed two-sided p-value under t(203) is 0.675. Both values are above 0.05, so the significance decision does not change, and the difference is not counted under the rules for p mismatches that leave the decision unchanged.

Discrepancy 2 concerns the Study 1 wealth-matching table. Its cells sum to 205 (boy in nicer house 99, girl in nicer house 106), against the caption n of 195. The number 205 equals the enrolled N of 215 less the 10 comprehension exclusions. The text does not state a wealth-task N, so the difference reconciles under a denominator the paper does not state and is not counted.

Discrepancy 3 concerns the Study 2 wealth-matching table. Its cells sum to 193 (minority participants 122, White participants 71), against the caption n of 186 and the text's rope-task N of 205. No stated denominator reproduces 193. The audit flags this for review and has not counted it as a finding.

Discrepancy 4 concerns the model-based proportions in the text. The printed means of 0.49 for the overall boy-in-nicer-house proportion, 0.58 for male participants and 0.44 for female participants differ from the raw cell proportions. The raw proportions are 99/205 = 0.483, 51/91 = 0.560 and 48/114 = 0.421. The printed values are described as model estimates, so they are not deterministic from the cells and were not counted.

## Limitations & Scope of Verdict

The verdict covers five printed statistics: three z-test p-values and two rope-task table margins. It does not cover the t-statistics reported for fixed effects, because their degrees of freedom are not printed. It does not cover the Wilcoxon or other figure-based statistics, which were not read off any image. It does not cover the social preference or subjective status analyses beyond the z-test in chk-3. The supplementary materials (S1 File) were not audited, so no check depends on them.

The wealth-matching table totals (205 and 193) and the Study 1 exclusion arithmetic are reported as discrepancies rather than findings. The verdict of REPRODUCED_CLEAN applies only to the five checks listed, and it makes no claim about the remaining wealth-matching analyses.

The scaffold assigns this paper to the nutrition-epi track and the Epidemiology subfield. The paper's subject matter is developmental psychology. The track assignment is recorded here for the orchestrator and was not changed in this bundle.
