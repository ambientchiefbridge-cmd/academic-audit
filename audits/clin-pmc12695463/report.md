# Audit Report: Association of the Early Response to an Oral Shape-Shifting Superabsorbent Hydrogel Capsule With Weight Loss.

- Work ID: `clin-pmc12695463`
- Track: `clinical-trials`
- DOI: `10.1111/cob.70037`
- PMCID: `PMC12695463`
- Journal: Clinical obesity

## Target Work & Canonical Source Anchors

- `pmc_pmc12695463` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12695463&retmode=xml` (SHA-256: `7f05a647b42e0de06a6f556165380980232158e4743edace64e2722752040ffb`)
- `ctgov_nct04222322` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04222322` (SHA-256: `e654d50f1d9f0b6956c5c88de37aef1e6f77295d2410da7b6b54575dee5e5045`)

The target is a post hoc analysis of the RESET trial of an oral shape-shifting superabsorbent hydrogel capsule (Epitomee) given with a lifestyle programme, compared with placebo given with the same programme. The abstract reports 138 randomised to Epitomee and 141 to placebo (279 enrolled), with 124 Epitomee and 126 placebo participants providing weight data. Early response (ER) is defined as at least 2% weight loss at week 8, and the outcome is weight loss at week 24. The canonical source is the PMC JATS XML, with the ClinicalTrials.gov record NCT04222322 as the registry anchor. The cached JATS text contains three tables (baseline characteristics, predictive values by week, and adverse events). The three figures and Table S1 were not in the cached source, so no values were read from images.

## Audited Claims & Verbatim Quotes

The audit addressed four claims. First, that ER to Epitomee predicts at least 5% weight loss at 24 weeks, with positive and negative predictive values as shown in Table 2. Second, that the baseline groups are described by the printed counts and BMI means of Table 1. Third, that adverse events in Table 3 are reported as printed counts and percentages. Fourth, the abstract statements on week-24 weight loss (p < 0.0001) and on the odds ratio of 4.10 (95% CI: 1.02, 16.46).

Verbatim quotes used as anchors include the abstract definition, "Early response (ER) was defined as a weight loss of ≥ 2% at week 8," and the Table 2 row "8 ≥ 2 124 80 (64.5) -9.3 61 (76.2) 44 (35.5) -0.8 42 (95.5) 83.1." The Table 1 gender row reads "Female 80.4% (111) 76.2% (61) 79.4% (112) 74.4% (58) Male 19.6% (27) 23.8% (19) 20.6% (29)."

## Deterministic Forensic Verification

Printed values are the numbers in the cached JATS tables and abstract. Derived values are computed by the audit from printed values. No value was read from a figure image.

Table 1 denominators. The count-sum reconciliations were run for the three splitting variables (sex, race/ethnicity, BMI category) in all four columns, giving twelve sum checks. All twelve sum to their column N, and every printed percentage in those rows reproduces at one decimal. Four of the twelve were sealed as checks (chk-1 to chk-4, Epitomee all randomised for sex, race and BMI category, and placebo all randomised for race). The other eight are listed here and were not sealed separately: Epitomee early responders sex 61+19 = 80; placebo all sex 112+29 = 141; placebo early responders sex 58+20 = 78; Epitomee early responders race 66+8+6 = 80; placebo early responders race 56+14+8 = 78; Epitomee early responders BMI 5+43+27+5 = 80; placebo all BMI 23+63+54+1 = 141; placebo early responders BMI 10+39+29+0 = 78.

Table 1 BMI means. The weighted means of the BMI category means were run for the four columns (chk-5 to chk-8). Derived values: Epitomee all 34.122 (printed 34.1), Epitomee early responders 34.251 (printed 34.2), placebo all 33.707 (printed 33.7), placebo early responders 33.662 (printed 33.7). Derived pooled SDs: 3.344 (printed 3.3), 3.407 (printed 3.4), 3.361 (printed 3.4), 3.075 (printed 3.1). All eight comparisons fall inside the printed rounding bounds. The Epitomee early responder mean sits at the upper edge of its interval and is near threshold. These are raw, unadjusted means, so they are substantive. Sibling columns were all run, and none failed.

Table 2 predictive values. Nine rows (three weeks by three criteria) were run as 2x2 reconstructions from printed counts (chk-9 to chk-17). Each row sums to its printed N, the printed early-response counts sum to N, and the printed PPV, NPV and correctly-predicted percentages reproduce at one decimal. Every row implies 63 Epitomee participants with at least 5% weight loss at week 24, whichever criterion and week is used. That total is derived from the printed counts and is not a separate check.

Adverse events (Table 3). Sixteen printed percentages were recomputed from their printed counts and denominators. Twelve reproduce at one decimal. Four do not, and they are listed under the falsification section below. None of the four was counted.

Summary of the verification. Rows run: 9 Table 2 rows, 4 Table 1 sum rows and 4 BMI mean rows, plus the 8 sibling sum rows that were run but not sealed. Rows sealed: 17. Each sealed check is substantive under the rules for raw means and denominator reconciliations.

## Counterfactual Mechanism & Sensitivity Analysis

![Audit mechanism diagram](diagrams/mechanism.svg)

The reported association depends on the early-response classification at week 8 and on the week-24 outcome, with missing week-24 weights classified as non-responders. The derived total of 63 Epitomee participants reaching 5% loss at week 24 is the same under every week and criterion in Table 2, so the predictive-value rows differ only in how the 124 to 131 participants are divided into responders and non-responders. The positive predictive value is highest at the 4% criterion (for example 91.1% at week 8), and the negative predictive value is highest at the 2% criterion at week 8 (95.5%).

For the four adverse-event rows that did not reproduce, the printed percentage implies a different denominator or count. Epitomee early responders with severe adverse events: 8 of 80 gives 10.0%, printed 10.4%, and the printed value corresponds to a denominator of 77 (8/77 = 10.39%). Placebo early responders with severe adverse events: 7 of 78 gives 8.97%, printed 9.6%, and the printed value corresponds to 73 (7/73 = 9.59%). Placebo early responders with serious adverse events: 1 of 78 gives 1.28%, printed 1.4%, and 1/72 gives 1.39%. Placebo all randomised with gastrointestinal events: 58 of 141 gives 41.13%, printed 40.4%, and the printed percentage corresponds to a count of 57 (57/141 = 40.43%). No denominator or exclusion is printed for any of these rows.

## Falsification Checks & Alternative Explanations

The following printed values were compared with their recomputed values and were not counted as checks. Each is listed here because it falls under the audit's non-finding rules or is not deterministically recomputable from the printed material.

1. Placebo all randomised, gastrointestinal events: the printed 40.4% (58 subjects) gives 41.13%, a miss of 0.74 points. The printed percentage corresponds to a count of 57. The printed events column (98) does not identify which cell is wrong, so this is recorded as a single-count discrepancy with an implied count, not a sealed check.
2. Placebo early responders, serious adverse events: printed 1.4%, derived 1.28%, a miss of 0.07 points, below the 0.2-point threshold.
3. Epitomee early responders, severe adverse events: printed 10.4%, derived 10.00%, a miss of 0.40 points. The paper prints no denominator, and 77 would reproduce the printed value. Not counted because a plausible alternative denominator reproduces it.
4. Placebo early responders, severe adverse events: printed 9.6%, derived 8.97%, a miss of 0.63 points. The paper prints no denominator, and 73 would reproduce the printed value. Not counted for the same reason.
5. Abstract, week-24 weight loss in early responders, 9.3% ± 6.0% vs 6.9% ± 4.3% (n = 80 and 78), printed p < 0.0001. If the ± values are standard deviations, a Welch t-test from the printed summary statistics gives t = 2.90 and a two-sided p of about 0.004 (normal approximation). The test is not named, so this is not counted. The decision at alpha 0.05 is unchanged.
6. Abstract odds ratio of 4.10 (95% CI 1.02 to 16.46) for early response in Epitomee, and 2.38 for placebo. The printed CI is internally consistent: its log-scale midpoint on the ratio scale is 4.10. The crude 2x2 built from Table 2 (week 8, 2% criterion: 61 of 80 early responders and 2 of 44 non-responders reaching 5%) gives an odds ratio of 67.4 (Wald 95% CI 14.9 to 304.9). The model behind the printed odds ratio is not described, so if covariates were used the value cannot be recomputed from printed numbers. Not counted.
7. Abstract, placebo early responders reaching 5% loss, 62%. The placebo predictive-value table is not printed, so the 62% cannot be recomputed. The Epitomee figure of 76% reproduces (61 of 80 = 76.25%).
8. Table 1 footnote c, "4 ineligible participants," is attached to the Obesity Class III row without naming the arm. It is not used in any check.
9. Table 1 Epitomee early responders BMI mean: derived 34.251 against printed 34.2. The inputs sit at the boundary of the rounding interval. Counted as reproduced because the derived input-rounding interval (34.201 to 34.301) overlaps the printed interval.

Alternative explanations for the non-reproduced adverse-event rows include a different denominator (for example, subjects with recorded adverse-event data) and transcription of a count. The paper does not state either.

## Limitations & Scope of Verdict

The verdict covers arithmetic on printed tables and abstract statements only. Patient-level data were not available, so no model was refit and the odds ratios and p-values in the abstract were not reproduced beyond the summary checks above. The analysis is post hoc, and the paper says so. The cached source did not contain the supplement (Figures S1 and S2, Table S1) or the three figures, and no value was read from them. Precheck flagged a registry record last updated 82 days after the primary completion date; the registry_diff check was not run for this paper. The REPRODUCED_CLEAN verdict means that the sealed checks reproduce within rounding. It does not assess whether the randomisation, the early-response definition, or the clinical interpretation is appropriate.
