# Audit Report: Long-term PM 2.5 exposure in association with chronic respiratory diseases morbidity: A cohort study in Northern China.

- Work ID: `nutr-pmc10380089`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ecoenv.2022.114025`
- PMCID: `PMC10380089`
- Journal: Ecotoxicology and environmental safety

## Target Work & Canonical Source Anchors

The target is a retrospective cohort of urban adults recruited in 2009 from four northern Chinese cities (Rizhao, Shenyang, Taiyuan, and Tianjin). The article reports incident all-cause chronic respiratory disease, chronic bronchitis (CB), asthma, and COPD in relation to satellite-derived annual PM2.5 exposure, with a mean follow-up of 9.8 years. The canonical source is the PMC JATS XML record `pmc_pmc10380089`, retrieved from the NCBI eutils endpoint and recorded with the SHA-256 digest shown in the scaffold anchor list. Figure images (Fig. 1 and Fig. 2) and supplementary Tables S1 to S10 were not used for any value in this audit. All numbers below come from the printed text and from Table 1, Table 2, and Table 3 in the JATS XML.

Values in this section are printed. The all-cause analytic sample of 38,047 appears in Table 1 and in the abstract. The person-years figures in Section 3.1 (372,509 for all-cause) divided by the analysed sample give a derived mean follow-up of 9.79 years, consistent with the printed mean of 9.8 years. This arithmetic was not counted as a check.

## Audited Claims & Verbatim Quotes

The audit tested three groups of printed numbers. The first is the family-history row of Table 1. The printed row reads: "Yes 27 (0.29) 112 (1.17) 3 (0.03) 187 (1.99) 79 (0.21) New cases of all-cause chronic respiratory disease", preceded by the No row "No 9202 (99.19) 9439 (98.92) 9704 (98.81) 9220 (98.01) 37154 (97.65)". The table footnote states: "The values are presented as percentages (%) or means ± standard." The second group is the Model 4 row of Table 2, quoted as "Model 4 1.15 (1.01, 1.31) 1.20 (1.00, 1.42) 0.76 (0.55, 1.04) 0.66 (0.29, 1.47)", which the abstract repeats in the sentence beginning "were 1.15 (1.01, 1.31), 1.20 (1.00, 1.42), 0.76 (0.55, 1.04), and 0.66 (0.29, 1.47)". The third group is the methods sentence describing the model: "we used a Cox proportional hazards model with time-varying PM 2.5 exposure on 1-year scale to assess the relationships between long-term PM 2.5 pollution".

## Deterministic Forensic Verification

Five checks were run. Check chk-1 used the contingency kernel on the family-history table, with two rows (No and Yes) by four city columns, the printed row totals (37,154 and 79), and the printed city totals (9,277; 9,542; 9,821; 9,407). Derived results: the No cells sum to 37,565, which is 411 above the printed No total. The Yes cells sum to 329, which is 250 above the printed Yes total of 79. The Shenyang column cells sum to 9,551, which is 9 above its printed total of 9,542. These are arithmetic impossibilities for non-negative counts, because missing values can only reduce a cell sum below its margin. The verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY. The printed percentages in the same row agree with the printed total of 79 (79/38,047 = 0.208%, rounding interval 0.205% to 0.215%, printed 0.21%), and they agree with each city cell over its city total (for example 27/9,277 = 0.291%, printed 0.29%). The disagreement therefore lies between the city cells and the printed margins.

Checks chk-2 to chk-5 used the log-ratio midpoint mode of the ratio kernel on the four Model 4 hazard ratios. For each, the geometric midpoint of the printed interval was computed as the square root of the product of its bounds, and the rounding bounds were taken from the printed two-decimal values. Derived results: all-cause midpoint 1.1503 (bounds 1.1452 to 1.1553) against printed 1.15; asthma midpoint 0.7563 (bounds 0.7510 to 0.7616) against printed 0.76; chronic bronchitis midpoint 1.1916 (bounds 1.1866 to 1.1967) against printed 1.20; COPD midpoint 0.6529 (bounds 0.6462 to 0.6596) against printed 0.66. Each midpoint overlaps the rounding interval of its printed point estimate. The chronic bronchitis and COPD overlaps are narrow, lying between 1.195 and 1.1967 and between 0.655 and 0.6596 respectively, and are reported as consistent at the edge of rounding.

These four checks are arithmetic consistency checks only. They do not recompute any Cox model, because the individual-level data are not available.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the family-history margin discrepancy and the change in precision between Model 3 and Model 4. The margin discrepancy cannot be resolved from the printed values. If the printed Yes total of 79 were correct, the city cells (27, 112, 3, 187) would have to be reduced by 250 in total, but the printed city-level percentages match those cells, so the most direct reading is that a row total was not updated when the cells were entered. This is a stated possibility, not a finding about any analysis that used the variable.

For the Model 4 hazard ratios, the derived standard errors on the log scale (ln upper minus ln lower, divided by 3.92) are 0.066 for all-cause against 0.036 in Model 3, a ratio of 1.84. The corresponding ratios are 1.92 for chronic bronchitis, 1.93 for asthma, and 1.73 for COPD. The point estimates also move between models: the asthma hazard ratio falls from 1.35 in Model 3 to 0.76 in Model 4, and the authors attribute part of this change to city adjustment. The printed city means for PM2.5 differ widely, from 41.44 micrograms per cubic metre in Rizhao to 96.75 in Tianjin (Section 3.2). Because exposure and city are therefore likely to be closely related, adding city as a covariate could narrow the usable exposure contrast, which is one mechanism consistent with the wider Model 4 intervals. The size of this effect cannot be quantified from the printed aggregates. No counterfactual value was computed for the hazard ratios, because the required individual-level data are not available.

## Falsification Checks & Alternative Explanations

For chk-1, the falsification fields were completed. The table footnote was checked, and the only footnote text in Table 1 is "The values are presented as percentages (%) or means ± standard." That footnote does not mention missing data for the family-history variable. The methods do not state a missing-data rule for this variable either. Missing values were considered as a benign explanation for the shortfalls in the city columns (for example Rizhao 9,229 against 9,277). They do not explain the excesses, which are the No-row cells over the No total, the Yes-row cells over the Yes total, and the Shenyang column. A transcription error in the printed row total is the other benign explanation, and it cannot be distinguished from a column-level error using the printed values alone.

For chk-2 to chk-5, the falsification field is the methods sentence quoted above. The rounding explanation was tested directly by overlapping the rounding intervals, which is why the chronic bronchitis and COPD checks are reported at the edge of rounding.

Other printed patterns were noted and not counted as findings. The Table 3 counts for alcohol intake (310 and 172) are identical to the counts printed for physical activity, although the hazard ratios differ (alcohol No 0.99, physical activity No 1.13). The passive-smoking row for chronic bronchitis (Yes, 127 onsets, 1.02 with 95% CI 1.00 to 1.03) has a log-scale SE of 0.0075, while the Table 3 row for no passive smoking with 147 onsets has a derived SE of 0.122. The Tianjin family-history count of 187 equals the Tianjin new-case count. Several Table 1 rows fall short of their city totals by between 1 and 258 subjects (derived), which is compatible with missing data and was not counted.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. The confirmed defect is limited to the printed margins of one descriptive table, Table 1, family-history row, and to the city cells that do not reconcile with them. It does not establish that the reported hazard ratios are wrong, because the Cox models were not reproduced. The four Table 2 checks establish only arithmetic consistency of printed intervals with printed point estimates.

The audit did not use the supplementary tables (S1 to S10), the figures, or the individual-level data, which are described in the article as confidential. The derived standard errors assume that the printed intervals are symmetric on the log scale, as Wald intervals are. The counterfactual discussion is qualitative for the hazard ratios. No result here should be read as a statement about the investigators' intent or conduct.
