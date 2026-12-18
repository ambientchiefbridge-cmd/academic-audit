# Audit Report: Race, ethnicity, community-level socioeconomic factors, and risk of COVID-19 in the United States and the United Kingdom.

- Work ID: `nutr-pmc8285255`
- Track: `nutrition-epi`
- DOI: `10.1016/j.eclinm.2021.101029`
- PMCID: `PMC8285255`
- Journal: EClinicalMedicine

## Target Work & Canonical Source Anchors

- `pmc_pmc8285255` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8285255&retmode=xml` (SHA-256: `bbdf47b3cafe5f3aa7e037cd13217ba975e761f6f0e15507bb6ab007a16dda85`)
- `ctgov_nct04331509` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04331509` (SHA-256: `6b71bb5b42098692f1d1aaaf3a8e1e46d995848a220f44764c95cf5715de954a`). This record was retrieved into the snapshot but no registry-claim row was run against it.

The paper is a cross-sectional analysis nested within a prospective cohort of 2,102,364 participants who reported race and ethnicity through the COVID Symptom Study smartphone application (Methods 2.1). It reports age-adjusted, comorbidity-adjusted and occupation-adjusted odds ratios for a positive COVID-19 test by race and ethnicity in the US (Table 3) and the UK (Table 4), the association of community deprivation with contact and infection (Table 5), and structural equation mediation percentages (Table 6). The JATS full text contains six tables. Tables 1 to 6 are present as cell text, and the four figures are not part of the audited values.

Every number in this report is printed in the source, derived by an arithmetic step stated in the row, or the output of a deterministic kernel check. No value was read off a figure image.

## Audited Claims & Verbatim Quotes

Quotes were extracted with `desk.py quote` and reproduced from the JATS full text.

1. Cohort size (Methods 2.1): "nested within a prospective cohort of 2,102,364 participants who reported race and ethnicity through the COVID Symptom Study smartphone application".
2. Race counts, US (Table 1): "No. participants 210961 8140 19277 11596 8814".
3. Race counts, UK (Table 2): "No. participants 1736547 10949 37638 6828 5762 1713 44139".
4. Frontline healthcare worker percentages, US (Table 1): "Frontline healthcare worker, % 8.7 10.5 9.6 9.9 8.6".
5. Healthcare worker counts, US (Table 3): "No. of participants 18343 856 1849 1146 759".
6. Frontline healthcare worker percentages, UK (Table 2): "Frontline healthcare worker, % 5.6 13.4 10.1 7.1 6.4 14.1 5.1".
7. Healthcare worker counts, UK (Table 4): "No. of participants 97671 1470 3805 485 371 241 2272".
8. Age-adjusted ORs, US (Table 3): "1.52 (1.36-1.71)" for Black and "1.73 (1.62-1.85)" for Hispanic participants.
9. Age-adjusted ORs, UK (Table 4): "1.41 (1.23-1.61)" for Black, "1.56 (1.46-1.67)" for South Asian and "1.54 (1.32-1.79)" for Middle Eastern participants.
10. Model specification (Methods 2.7): "We performed logistic regression analysis conditioned on age, sex, and date of study entry".

The audited claims are the internal consistency of the race and ethnicity counts with the stated cohort, the healthcare worker percentages in Tables 1 and 2 against the counts in Tables 3 and 4, and the age-adjusted odds ratios and intervals for the headline minority groups in Tables 3 and 4.

## Deterministic Forensic Verification

Rows run: 8. Rows sealed: 8. Rows released: 0.

Row chk-1-cohort-race-partition (kernel mode `flow`, check type `claim_consistency`). The twelve printed race and ethnicity counts (five US, seven UK) are declared a partition of the cohort. US counts sum to 258,788 and UK counts sum to 1,843,576, so the total is 2,102,364, equal to the printed cohort with zero difference. Verdict: REPRODUCED_CLEAN.

Row chk-2-us-hcw-share-percentages (kernel mode `contingency`, percentage items). For each US group the printed healthcare worker count from Table 3 is divided by the Table 1 participant count. Derived shares: White 8.695 percent (printed 8.7), Black 10.516 (printed 10.5), Hispanic 9.592 (printed 9.6), Asian 9.883 (printed 9.9), more than one or other race 8.611 (printed 8.6). All five reproduce at one decimal. The kernel was given a single-row table of the printed counts only so that the required field is populated; no p-value was requested. Verdict: REPRODUCED_CLEAN.

Row chk-3-uk-hcw-share-percentages (kernel mode `contingency`, percentage items). Derived shares: White 5.624 (printed 5.6), Black 13.426 (printed 13.4), South Asian 10.110 (printed 10.1), Middle Eastern 7.103 (printed 7.1), Chinese 6.439 (printed 6.4), East or Southeast Asian 14.069 (printed 14.1), more than one or other race 5.147 (printed 5.1). All seven reproduce at one decimal. Verdict: REPRODUCED_CLEAN.

Row chk-4-us-black-age-adj-or (kernel mode `log_ratio_ci_midpoint`). Printed OR 1.52, 95 percent CI 1.36 to 1.71. Implied log-scale midpoint 1.525 (rounds to 1.52). Asymmetry z 0.056. Verdict: REPRODUCED_CLEAN.

Row chk-5-us-hispanic-age-adj-or (same mode). Printed OR 1.73, CI 1.62 to 1.85. Implied midpoint 1.731. Asymmetry z 0.020. Verdict: REPRODUCED_CLEAN.

Row chk-6-uk-black-age-adj-or (same mode). Printed OR 1.41, CI 1.23 to 1.61. Implied midpoint 1.407. Asymmetry z 0.029. Verdict: REPRODUCED_CLEAN.

Row chk-7-uk-south-asian-age-adj-or (same mode). Printed OR 1.56, CI 1.46 to 1.67. Implied midpoint 1.561. Asymmetry z 0.028. Verdict: REPRODUCED_CLEAN.

Row chk-8-uk-middle-eastern-age-adj-or (same mode). Printed OR 1.54, CI 1.32 to 1.79. Implied midpoint 1.537. Asymmetry z 0.024. Verdict: REPRODUCED_CLEAN.

Rows near a threshold. Four percentage rows sit close to a rounding edge. The UK more than one or other race share is 5.147 percent, 0.003 below the 5.15 edge; the printed count is 2272, and a count of 2274 would give 5.152 and round to 5.2. The UK Chinese share is 6.439 percent, 0.011 below the 6.45 edge; a count of 372 would give 6.454 and round to 6.5. The UK Black share is 13.426 percent, 0.024 below the 13.45 edge, and the UK East or Southeast Asian share is 14.069 percent, 0.019 above the 14.05 edge. All four reproduce as printed. The midpoint rows are far from their flag level: the kernel flags only when the asymmetry z reaches 0.35, and the observed values are 0.020 to 0.056.

Discrepancies seen but not counted. First, Results 3.3 states "age-adjusted ORs ranging from 1.25 to 1.88" and cites Table 4. No age-adjusted value in Table 4 equals 1.25 or 1.88. The printed age-adjusted ORs for the three groups named in that sentence are 1.41, 1.56 and 1.54, and their intervals span 1.23 to 1.79. The range does not map to one printed cell, so it was not sealed as a finding; it is flagged for reviewer decision. Second, Results 3.2 describes "similar increases in risk among Black and Hispanic HCWs". Table 3 gives an age-adjusted OR of 1.51 (1.14-2.00) for Black healthcare workers and 1.26 (1.04-1.51) for Hispanic healthcare workers, compared with 1.52 and 1.73 for the overall populations. This is a description of the printed values, not a numeric mismatch, and is recorded for the reader.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the cohort partition the sum is exact integer arithmetic, so no rounding tolerance applies. A single count changed by one anywhere in the twelve cells would change the total and produce a flow mismatch. The printed cohort total matches the sum exactly.

For the percentage rows the kernel accepts a printed one-decimal value when it is a rounding variant of the derived share. A row would flag only if the derived share fell outside the printed value's rounding band. The sensitivity observations are the counts that would move a share out of its band: 2274 instead of 2272 for UK more than one or other race, and 372 instead of 371 for UK Chinese, as stated above. These are derived, not printed, and they show how close two rows sit to their edges; they do not indicate a discrepancy in the printed values.

For the midpoint rows the kernel uses the printed ratio, the printed bounds and the z value for the log-scale standard error. The implied midpoints are 1.525, 1.731, 1.407, 1.561 and 1.537. A ratio would be flagged only if it differed from the implied midpoint by more than the larger of 2.5 half-units and 3 percent of the ratio, with non-overlapping rounding intervals and an asymmetry z of at least 0.35. None of the five rows approaches that condition.

## Falsification Checks & Alternative Explanations

Symmetry assumption. The midpoint checks assume that the printed intervals are symmetric on the log scale, as Wald intervals from logistic regression are. The Methods state that inverse probability weighting was applied (Methods 2.7). Weighting does not change the log-scale symmetry of a Wald interval, and the five midpoint rows reproduce, so no alternative interval method is needed to explain them. If the authors used a profile-likelihood or sandwich interval, the midpoint test would be less informative, and the printed intervals would be the reported quantity rather than a recomputed one.

Participants without race. Methods 2.3 excludes participants who did not report race or chose "prefer not to say". The cohort count of 2,102,364 is stated as the population of participants who reported race and ethnicity (Methods 2.1). The partition check therefore tests the stated definition, and the exact sum is consistent with it.

Cross-table case sums. The printed US case counts in Table 3 (6972, 413, 1352, 258, 362) sum to 9357, and the US infection counts by quintile in Table 5 (1281, 1556, 1810, 2056, 2654) also sum to 9357. The UK case counts in Table 4 sum to 42,628, and the UK infection counts in Table 5 also sum to 42,628. Both pairs are two partitions of the same case set, and they agree. Neither total is printed, so the kernel flow check could not bind them, and the agreement is recorded as a derived observation rather than a sealed row.

Mediation percentages. The Table 6 totals are consistent with their printed components only within the bounds set by the "<1.0%" entries. For example, the UK Middle Eastern row has components 2.2 and 1.3 plus two "<1.0%" entries summing to 0.8 to reach the printed total of 4.3. This is a derived feasibility observation. The structural equation model is not printed, so the percentages were not recomputed.

Sibling variables. The rule for conservation checks requires the same test on sibling variables. The other percentage rows in Tables 1 and 2 (sex, age bands, BMI bands, comorbidities, medications, smoking, contact with cases) have no printed counts, so the same reconciliation cannot run on them. They are recorded as untested rather than passed.

Registry. The ClinicalTrials.gov record for NCT04331509 is in the snapshot, but no row compares a registry-listed outcome with the paper, so no registry_diff check was run.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the eight sealed checks: one cohort partition, two healthcare-worker percentage reconciliations and five age-adjusted odds-ratio midpoint checks. It does not assess the adjusted odds ratios other than the five named, the deprivation odds ratios in Table 5, the mediation percentages in Table 6, the figures, the supplementary tables, or the causal interpretation of the mediation analysis. The printed counts were not compared with any raw data, and the inverse probability weights are not reproduced. The one discrepancy, the UK age-adjusted range in Results 3.3, is documented here and is not part of the sealed verdict; a reviewer should decide whether it warrants a separate finding. The checks are substantive because each recomputes a printed count total, a printed percentage from printed counts, or an internal odds-ratio interval from printed bounds, and none of them relies on interval containment alone.
