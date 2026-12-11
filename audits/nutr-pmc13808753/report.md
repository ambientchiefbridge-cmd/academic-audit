# Audit Report: Incretins predict response to enteral nutrition strategies in the Early versus Delayed Enteral Nutrition trial: a secondary analysis.

- Work ID: `nutr-pmc13808753`
- Track: `nutrition-epi`
- DOI: `10.1093/ajrccm/aamag366`
- PMCID: `PMC13808753`
- Journal: American journal of respiratory and critical care medicine

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS full-text record for PMC13808753, registered in the source snapshot as `pmc_pmc13808753` (`jats_xml`, SHA-256 `0ca8bb92c95301395c0b9bbd963b9f785125346309d646881184fa64dadf0ea6`). The paper is a secondary analysis of the Early versus Delayed Enteral Nutrition (EDEN) trial. It asks whether pre-intervention circulating glucose-dependent insulinotropic peptide (GIP) and glucagon-like peptide-1 (GLP-1) predict heterogeneity of treatment effect between trophic and full enteral nutrition, with 60-day mortality as the primary outcome. The analysed cohort is 889 participants with pre-intervention plasma: 452 randomised to trophic and 437 to full feeding. The publication dates in the record are received 2025-11-18, accepted 2026-06-11, and published 2026-07-13.

The paper cites a supplement (Tables S2 to S5 and Figures S1 to S4). That supplement is not in the cached source, so no value in this audit comes from it. The two data tables (Table 1 and Table 2) and the odds ratios printed in the Results text are the only numeric sources used. Figure 1 is an image and was not used as a numeric source.

## Audited Claims & Verbatim Quotes

Four groups of printed numbers were audited. Each quote below was extracted with `desk.py quote` and matched in the JATS record.

1. Table 1, 60-day mortality by arm: "60-day mortality 203 (22.8) 104 (23) 99 (22.7) .96".
2. Table 1, gastrointestinal complications by arm: "Gastrointestinal complications 439 (49.4) 196 (43.4) 243 (55.6) <.01".
3. Results text, GLP-1 adjusted odds ratio: "adjusted (OR = 1.34; 95% CI, 1.11-1.62; P < .01)".
4. Results text, GIP odds ratios: "unadjusted: OR = 0.83; 95% CI, 0.70-0.98; P = .03; adjusted: OR = 0.92; 95% CI, 0.76-1.12; P = .42".

The primary claim, that GIP predicts heterogeneity of treatment effect (adjusted interaction P = .01, with lower mortality from trophic feeding in the highest GIP tertile), was not audited as a check. The interaction test needs patient-level data, and the stratified arm-by-tertile results are only printed in Figure 1 and in the text summary.

## Deterministic Forensic Verification

Five checks were run and each reproduced its printed value within rounding.

- chk-1 (`contingency`, Table 1 mortality): the counts 104 of 452 and 99 of 437 give a Yates-corrected chi-square P of 0.963, which rounds to the printed 0.96. The printed percentages 23.0 and 22.7 are also reproduced.
- chk-2 (`contingency`, Table 1 gastrointestinal row): 196 of 452 and 243 of 437 give P values of 0.00026 (uncorrected), 0.00034 (Yates) and 0.00029 (Fisher). All are below the printed threshold of 0.01. The percentages 43.4 and 55.6 are reproduced.
- chk-3 (`table_ratio_and_subgroup`, GLP-1 adjusted OR 1.34): the geometric midpoint of the printed interval is 1.341. The Wald P implied by the interval is 0.0024, and 0.0017 to 0.0033 across rounding. The printed P below 0.01 holds.
- chk-4 (`table_ratio_and_subgroup`, GIP unadjusted OR 0.83): the geometric midpoint is 0.828. The implied Wald P is 0.030, with a range of 0.020 to 0.043 across rounding. The printed 0.03 lies inside that range.
- chk-5 (`table_ratio_and_subgroup`, GIP adjusted OR 0.92): the geometric midpoint is 0.923. The implied Wald P is 0.40, with a range of 0.355 to 0.444. The printed 0.42 lies inside that range.

Values are labelled as follows. Printed values are the counts, percentages, odds ratios, intervals and P values read directly from the JATS record. Derived values are the alive counts (452 minus deaths, and 437 minus deaths), the chi-square and Fisher P values, the Wald P values from the intervals, and the tertile denominators. The tertile denominators were derived from the Table 2 percentages and equal 296 in each tertile, which sums to 888 rather than 889.

Discrepancies seen but not counted as findings:

- D1: The Table 2 printed P of 0.03 for 60-day mortality across tertiles does not reproduce. Counts of 87, 55 and 61 deaths out of 296 each give a chi-square P of 0.0039 (df 2), a G-test P of 0.0044, and a Cochran-Armitage trend P of 0.011. The footnote names only "nonparametric trend test or chi-squared analysis as appropriate", and no test is named for this row. Both significance decisions are unchanged, so the discrepancy is recorded as unresolved rather than as a defect.
- D2: The Table 2 column headers print tertile sizes of 889, 547 and 342. The percentages in the same table imply 296 per tertile. The header values are inconsistent with the percentages.
- D3: The Results text gives mortality of "23% in full enteral nutrition arm versus 22.7% in trophic". Table 1 counts give 104 of 452 (23.0%) for trophic feeding and 99 of 437 (22.7%) for full feeding, so the two arm labels appear transposed in the text.
- D4: Table 1 labels the 439 events as "Gastrointestinal complications", while the Results text and Table 2 call the same count "enteral feeding intolerance".
- D5: The Caucasian race and tobacco use percentages do not equal the printed counts over the printed sizes. For example, 174 of 889 is 19.6%, not the printed 20.5%, and 494 of 889 is 55.6%, not 59.4%. The implied denominators are 847 to 850 for race and 831 to 832 for tobacco. These match a missing-data exclusion, but no footnote states it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the tertile-by-arm mortality percentages printed in the Results text. These are the values the paper uses to describe the mechanism: lower mortality with trophic feeding only in the highest GIP tertile (14% versus 27%). The diagram reproduces the printed values and adds no new estimate.

Sensitivity analysis on the mortality P value in Table 1 shows that the choice of test matters at the second decimal. Yates-corrected chi-square gives 0.963, Fisher exact gives 0.936, and uncorrected chi-square gives 0.900. Only the Yates value rounds to the printed 0.96 at the stated precision, which suggests the table used continuity correction. The paper does not name the test.

For the highest GIP tertile, the printed percentages of 14.1% and 27.2% combined with 61 deaths in that tertile and 296 participants have one integer solution under the derived denominator: 21 deaths among 149 trophic participants (14.09%) and 40 deaths among 147 full-feeding participants (27.21%). A joint search across all three tertiles, constrained to the printed arm totals (452 and 437) and printed death totals (104 and 99), returns 14 integer solutions. All of them place 149 trophic participants in tertile 3. The printed arm-by-tertile percentages are therefore jointly consistent with the printed totals. This is a feasibility result, not a test of the interaction P value.

Changing the mortality test from the printed choice to an uncorrected or trend-based test does not alter the qualitative conclusions for Table 1, because all of those tests are non-significant. For Table 2 mortality, every variant tested is significant at 0.05 (P between 0.004 and 0.011), so the question of whether the tertile association is significant does not depend on the choice of test. The magnitude of the printed P value is the open question, as recorded in D1.

## Falsification Checks & Alternative Explanations

The falsification fields for each REPRODUCED_CLEAN check were quoted from the paper. Alternative explanations for the discrepancies were considered as follows.

For D1, the printed P of 0.03 could arise from a trend test with a different score set, an adjusted model, or a different denominator. The paper names none of these for the row, so no benign explanation can be confirmed or excluded from the printed material. It is not counted as a defect.

For D3, the swapped arm labels are most consistent with a transcription error in the text, since the Table 1 counts are unambiguous. It does not change the conclusion that mortality did not differ between arms.

For D4, the label mismatch is consistent with the same count of 439 representing one outcome that the text and Table 2 describe with a different name. The count is the same in every place it appears.

For D5, the implied denominators are consistent with missing-data exclusion, which is a standard explanation. The footnote does not state it, so the reader cannot verify it from the paper.

No check in this audit relies on an alternative test for a printed P value that changes its significance decision.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, scoped to the printed counts in Table 1 and Table 2 and the printed odds ratios in the Results text. Two substantive contingency checks and three odds-ratio checks were verified. The verdict does not extend to the primary heterogeneity-of-treatment claim, which rests on an adjusted interaction P value of 0.01 and on the arm-by-tertile results in Figure 1. Neither can be recomputed from printed data, and the supplement that holds Tables S3 and S4 was not in the cached source.

The Table 2 mortality P value (D1) is not reproduced by the three tests applied, and it is recorded as unresolved. It was not counted as a finding. Several presentation discrepancies (D2 to D5) were also not counted. None of them changes a significance decision among the checked values.

Derived values in this report include the tertile denominators, alive counts, chi-square and Fisher P values, Wald P values implied by the intervals, and the integer feasibility solution for tertile 3. All of them were computed from printed numbers in this audit.

The report describes numbers and deterministic outputs only. It makes no statement about the intent of the authors or the authors' conduct.
