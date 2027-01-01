# Audit Report: Feasibility of Using Consumer-Grade Wearables Among Adolescents Presenting for Specialty Concussion Care: Prospective Longitudinal Cohort Study.

- Work ID: `psyc-pmc13797605`
- Track: `psych-behavior`
- DOI: `10.2196/100517`
- PMCID: `PMC13797605`
- Journal: JMIR pediatrics and parenting

## Target Work & Canonical Source Anchors

- `pmc_pmc13797605` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13797605&retmode=xml` (SHA-256: `83b067f9ff5ce2fe52d33b5f878ab16be0940b04cfcd0b48b6990c76c2c3c96b`)

The paper is a prospective longitudinal cohort report on Fitbit heart-rate wear among adolescents aged 13 to 18 years presenting to a specialty concussion clinic. Eighty adolescents were enrolled. Six withdrew and four were excluded because their accounts were suspended, leaving 70 in the analyses. The analysed period is the first 13 weeks of a year-long study. Wear is scored as a valid day or night when the share of minutes with heart-rate data meets a 50%, 75% or 90% threshold, and two robust linear mixed-effects models (daytime 7 AM to 9:59 PM; nighttime 10 PM to 6:59 AM) are reported in Table 2. The canonical source is the PMC JATS record above. Figures 1 to 3 are referenced in the text, but their images were not retrieved, and the PMC record lists no supplement.

## Audited Claims & Verbatim Quotes

Two text-against-table pairs were found to disagree. Both pairs concern one labelled coefficient in Table 2 and the Results paragraph that describes it.

1. Daytime, week-by-90% threshold interaction against the 50% threshold. The Results text reads "week-by-90% threshold interaction compared to the 50% threshold: β=0.05; P =.006". Table 2 prints "Wk by 90% threshold (vs 50% threshold) 0.05 0.02 0.02 to 0.083 .002". The coefficient, SE and CI are the same on both sides; the p values are not.
2. Nighttime, 90% threshold against the 50% threshold. The Results text reads "with the 90% threshold associated with significantly fewer valid nights than the 50% threshold (β=-0.4; P <.001)". Table 2 prints "90% threshold (vs 50% threshold) -0.4 0.1 -0.52 to -0.29 .003 a". The text says p is below .001 and the table prints .003.

Other statements were compared with the tables and recomputed. The weekly decline in the Abstract (β=-0.2; P<.001 for days and for nights) matches the week rows of Table 2. The enrolment figure (80 of 135 screened, 59%) and the dropout figure (6 of 80, 7.5%) reproduce. The reminder counts reproduce their printed percentages: 8 of 70 (11.4%), 12 of 70 (17.1%) and 50 of 70 (71.4%). The weekly adherence percentages reproduce as the printed mean days or nights per week divided by 7.

## Deterministic Forensic Verification

Kernel checks were run in `claim_consistency` with `mode: matched`, one per mismatched pair. Each check uses the same endpoint, arm, time, population, adjustment, scale and unit on both sides, with separate locations, and a tolerance of one half-unit at three decimals from each side. Both checks fail the tolerance and are sealed as CLAIM_CONSISTENCY_MISMATCH:

- `chk-psyc-day-wk90-p-text-vs-table2`: text 0.006 against table 0.002, difference 0.004, tolerance 0.001. Tier 2, does not affect the headline.
- `chk-psyc-night-90v50-p-text-vs-table2`: text below 0.001 ("<") against table 0.003 ("="), difference 0.002, tolerance 0.001. No value that rounds to .003 lies below .001, so the qualifier also disagrees. Tier 2, does not affect the headline.

Row counts, counted from the checks list after the final seal: kernel rows run 2, passing 0, sealed 2. Hand recomputations are listed in the inventory with their results: the Table 1 count blocks (all sum to 80 or 70), the two Table 1 mean pairs (both consistent with a recomputed excluded-subgroup mean), the reminder and synchronisation counts, the weekly percentages, and the enrolment percentages. Their values are derived from printed numbers and are stated as such in the inventory.

Three items were checked and not sealed. The daytime adherence of 3.0 days per week appears as 43% in the Results and 42% in the Discussion. Both values are inside the rounding of a mean printed at one decimal (2.95 to 3.05 days gives 42.1% to 43.6%), so this is not a finding. The Conclusions describe adequate adherence as "greater than 3 days/wk", while the Methods define adequate adherence as "greater than or equal to 3 days". The two wordings differ in the paper, but this is a wording matter and not a kernel check. The 61.1% enrolment figure in the Discussion is described as the share of patients who were approached and eligible. Removing the 3 patients without a cell phone and the 1 without Wi-Fi from the 135 screened leaves 131 (derived; equal to 80 enrolled plus 51 who declined), and 80/131 is 61.1%, so the figure reproduces alongside the 59% of all 135 screened. One wording point is noted: the Results say the 90% threshold had a "significantly steeper slope", while the printed interaction coefficient is positive (0.05) against a negative week slope (-0.2), which describes a slower decline. This is a statement about the direction of a coefficient, and no kernel check tests it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the daytime pair, the printed difference is 0.004 (derived). If the table value .002 is the printed p, the text would read P=.002. If the text value .006 is the printed p, the table row would read .006. Two references were tested against the printed coefficient and CI. Under a normal reference, the table CI (0.02 to 0.083) implies SE 0.0161 and a two-sided p of 0.0019 (derived), which rounds to .002 and matches the table. A p of .006 at β=0.05 would need an SE of about 0.0182 (derived), which would print a CI close to 0.01 to 0.09, not 0.02 to 0.083. Rounding of β and SE alone gives a very wide p range (0.00025 to 0.072, derived), so rounding alone does not settle the question.

For the nighttime pair, a p of .003 at β=-0.4 needs an SE of about 0.135 (derived). The printed SE of 0.1 rounds from 0.05 to 0.15, so SE rounding alone would permit .003. The printed CI (-0.52 to -0.29) implies SE 0.0587 and a two-sided p below 0.001 (derived). The text's bound is consistent with that reference, and the table value is not.

Both references are approximate, because the intervals come from a bootstrap and are not normal. The sealed defects therefore establish that the text and Table 2 print different p values for the same term. They do not establish which printed value is correct. Neither pair changes a significance decision: the daytime text value (.006) and table value (.002) are both below .05, and the nighttime text bound (below .001) and table value (.003) are both below .05.

## Falsification Checks & Alternative Explanations

The verdict depends on two text-against-table p-value pairs. The alternatives considered are as follows.

- Different tests or p-value methods. The paper names a robust mixed-effects model with a bootstrap for the CIs, and Wilcoxon rank-sum tests for the diagnosis comparisons. It does not name a different method for the two Table 2 places or the Results sentences about them, and the same term and model are named on both sides.
- One-sided reading. A one-sided reading of the table value gives 0.001 for the daytime term and 0.0015 for the nighttime term (derived). Neither reproduces the text value.
- Rounding of printed values. The daytime and nighttime differences exceed the two half-units at three decimals. Rounding of β and SE was tested and is discussed above.
- A second printed source for the same term. No other printed value in the paper gives .006, .002, .003, or a bound below .001 for these terms. The Abstract gives only the weekly decline.

The two checks meet the matched-context requirement: the estimate, the comparison, the population (n=70), and the model are the same on both sides. The checks do not rely on a supplement or a raw dataset, neither of which was available. The result of each check is a direct comparison of printed values, and the bootstrap-based CI references are presented as indicative only.

Items not sealed, with the reason for each:
- The 61.1% enrolment figure: it reproduces as 80 of the 131 screened patients who had a phone and Wi-Fi access.
- The "steeper slope" wording against a positive interaction coefficient: no kernel check tests the wording of a direction.
- Table 2 intercepts and CIs: bootstrap intervals are not symmetric about the estimates, so SE-based containment is not deterministic.
- The Wilcoxon rank-sum P values for the diagnosis and sports comparisons: no statistic or group sizes are printed, so these cannot be recomputed.
- The 42% and 43% values for 3.0 days per week: inside rounding.
- The Table 1 mean pairs: both consistent, and the excluded subgroup's mean is not printed, so no exact conservation check is possible.

## Limitations & Scope of Verdict

The audit covers the article text, Table 1, Table 2 and the Abstract as retrieved from the PMC JATS record. The figure images (Figures 1 to 3, including the flow diagram) were not retrieved, and no supplement is listed. The underlying participant-level data are not public (the paper states they are available on reasonable request), so no recomputation from raw data was possible. The mixed models were not refit. Their coefficients, SEs, CIs and p values were taken as printed.

The verdict is limited to the two sealed text-against-table p-value mismatches. Both are stated as printed values that disagree, and the audit does not determine which printed value is correct. The analysis of the remaining statements is limited to arithmetic from printed numbers and to the rounding bounds derived from them. No claim is made about the clinical interpretation of the findings, the representativeness of the sample, or the validity of the adherence thresholds. Those questions are outside the scope of a deterministic check.
