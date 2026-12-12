# Audit Report: Staging classification of aortic stenosis based on the extent of cardiac damage.

- Work ID: `psyc-pmc5837727`
- Track: `psych-behavior`
- DOI: `10.1093/eurheartj/ehx381`
- PMCID: `PMC5837727`
- Journal: European heart journal

## Target Work & Canonical Source Anchors

The audited article reports a five-stage classification of extravalvular cardiac damage in 1661 patients with severe aortic stenosis pooled from the PARTNER 2A and PARTNER 2B trials. The canonical source is the PMC JATS XML record (`pmc_pmc5837727`, `jats_xml`), retrieved at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5837727&retmode=xml` with SHA-256 `e6f8dc666d81db14de409113085a6c43c88c92fb279e2da070243cae992384a7`. The audit uses only the printed text and tables of that XML. The two tables examined are Table 1 (`ehx381-T1`, stage and component counts) and Table 3 (`ehx381-T3`, one-year predictors of mortality).

Printed values used in this audit are the stage counts 47, 212, 844, 413 and 145, which sum to 1661 (computed). The component block of Table 1 prints a count, a denominator and a percentage for each component. Those denominators range from 1375 to 1661. The article states that echocardiographic data were missing for a substantial share of patients, and it reports 1661 patients as the analytic set.

## Audited Claims & Verbatim Quotes

The Table 1 component cells audited here are quoted verbatim from the XML source (flattened by the extraction tool, so inline spacing is normalized):

- "425/1638 (20.7%)" for moderate-severe mitral regurgitation, quoted from `ehx381-T1`.
- "1095/1586 (66.6%)" for increased left ventricular mass index, quoted from `ehx381-T1`.
- "948/1375 (67.3%)" for E/e' greater than 14, quoted from `ehx381-T1`.
- "479/1436 (32.1%)" for ejection fraction below 50 percent, quoted from `ehx381-T1`.
- "47/1661 (2.8%)" for Stage 0, quoted from `ehx381-T1`.

The Table 3 hazard ratio used as a clean control is quoted from `ehx381-T3`: "1.46 (1.27-1.67)" with p below 0.0001 for stage of cardiac damage in the unadjusted model.

The methods sentence used as the methods quote for the clean checks is: "Models were stratified by study (PARTNER 2A vs. PARTNER 2B) and treatment assignment (transcatheter vs. surgical)." The missing-data sentence used in the falsification fields is: "a substantial amount of echocardiographic data were missing."

## Deterministic Forensic Verification

Six checks were run with the kernel's `contingency` and `table_ratio_and_subgroup` verifiers.

1. chk-1 (contingency, Table 1 mitral regurgitation row): counts 425 of 1638, printed 20.7 percent. The exact value is 25.946 percent (computed). Printed rounding to one decimal allows a range of 20.65 to 20.75 percent, so the printed value differs from the exact value by at least 5.19 percentage points. Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. chk-2 (contingency, Table 1 LV mass index row): counts 1095 of 1586, printed 66.6 percent. The exact value is 69.042 percent (computed). The minimum gap under rounding is 2.39 percentage points. Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. chk-3 (contingency, Table 1 E/e' row): counts 948 of 1375, printed 67.3 percent. The exact value is 68.945 percent (computed). The minimum gap under rounding is 1.59 percentage points. Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. chk-4 (contingency, Table 1 ejection fraction row): counts 479 of 1436, printed 32.1 percent. The exact value is 33.357 percent (computed). The minimum gap under rounding is 1.20 percentage points. Verdict CONTINGENCY_MARGIN_IMPOSSIBILITY.
5. chk-5 (contingency, Table 1 stage distribution): counts 47, 212, 844, 413 and 145 against denominator 1661, with printed percentages 2.8, 12.8, 50.8, 24.9 and 8.7. All five reproduce under one-decimal rounding. Verdict REPRODUCED_CLEAN.
6. chk-6 (table_ratio_and_subgroup, log-ratio CI midpoint, Table 3 stage row): hazard ratio 1.46 with interval 1.27 to 1.67. The implied log-scale midpoint is 1.456 (tool output) and the asymmetry statistic is 0.036. Verdict REPRODUCED_CLEAN.

Of the eleven component rows, seven reproduce under one-decimal rounding (computed): the left atrial volume row (1104/1590, 69.43 percent, printed 69.4), the atrial fibrillation row (683/1661, 41.12 percent, printed 41.1), the pulmonary hypertension row (140/1613, 8.68 percent, printed 8.7), the tricuspid regurgitation row (423/1648, 25.67 percent, printed 25.7), and the three stage-level rows. The four rows above do not reproduce.

Two further derived observations were computed but are not counted as checks. First, Table 2 reports Kaplan-Meier percentages. Each printed one-year all-cause mortality value is above the crude events-over-N value, as expected when censoring removes patients from the denominator: 4.4 against 4.26 (2/47), 9.2 against 8.96 (19/212), 14.4 against 13.74 (116/844), 21.3 against 20.58 (85/413) and 24.5 against 22.76 (33/145). These values are consistent with the Kaplan-Meier method and were not treated as defects.

Second, the unadjusted hazard ratio for chronic obstructive pulmonary disease is printed as 1.90 (1.31-2.76) in all three models of Table 3. Model 1 prints p below 0.0001, while Models 2 and 3 print 0.0008. Under the same rounding bounds, the Wald p value implied by the printed interval is 0.000735 for the point values, with a range of 0.000636 to 0.000846 across the rounding cube (computed). A p value below 0.0001 would require an absolute Wald z statistic of at least 3.891, and the largest z statistic attainable under the rounding bounds is about 3.41 (computed). The printed p values may come from a test other than the Wald test, so this is reported as a discrepancy in printed values and was not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts and denominators to recomputed percentages and the comparison against printed values, with the rounding half-width of 0.05 percentage points.

For each mismatched row, the count that would reproduce the printed percentage over the printed denominator was computed. For mitral regurgitation, a count of 339 gives 20.696 percent, which prints as 20.7 (computed), against the printed 425. For LV mass index, counts of 1056 or 1057 reproduce 66.6 percent over 1586 (computed). For E/e' greater than 14, counts of 925 or 926 reproduce 67.3 percent over 1375 (computed). For ejection fraction below 50 percent, a count of 461 reproduces 32.1 percent over 1436 (computed). Holding the printed count of 425 fixed, the printed 20.7 percent is reproduced only by a denominator between 2049 and 2058 (computed), which exceeds the 1661 patients the article reports as the analytic set.

Sensitivity to rounding is small relative to the observed gaps. The smallest gap among the four rows is 1.20 percentage points (ejection fraction), which is far larger than the 0.05 percentage point rounding half-width. No printed value in the four rows is near a rounding boundary.

## Falsification Checks & Alternative Explanations

Each mismatched check records two falsification fields. The first is `table_footnotes_checked`. Neither `ehx381-T1` nor `ehx381-T3` in the cached XML contains a table-wrap-foot or fn element, so no footnote explains the denominators or the percentages. The second is `missing_data_footnote_quote`, which records the article sentence that missing echocardiographic data were present: "a substantial amount of echocardiographic data were missing."

Alternative explanations considered: (a) a transcription error during typesetting, which would affect the printed numbers and not the counts; (b) a percentage computed over a different analytic subset that is not printed, which would show a different denominator than the one printed; (c) a percentage computed over a different variable definition. The first explanation cannot be tested from the article text. The second and third would both require a denominator or definition that the article does not print, so the printed pairs do not show which of these applied. The verdict is limited to the printed pairs.

The clean checks use the methods sentence about stratified Cox models as the methods quote. That sentence supports the model structure for the hazard ratio check but does not establish any percentage.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. It concerns four printed count-and-percentage pairs in the Table 1 component block. It does not state the cause of those cells or the correct values for them. The audit used only the article XML, which contains the printed tables. The supplementary material is listed in the source manifest (one supplement file) but was not downloaded or examined. Figure images were not used for any value. The Kaplan-Meier percentages in Table 2 were checked only for consistency bounds and were not recomputed, since patient-level data are not available. The Wald p value reconstruction for the chronic obstructive pulmonary disease row is an approximation from printed interval values and is reported as a discrepancy, not as a verdict.

Required falsification fields for the confirmed verdict were run for each confirmed check, and the outputs are recorded in the proof file. The clean checks cover the stage distribution and the stage hazard ratio only. No check covers the adjusted models in Table 3 in full.
