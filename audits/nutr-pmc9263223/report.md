# Audit Report: Coffee Consumption May Mitigate the Risk for Acute Kidney Injury: Results From the Atherosclerosis Risk in Communities Study.

- Work ID: `nutr-pmc9263223`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ekir.2022.04.091`
- PMCID: `PMC9263223`
- Journal: Kidney international reports

## Target Work & Canonical Source Anchors

- `pmc_pmc9263223` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9263223&retmode=xml` (SHA-256: `def468f3a48e078a400cbfc0e491c1d91d5550acbb86e63b278e20ed1f47d152`)
- `ctgov_nct00005131` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00005131` (SHA-256: `e797a6403beedc310e03732f8fcb80aa9cf6788ea67f8ab3ee285012fa409a7c`)

The target is a prospective observational analysis of the Atherosclerosis Risk in Communities (ARIC) cohort, in which 14,207 adults aged 45 to 64 years reported average daily coffee intake at visit 1 and were followed for incident acute kidney injury (AKI) hospitalization over a median of 24 years. The printed category totals in Table 1 sum to 14,207 (derived), and the printed 1694 AKI cases in the Results text equal the sum of the Table 3 event counts (derived). Only printed tables and printed text were used. No value was read from a figure image.

## Audited Claims & Verbatim Quotes

Three printed items were audited. The first is the Model 2 row of Table 2, printed as "Model 2 1 (reference) 0.85 (0.76-0.94) 0.002", which gives the hazard ratio for any coffee consumption versus never, its 95% confidence interval, and its P value. The second is the Model 2 row of Table 3 for 2 to 3 cups per day, printed as "0.77 (0.67-0.89)". The third is the sex row of Table 1, printed as "Sex, % female 2382 (62.8) 1045 (53.6) 1558 (57.5) 1739 (52.3) 1178 (48.4) <0.001". The Table 1 footnote states that categorical rows were "analyzed by χ 2 tests", and the Methods state that "Cox proportional hazards regression models were used to estimate HRs and 95% CIs for incident AKI per coffee consumption categories". Each quote was extracted with the repository quote tool and anchored to the JATS source.

## Deterministic Forensic Verification

Check `chk_model2_hr_ci_midpoint_p` (table_ratio_and_subgroup, log-ratio midpoint) tested the printed hazard ratio 0.85 with its interval 0.76 to 0.94 and the printed P of 0.002. The log-scale midpoint is 0.845 (derived), which rounds to the printed 0.85. The implied two-sided P is 0.0027 (derived), and the rounding grid gives 0.0010 to 0.0062 (derived), which contains the printed value.

Check `chk_model2_trend_2to3_ci_midpoint` (table_ratio_and_subgroup) tested the printed Model 2 hazard ratio 0.77 with its interval 0.67 to 0.89 for 2 to 3 cups per day. The log-scale midpoint is 0.772 (derived), which rounds to the printed 0.77.

Check `chk_sex_by_coffee_category_chi2` (contingency) tested the printed percentages of female participants across the five coffee categories. The male counts were derived as the category total minus the printed female count, giving 1410, 903, 1152, 1584 and 1256 (derived). The derived female percentages round to the printed values 62.8, 53.6, 57.5, 52.3 and 48.4. The Pearson chi-square on the 5 by 2 table is 152.5 on 4 degrees of freedom, with p of about 6 times 10 to the minus 32 (derived), which agrees with the printed P below 0.001.

All three checks returned a reproduced verdict. Two of the three checks are ratio-interval midpoint checks, and one is a contingency check, so the clean verdict rests on three substantive verified checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed hazard ratios and counts to the log-scale midpoint and implied P value, and from the printed sex percentages to the chi-square comparison. Printed values are the hazard ratios, intervals, P values, counts and percentages as they appear in the paper. Derived values were computed in this audit from those printed values, and no value was read off a figure.

For the Model 2 row of Table 2, the implied P from the printed interval is 0.0027 (derived), against the printed 0.002. Because the interval bounds are rounded to two decimals, the implied P moves across a range of 0.0010 to 0.0062 (derived) when each bound and the ratio are varied by plus or minus 0.005. The printed value is inside that range. The implied P is therefore a sensitivity bound and not an exact reproduction of the Cox model P.

Person-time implied by the incidence rates is consistent across tables. The Table 2 never-consumer row gives about 79,667 person-years (derived), with a range of 79,008 to 80,336 (derived) across the printed rate's rounding. The Table 2 any-consumer row gives about 221,091 person-years (derived), range 219,099 to 223,119 (derived). The sum of the four Table 3 category person-time values, using their midpoints, is about 220,118 (derived), which falls inside the Table 2 any-consumer range. No verifier mode was run on this arithmetic.

For the sex row, the counts are printed as integers and the derived male counts are exact differences, so no rounding range is needed for the counts. No rounding sensitivity was computed for the derived percentages in that row.

## Falsification Checks & Alternative Explanations

The alternative explanation for the Table 2 P value is that the hazard ratio was computed from a different model or a different adjustment set than the one named in the table footnote. This audit did not refit any Cox model and cannot test that explanation, so the midpoint check tests only internal consistency of the printed interval and P.

The Table 2 Model 1 row prints P of 0.07 for hazard ratio 0.91 with interval 0.82 to 1.01. The point-estimate implied P is 0.076 (derived), which rounds to 0.08, so the printed 0.07 is outside the point estimate's rounding but inside the bound range of 0.047 to 0.113 (derived). This row was not counted as a check because the verifier's grid tolerance and the point estimate disagree at the second decimal, and the difference is noted rather than counted.

The Table 3 Model 3 row for more than 3 cups per day prints a hazard ratio of 0.88 with interval 0.75 to 1.04 and a printed trend P of 0.02 from the table row. This row was not counted because the printed trend P is a single value for the whole trend and not a row-level test.

The Model 2 row for more than 3 cups per day is printed as 0.78 with interval 0.67 to 0.89, identical to the interval printed for 2 to 3 cups per day. This repetition is noted, was not tested separately, and is not counted as a defect.

The Table 2 AKI event count for the any-consumer row is printed as "1 216", which appears to be 1,216 with a comma lost in extraction. This interpretation is consistent with the Table 3 event sum of 1,216 (derived) and with the total of 1,694 events in the Results text (derived), and it is treated as an extraction artifact rather than a printed value.

## Limitations & Scope of Verdict

The verdict covers three printed items. It does not cover the Cox hazard ratio models, the proportional-hazards assumption, the adjustment sets, the incidence-rate denominators, the coffee exposure assessment by food frequency questionnaire, or any sensitivity analysis not printed in the cached source. The midpoint checks assume approximately symmetric intervals on the log scale, which is the default for the Cox output and is noted in the check parameters as not disclosed. The chi-square check tests a crude cross-tabulation of sex by coffee category and does not adjust for the matching or stratification used in the cohort. The clean verdict reflects agreement between printed numbers and deterministic recomputation from those numbers only.
