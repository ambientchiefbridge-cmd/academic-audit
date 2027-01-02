# Audit Report: Comparative impacts and cost-effectiveness of tuberculosis systematic screening strategies in prisons in Brazil, Colombia, and Peru: A mathematical modeling study.

- Work ID: `appl-pmc13258141`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1004739`
- PMCID: `PMC13258141`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The target is a dynamic compartmental transmission model of tuberculosis screening in prisons in Brazil, Colombia and Peru. The model simulates annual or biannual prison-wide screening, alone or with entry and exit screening, from 2026 to 2035, with a 10-year analytic horizon. The canonical source is the PMC JATS XML for PMC13258141, retrieved under SHA-256 `7d266c8b290eec1b8e91f22e5aebf813f13d1dd1b9ca799b3717382ea1f4337b`. The outputs examined are Table 1 (accuracy and per-unit costs of the screening tests), Table 2 (DALY parameter distributions), Table 3 (costs, DALYs averted and incremental cost-effectiveness ratios for the strategies on the efficiency frontier), and the Abstract, Results and Discussion text that cites them.

Before any test was run, the three tables were read in full and the text was searched for p values, F, t, chi-square, rank-sum statistics, counts and percentages. The article prints no p values or test statistics, so the nhst scan returned zero hits. The text does print counts and percentages (intervention impacts, sensitivity proportions, iteration shares) and the ICER values that are also printed in Table 3. No trial registry, dataset, or code repository was part of the source set. The S1 Appendix (Tables A to G and Figures A to I) was not downloaded, so any claim that depends only on it is listed as untested below.

## Audited Claims & Verbatim Quotes

The Abstract states that "the incremental cost per DALY averted of adding entry and exit screening was $2,984 (Brazil), $2,925 (Colombia), and $645 (Peru)". The Results state that upgrading to "the combination of entry, exit, and biannual screening with CXR-CAD had an ICER of $2,984 in Brazil and $2,925 in Colombia", and that "with ICERs of $15,416 in Brazil and $16,207 in Colombia" the added symptom screening was above the thresholds. A separate Results sentence gives "In Peru, the ICER for moving from strategy 3 to 4 was $4,158".

The Results also state that biannual CXR-CAD averted, on average, 58% more DALYs than annual screening in Brazil, 35% more in Colombia and 46% more in Peru, citing Table 3. The Abstract gives a prison incidence reduction of 61% to 87% and a population reduction of 18% to 28% for entry, exit and biannual CXR-CAD. The Discussion says biannual CXR-CAD alone remained cost-effective at prison incidence levels as low as 200 to 400 per 100,000, while the Results give thresholds of approximately 210, 300 and 440 per 100,000 for Brazil, Colombia and Peru.

The six quoted ICER values were each sealed as a text-against-table check. Their verbatim source locators are the Results clause for the Brazil and Colombia strategy 3 values, the Abstract for Peru at 645, the Results sentence for strategy 4 in Brazil and Colombia, and the Results sentence for Peru at 4,158, with the matching Table 3 rows as the second locator in every case.

## Deterministic Forensic Verification

Six `claim_consistency` checks were run in `matched` mode, one for each quoted ICER. Each compares the text value with the Table 3 value for the same country and strategy, under identical endpoint, arm, time horizon, population, adjustment, scale and unit fields. Rows run: 6. Rows passed: 6. Rows sealed: 6. No mismatch was found.

The kernel has no mode for cost-effectiveness arithmetic, so the Table 3 ratios were checked by hand. Each ICER is the incremental cost divided by the incremental DALYs against the previous frontier row. Each printed cost and DALY count was treated as rounded to the nearest unit. Under that rule the difference of two rounded costs is known to within 1 unit, and the increment printed in the table is known to within 0.5 unit. The ICER range was intersected with the printed ICER plus or minus 0.5. All 12 printed ICERs fall inside the reachable range (12 of 12). The tightest case is Brazil biannual CXR-CAD, printed as 565, where the feasible unrounded value lies between 565.1 and 565.5 and the point ratio from the printed increments is 568.8.

The cost increments equal the difference of the printed costs in 9 of 12 rows. The three that differ (all Peru) differ by one dollar: annual CXR-CAD 27,255 against 27,254, biannual CXR-CAD 15,500 against 15,501, and entry, exit and biannual CXR-CAD 37,527 against 37,526. The DALY increments equal the difference of the printed DALY counts in 9 of 12 rows. The three that differ differ by one DALY: Brazil entry, exit and biannual CXR-CAD 39 against 38, Colombia biannual CXR-CAD 43 against 42, and Colombia symptom-plus-CXR-CAD 5 against 4. Each of these differences is inside the plus or minus 1 bound for a difference of two rounded integers, so none is a finding.

The percentages in the Results were recomputed from the printed DALY counts. Brazil gives a point of 57.6% with a rounding range of 56.6% to 58.6%, consistent with the printed 58%. Peru gives 45.8% with a range of 45.5% to 46.1%, consistent with the printed 46%. Colombia gives 35.8% with a range of 34.9% to 36.8%. The printed 35% is reachable only from the low end of that range, and it is recorded here as near a threshold rather than as a finding. The Abstract prison range has ends of 61.4% and 86.5% from the Results; the 87% endpoint follows only under round-half-up of 86.5. The population range has ends of 17.8% and 28.4%, consistent with 18% and 28%.

Rows with a printed ICER that sit near a rounding edge are Brazil biannual CXR-CAD (565) and Colombia biannual CXR-CAD (654, feasible range 653.5 to 654.5). Peru entry, exit and biannual CXR-CAD, printed as 645 in both Table 3 and the Abstract, has a point ratio of 647.0 from the printed increments and a feasible range of 644.5 to 645.5 after the intersection; the printed value is inside that range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The ICER is a ratio with a small denominator for the symptom-plus-CXR-CAD rows, so a change of one DALY moves it by a large amount. Holding the printed incremental cost fixed, the DALY increment that would reproduce each printed ICER exactly is 38.36 for Brazil entry, exit and biannual CXR-CAD (printed increment 38), 12.37 for Colombia (printed 12), 58.18 for Peru (printed 58), 10.37 for Brazil symptom-plus-CXR-CAD (printed 10), 4.39 for Colombia symptom-plus-CXR-CAD (printed 4), and 25.27 for Peru symptom-plus-CXR-CAD (printed 25). These values are derived from the printed costs and ICERs and show how close each printed ICER sits to the rounding edge of the DALY increment. The largest sensitivity is in the Colombia symptom-plus-CXR-CAD row, where a DALY increment of 4 and of 5 give ICERs of 17,785 and 14,228, and the printed 16,207 lies between them.

The Results also state 24 point estimates with 95% uncertainty intervals for prison and population incidence and reductions. All 24 points lie inside their printed intervals. Containment alone is not a substantive check, so these are listed and not sealed.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed ICER uses the base-case scenario rather than the previous frontier row. Against the base case, entry, exit and biannual CXR-CAD would give 791 (Brazil), 498 (Colombia) and 118 (Peru) per DALY, none of which matches the printed 2,984, 2,925 or 645. The printed values therefore follow the previous-frontier definition stated in the Methods, and that definition is the one used here.

The second alternative is that the values are per 100,000 population rather than absolute. Costs and DALYs are both standardized per 100,000 population, so the factor cancels in the ratio and the ICER is unchanged.

The third alternative is that the printed increments are rounded from unrounded values. The one-unit differences in the DALY increments and the three one-dollar cost differences fit that explanation, so they are recorded as rounding and not as findings.

The fourth alternative is a different model run or a different discounting scheme between the text and the table. The Methods state that costs and DALYs are discounted at 3% annually and that the ICER is defined per additional DALY. The same printed ICER values appear in the Abstract, the Results and Table 3, and no alternative version of the values is printed. This is recorded as a shared adjustment statement on both sides of each matched check, which is the basis of the comparison.

The fifth alternative concerns the Discussion range of 200 to 400 per 100,000 against the Results thresholds of approximately 210, 300 and 440. The Peru threshold of 440 lies above the top of the Discussion range. The Discussion wording is "as low as", which may be intended as a summary across countries. The prose range cannot be tested against point thresholds with any kernel mode, so this is reported as unsealed.

The sixth alternative concerns Table 1. The symptom-screen sensitivity of 51% (30% to 70%) in Table 1 and the 51% (30% to 70%) of infectious TB assumed symptomatic in the Methods carry the same numbers. They describe different quantities, so they are not treated as a match. The combined symptom-plus-CXR-CAD row (sensitivity 89, specificity 52) is consistent with the either-positive rule: its sensitivity is at least that of its larger component and its specificity is at most that of its smaller one.

Claims about the S1 Appendix, including the 33% to 58% and 20% to 28% greater reductions, the 87% to 92% DALY share for pooled Xpert, and the no-CXR-CAD ICERs of 3,607, 2,551 and 642, were not retrieved. They are untested.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on a narrow basis. Six matched text-against-table checks were sealed, and the Table 3 arithmetic was verified by hand with rounding bounds. The kernel has no mode for incremental cost-effectiveness arithmetic, so the hand recomputation is stated here and is not a sealed check. The verdict covers the printed values only. It does not cover the model code, the calibration, the uncertainty distributions, or the sensitivity analyses reported only in the supplementary appendices, which were not downloaded. Two Results statements depend on those appendices and remain untested. No finding is claimed. The one unsealed discrepancy is the Discussion threshold range, recorded above with both printed values. The Colombia 35% DALY percentage is recorded as near its rounding edge. The verdict does not evaluate the modeling assumptions, the choice of willingness-to-pay thresholds, or the external validity of the parameters.
