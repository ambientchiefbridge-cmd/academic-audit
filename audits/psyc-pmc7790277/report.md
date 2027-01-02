# Audit Report: Testing a mindfulness meditation mobile app for the treatment of sleep-related symptoms in adults with sleep disturbance: A randomized controlled trial.

- Work ID: `psyc-pmc7790277`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0244717`
- PMCID: `PMC7790277`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7790277` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7790277&retmode=xml` (SHA-256 as recorded in `source_snapshot.json`)

The target is a 2021 randomized controlled trial of a commercial mindfulness meditation app (Calm) in adults with elevated insomnia symptoms (Insomnia Severity Index above 10). The trial registration is NCT04045275. The analysed sample is 263 participants, 124 assigned to the intervention and 139 to a wait-list control, with assessments at baseline, four weeks and eight weeks. Fatigue (Fatigue Severity Scale) is the primary outcome; daytime sleepiness and pre-sleep arousal are secondary. Sleep quality was measured with daily diaries in the intervention arm only and analysed with multilevel models. The canonical source is the PMC JATS record above. Supplementary files are listed for the article and were not retrieved.

## Audited Claims & Verbatim Quotes

The audit compared the abstract with the Results, recomputed the nighttime-awakenings path from its printed coefficient and standard error, recomputed the baseline fatigue attrition t test, and checked the participant and attrition arithmetic against Table 1 and the Results text. Quotes are taken from the cached JATS record.

- Abstract: "significantly decreased daytime fatigue (p = .018) as well as" and "cognitive (p = .005) and somatic (p < .001) pre-sleep arousal".
- Results, fatigue: "The significant group × time interaction was significant ( F = 3.30, p = .04, d = 0.23)".
- Results, cognitive pre-sleep arousal: "cognitive pre-sleep arousal ( F = 6.90, p = .001, d = 0.33)".
- Results, sleep pattern: "There were no significant changes in the frequency of nighttime awakenings (coefficient = -0.01, SE = 0.30, p = .64, d = 0.01)".
- Results, attrition: "There were also no differences in baseline fatigue ( t = 1.12, p = .24)".
- Methods: "Models were estimated using Hierarchical Linear and Nonlinear Modeling (HLM 8)".

## Deterministic Forensic Verification

Four checks are sealed in `proof.json`, all discrepant, with no effect on the headline. Three are tier 2 and the attrition t test is tier 3. Two compare printed values in two places, and two compare a printed p with its own printed inputs.

1. `claim_consistency`, matched mode, fatigue group by time p-value: abstract p = .018 against Results p = .04 for the same intent-to-treat interaction. The gap of 0.022 is about four times the combined half-unit tolerance of 0.0055. Result: CLAIM_CONSISTENCY_MISMATCH.
2. `claim_consistency`, matched mode, cognitive pre-sleep arousal group by time p-value: abstract p = .005 against Results p = .001. The gap of 0.004 exceeds the tolerance of 0.001. Result: CLAIM_CONSISTENCY_MISMATCH.
3. `regression_consistency`, nighttime awakenings: coefficient -0.01, SE 0.30, printed p = .64. The recomputed two-sided p is about 0.97. Result: REGRESSION_CI_STAT_IMPOSSIBILITY.
4. `regression_consistency`, baseline fatigue in dropouts against completers: t = 1.12, printed p = .24. The normal limit gives p = .263, and .261 to .265 over the rounding of t. Smaller degrees of freedom give a larger p, so no choice of df reaches .245, the top of the printed value's rounding range. Result: REGRESSION_CI_STAT_IMPOSSIBILITY.

Counts for this bundle, taken from the script after the last change: four checks run, four sealed, all four discrepant. No reproduced checks were sealed because the substantive passing tests available in this paper are not bindable: Table 1 block totals are not printed, and the F and t tests do not print their degrees of freedom.

Checked and consistent (not sealed). Table 1 percentages reproduce on their own block sums: race and marital status and gender on 259, income on 257, education on 258, and the Hispanic share on 257 or 258. The sleep-condition rows are multi-select, so they are not a partition; all six reproduce on a common base of 254, which matches the text figure of 40.55% for at least one condition (103 of 254). The text figures of 70.16% with education (181 of 258), 74.90% female (194 of 259) and 86.05% non-Hispanic (222 of 258) reproduce. The 44 attrition cases (8 and 4 dropouts, 15 and 17 lost) give 17% of 263. Chi-square values reproduce with the degrees of freedom implied by their categories: gender 0.55 gives p = .760 (df 2), race 2.31 gives .679 (df 4), income 2.38 gives .794 (df 5), education 2.67 gives .751 (df 5), marital status 2.47 gives .781 (df 5), ethnicity 3.20 gives .074 (df 1), and the age t of 1.14 gives .255 (df 261). These degrees of freedom are not printed, so none was sealed. The attrition chi-square 0.56 gives p = .454 at df 1; over the rounding bounds of the statistic it spans .452 to .456, which includes the printed .46 at its upper edge, so it is treated as inside rounding.

Table 2 change differences. The fatigue difference is printed as 0.2; the raw means give 0.3, and the rounding bounds give 0.1 to 0.5, so it is inside rounding. The ESS difference of 1.1 and the cognitive arousal difference of 2.0 match the raw means exactly. The somatic arousal difference is printed as 2.6 (CI 2.1 to 3.5), but the raw means give 2.1, with rounding bounds of 1.9 to 2.3. The paper analyses intent-to-treat models and does not state that this column uses raw means, so the result is not deterministic and is listed as unsealed.

Table 3 and the Results path statistics. Each printed p was tested across degrees of freedom from 1 to the normal limit over the rounding bounds of coefficient and SE. Sleep latency (-0.90, SE 0.30, p = .02) spans .002 to .209, which contains the printed value; the same holds for usage (p = .08), the time by usage interaction (p = .04) and the time coefficient (p = .001). These are not findings because the degrees of freedom are not stated. The Table 3 sleep-quality intercepts and time effects are consistent.

Unsealed items. The F values in the Results print no degrees of freedom, and the F kernel needs both, so none is sealed. One of them is still doubtful. The time effect on cognitive pre-sleep arousal is printed as F = 6.34, p < .001. With three assessments the numerator df is at most 2, and p is then at least .0018 for any denominator df; a sphericity correction would raise it further. The other F values agree with their printed p for a numerator df of 2 (time and interaction) or 1 (group). The text gives 42.7% non-White and points to Table 1, where White is 58.3%, which leaves 41.7% (108 of 259). Table 1 prints no non-White count or race total, so the comparison rests on a sum of four rows and is unsealed. The text gives 58.12% of sessions at night as a mean of participant percentages, while the Discussion gives 52% of sessions; these are different statistics, and the paper does not define the second. The abstract reports 640 recruited while the Methods report 274 enrolled, which are different stages of recruitment. The G*Power sample-size statement was not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the two abstract mismatches, the values are printed with different decimals and the gap exceeds the combined rounding tolerance in both cases. The Results F statistics give p values of .04 (F = 3.30) and .001 (F = 6.90) when the numerator df is 2 and the denominator df is large, which matches the Results. The abstract values would require a different F or numerator df, and neither is printed. Both Results values and both abstract values are below .05, so the significance decisions do not change.

For the baseline fatigue t test, a t of about 1.175 would give the printed p of .24, and a p of .26 would fit the printed t. The comparison is nonsignificant in either case.

For the awakenings coefficient, the printed values give z of 0.033. Over the rounding bounds of the coefficient and SE, the two-sided p is between 0.959 and 0.990 for every degree-of-freedom choice from 1 to the normal limit. The printed p of .64 lies outside that range. A standard error of 0.03 instead of 0.30 would give p of about 0.74 under the normal reference, which still does not reproduce .64. The nonsignificant conclusion is the same under each value.

## Falsification Checks & Alternative Explanations

For the abstract comparisons the alternative explanations considered were a different population, a different test, and a different numerator degree of freedom. The paper states intent-to-treat for both passages and describes per-protocol results as similar, so the population is the same. The F statistics in the Results are the only test-level information printed, and they do not reproduce the abstract values with any stated numerator df.

For the awakenings coefficient the considered alternatives were degrees of freedom from 1 to the normal limit, a multiple-testing correction (which can only raise p), rounding of the coefficient and SE within their half units, and a single-digit error in the SE. None reproduces .64. The methods statement about HLM estimation appears in the sleep-quality paragraph; the awakenings model is not named separately, so the estimation method for that path is stated only by inference.

For the attrition t test the alternatives considered were a smaller df or an unequal-variance test, both of which raise p, and a one-tailed test, which would give about .13. None gives .24.

The Table 2 somatic arousal difference was not sealed because the paper does not say whether the between-group differences are raw-mean differences or model-based estimates. This limits any conclusion about that cell.

## Limitations & Scope of Verdict

The verdict covers the printed values in the cached JATS record and the kernel checks in `proof.json`. It does not assess the trial design, the blinding, the randomization procedure, the choice of outcome measures, the app's content, or whether the wait-list comparison supports the causal interpretation the authors draw. The authors state that participants were not blinded and that sleep quality was measured only in the intervention arm.

All four sealed discrepancies concern reporting rather than the direction of any effect. The two abstract p values stay below .05 in both places. The awakenings and attrition discrepancies concern nonsignificant results whose conclusions are unchanged under either reading. The verdict does not say which value is correct; it says that the printed values cannot all be correct as printed.

Not retrieved: the supplementary files listed for this article. Statements here are limited to printed numbers and stated arithmetic.
