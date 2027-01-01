# Audit Report: Prevalence of undiagnosed hypertension and risk assessment using a validated survey in community-based screening in Amman, Jordan

- Work ID: `nutr-pmc13008244`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0345013`
- PMCID: `PMC13008244`
- Journal: PLOS ONE (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc13008244` (`jats_xml`): full text of the PubMed Central record for PMC13008244, cached as JATS XML for this review.
- Design: a cross-sectional community screening of 932 adults without diagnosed hypertension in Amman, Jordan. Blood pressure was measured by pharmacy students, and a nine-item risk questionnaire was completed. The risk score is compared with current hypertension in a 2x2 table (Table 3).
- Printed sample sizes: Table 1, Table 2 and Table 3 each sum to N = 932.
- Table 3 was moved to supplementary materials in the revision text. The supplementary files were not retrieved, so the printed Table 3 is the version checked here.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 and Table 2 counts and percentages, the Table 3 2x2 cell counts and footnote accuracy figures, and the Results and Conclusion figures. Quoted material used in the checks:

- Table 3 footnote: "OR: 19.3 (95% CI: 9.2–40.4, p < 0.001), Sensitivity: 62.8%, Specificity: 96.2%, PPV: 64.8%, NPV: 95.8%."
- Table 3 cells: "High Risk (>17) 23 16 39 Low/Mod Risk (≤17) 31 862 893 Total 54 878 932".
- Methods: "Missing data and incomplete questionnaires were excluded from statistical analysis."
- Methods: "categorical variables were presented as frequencies and percentages."
- Table 1, sex: "Male 402 (43.1%) Female 530 (56.9%)".
- Table 2, systolic stage 1: "Stage 1 130–139 141 (15.1%)".
- Table 2, diastolic normal and elevated: "Normal & Elevated <80 470 (50.4%)".

## Deterministic Forensic Verification

The bundle contains four sealed kernel checks. One is a CONTINGENCY_MARGIN_IMPOSSIBILITY discrepancy, and three reproduce within printed precision. The failing check covers the four accuracy figures in the Table 3 footnote. The three clean checks cover Table 1 sex, and Table 2 systolic and diastolic categories.

Recalculated from the printed 2x2 cells (23, 16, 31, 862), sensitivity is 23/54 = 42.6%, not the printed 62.8%. Specificity is 862/878 = 98.2%, not 96.2%. PPV is 23/39 = 59.0%, not 64.8%. NPV is 862/893 = 96.5%, not 95.8%. All four printed values differ from the recalculated values, so the check is sealed as a discrepancy.

The odds ratio is not sealed, because no kernel mode computes an odds ratio from a 2x2 table. The recalculated odds ratio is (23 x 862) / (16 x 31) = 39.97, with a Wald 95% CI of 19.2 to 83.1. The printed OR is 19.3 with a 95% CI of 9.2 to 40.4. The printed point estimate and interval do not correspond to these counts.

The Table 1 and Table 2 counts are otherwise consistent. Every categorical variable sums to 932, and every printed percentage reproduces at its printed decimals. The remaining Table 1 rows were recalculated by hand and are recorded as explained rather than sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four printed accuracy figures against the recalculated values. A different denominator could reproduce the printed figures only in two cases. For specificity, 862/896 gives 96.2%, and 896 is not a total printed anywhere in the paper. For NPV, 862/900 gives 95.8%, and 900 is not printed either. For sensitivity (62.8%) and PPV (64.8%), no integer denominator reproduces the printed percentage when the numerator is 23, at any denominator up to 5,000. The sensitivity and PPV discrepancies therefore cannot be explained by a different denominator alone.

Values derived by the reviewer are the recalculated percentages, the odds ratio, the Wald interval, and the feasible denominators. Printed values are the cell counts, row and column totals, footnote figures and Table 2 category counts. No value was read from a figure.

## Falsification Checks & Alternative Explanations

The Table 3 footnote defines none of its denominators. The four cells sum to the printed totals 54 (current hypertension), 878 (no hypertension), 39 (high risk) and 893 (low or moderate risk), so the counts themselves are internally complete.

The Methods state that missing data and incomplete questionnaires were excluded. That exclusion would reduce the analysed total below 932, but the printed total is 932, so it does not account for the printed accuracy figures.

A second issue concerns the outcome definition. The Table 3 label for the 54 participants with current hypertension is "BP ≥ 140/90". Table 2 lists 51 participants in systolic stage 2 and 3 in the hypertensive crisis category, which together give 54 systolic readings of at least 140. The same Table 2 lists 71 participants in diastolic stage 2 (at least 90). If the outcome is systolic at least 140 or diastolic at least 90, as the revision text states, the outcome group must contain at least 71 participants. The count of 54 therefore matches the systolic cells only. No kernel mode tests this cross-table definition, so it is reported as inconclusive.

The conclusion states an undiagnosed hypertension prevalence of 20.6%. This equals 192 of 932 participants, the sum of systolic stage 1 and stage 2 (141 + 51). That definition differs from the 54 participants (5.8%) in Table 3, so the prevalence figure and the Table 3 outcome are not the same measure.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1, Table 2 and Table 3 counts and the footnote accuracy figures, together with the Results and Conclusion figures quoted above. It does not cover the raw questionnaire data, the blood pressure measurement protocol, or the supplementary materials, which were not retrieved. The overall verdict is FINDING_CONFIRMED because the four accuracy figures in the Table 3 footnote do not match the printed 2x2 counts. The headline impact is recorded as affects_headline, because the paper's claim of good screening ability rests on these accuracy figures, and the printed cells give a sensitivity of 42.6%, below half. The effect is not all in one direction: specificity, NPV and the odds ratio recalculated from the same cells are higher than printed, so the association between the score and current hypertension remains. The paper does not say whether the cells or the footnote figures are the correct ones. The odds ratio, the cross-table outcome definition and the prevalence definition are listed as unsealed observations. No statement is made here about the clinical utility of the risk score.
