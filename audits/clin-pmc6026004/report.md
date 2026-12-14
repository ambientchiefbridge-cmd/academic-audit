# Audit Report: JAK1/2 inhibition with baricitinib in the treatment of autoinflammatory interferonopathies.

- Work ID: `clin-pmc6026004`
- Track: `clinical-trials`
- DOI: `10.1172/jci98814`
- PMCID: `PMC6026004`
- Journal: The Journal of clinical investigation

## Target Work & Canonical Source Anchors

The audited work is a 2018 report of an open-label expanded access program of baricitinib in 18 patients: 10 with CANDLE, 4 with SAVI, and 4 with other interferonopathies. The canonical sources are the JATS XML for PMC6026004 (`pmc_pmc6026004`, SHA-256 `e70a2baef7361de5e63c17c46458a3eeb906bd07e103ddec6ce129dac9b5a076`) and the two ClinicalTrials.gov records linked in the paper, NCT01724580 and NCT02974595, whose anchors are listed in `source_snapshot.json`. The paper prints four tables (Tables 1 to 4). In the cached JATS XML each table is an embedded image with only a caption, so no table cell is available as text. The supplementary PDF listed in the media manifest was not reviewed. Every number used below is either printed in the body text or derived from a printed number by arithmetic, and no value was read off a figure image.

## Audited Claims & Verbatim Quotes

Four count-and-percentage statements in the Results text were selected because each pairs a printed count or subgroup size with a printed percentage. The statements concern (1) the diary-score improvement criteria at the last NIH visit, by disease group; (2) the corticosteroid improvement criteria among the 14 patients on steroids at baseline; (3) the number of patients with at least one serious adverse event; and (4) the number of patients with treatment-emergent infections. Each statement was anchored with `desk.py quote`, and the verbatim locator for each one is stored in the corresponding check in `proof.json`.

## Deterministic Forensic Verification

Four `contingency` checks were run. Each uses printed denominators and printed percentages. Where a cell count is not printed, it is derived from the printed percentage and the printed group size. For each percentage, the derived count is the only integer that reproduces the printed value at the printed rounding.

Check chk-1 (diary criteria by disease group). Printed: CANDLE n = 10, SAVI n = 4, other n = 4, total n = 18, and 12 of 18 (67%) meeting the criteria. Printed percentages: 80% of CANDLE, 75% of SAVI, and 1 of 4 (25%) of other. Derived counts: 8 of 10 (80.00%), 3 of 4 (75.00%), 1 of 4 (25.00%). The derived subgroup counts sum to 8 + 3 + 1 = 12, which equals the printed 12. The non-meeting counts sum to 2 + 1 + 3 = 6, which equals 18 - 12. The overall value 12/18 = 66.67% rounds to 67%. The rounding interval for the printed 67% is [66.5%, 67.5%), and 12 is the only count out of 18 whose percentage falls in that interval. The check reproduced with no discrepancy.

Check chk-2 (corticosteroid criteria). Printed: 14 patients on corticosteroids at baseline and 10 of 14 (71%) meeting the criteria. Computed: 10/14 = 71.43%, which rounds to 71%. The rounding interval for 71% is [70.5%, 71.5%), and 10 is the only count out of 14 in that interval. The denominator of 14 matches the printed "Fourteen of eighteen (78%)" on steroids; 14/18 = 77.78%, which rounds to 78%. The four patients not on steroids at baseline equal the printed three SAVI and one CANDLE patients who had stopped steroids before enrollment. The check reproduced.

Check chk-3 (serious adverse events). Printed: 15 patients (83%) with at least one serious adverse event, out of 18. Computed: 15/18 = 83.33%, which rounds to 83%. The rounding interval is [82.5%, 83.5%), and 15 is the only count out of 18 in that interval. The check reproduced.

Check chk-4 (treatment-emergent infections). Printed: 16 patients (89%) out of 18. Computed: 16/18 = 88.89%, which rounds to 89%. The rounding interval is [88.5%, 89.5%), and 16 is the only count out of 18 in that interval. The check reproduced.

Further printed percentages were recomputed but not counted as checks. Two patients (11%) discontinued because of adverse events: 2/18 = 11.11%. Twelve patients (67%) were anemic, seven (39%) had lymphopenia, and four (22%) had thrombocytopenia: 12/18 = 66.67%, 7/18 = 38.89%, and 4/18 = 22.22%. Each reproduces at integer rounding.

Derived consistency values that do not fit the check modes were computed but not counted. The mean exposure of 3.5 years multiplied by 18 patients gives 63.0 patient-years, which matches the printed 63. Because 3.5 is printed to one decimal, its interval is [3.45, 3.55), which gives [62.1, 63.9) patient-years, and the printed 63 lies inside that interval. The median program duration of 1,023 days divided by 365.25 gives 2.80 years, matching the printed 2.8. The printed 98 days for one discontinuation equals 14.0 weeks, matching the printed 14 weeks for the same patient's discontinuation. The text also reports 84.6% of later CRP visits below 5 mg/l. That value equals 11/13 = 84.62%, but the denominator 13 is not printed in the text, so no check was built on it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed subgroup sizes, the derived subgroup counts, and the printed overall percentage connect. The mechanism for the diary-criteria check is additive: if the CANDLE subgroup had 7 or 9 patients meeting the criteria instead of 8, the subgroup sum would be 11 or 13 and would not equal the printed 12. Likewise, a count of 11 or 13 out of 18 would give 61.11% or 72.22%, which does not round to the printed 67%. These alternative counts were computed to show which values would have reproduced the printed figures. No counterfactual summary was asserted beyond these computed values, and no sensitivity threshold was applied to any row.

## Falsification Checks & Alternative Explanations

The main alternative explanation is that a printed percentage was computed on a different denominator, for example a subgroup that excluded patients with missing data. The text does not report any such exclusion for the diary criteria, and each printed percentage reproduced with the printed group size, so no alternative denominator was required. A second alternative is that the subgroup percentages were rounded from a different total. The only integer counts consistent with each printed subgroup percentage are the counts used, so this alternative would require a different set of subgroup sizes than the paper prints.

The methods text states that no formal statistical analyses were planned, that null and alternative hypotheses were not defined prospectively, and that analyses were not adjusted for multiple comparisons. These statements limit how the printed percentages should be interpreted, but they do not change the arithmetic results of the four checks. The checks confirm only that the printed counts and percentages agree with one another.

Two text statements were compared and not counted. The text reports two responders among the four patients with other interferonopathies, while the diary-criteria count for that group is 1 of 4. The criteria and the responder description may be defined differently, and the text does not define the responder category. The text also reports ten BK viremia cases (two with low-titer viremia before treatment and eight developing it during treatment), but does not state whether the patient with high-titer viremia is among the eight.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of four printed count-and-percentage relationships, which were recomputed with the `contingency` kernel. It does not cover the inferential statistics. The paper reports paired t tests, Wilcoxon signed-rank tests, a repeated-measures model, a linear mixed model, Cochran-Mantel-Haenszel tests, and correlation coefficients (for example r = 0.26, 0.37, 0.24, and 0.44). The sample sizes and standard deviations needed to recompute those values are either not printed in the text or appear only in the image tables or supplementary material, so none of them were recomputed.

The four tables are embedded images with captions only, and no values were read from them. The supplementary PDF was not reviewed. The study is an uncontrolled expanded access program with 18 participants, so the printed percentages describe that cohort only. The check results therefore describe internal arithmetic consistency and do not assess the clinical findings.
