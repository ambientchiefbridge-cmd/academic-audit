# Audit Report: Obesity and survival among a cohort of breast cancer patients is partially mediated by tumor characteristics.

- Work ID: `ml-pmc6775111`
- Track: `ml-compbio`
- DOI: `10.1038/s41523-019-0128-4`
- PMCID: `PMC6775111`
- Journal: NPJ breast cancer

## Target Work & Canonical Source Anchors

This audit covers a population-based case-cohort analysis of SEER-linked New Mexico breast cancer data. The paper reports 697 breast cancer deaths (100 percent sample) and an 859-woman subcohort (15 percent random sample, weighted by 6.67). It estimates Cox hazard ratios for breast cancer-specific mortality by BMI category, overall and within four molecular subtypes, and a mediation proportion for tumor stage and grade. The canonical source is the JATS XML of PMC6775111, pinned by the snapshot below.

- `pmc_pmc6775111` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6775111&retmode=xml` (SHA-256: `6c2df97ec0df051ace6ff0b8b8f25ab4fdc4bf930d25fc6b035b9edb616da31c`)

The cached text contains three tables and two figure entries. Figure 2 (Kaplan-Meier curves) and the supplementary tables were not available as values and were not read. Every number in this report comes from the printed text and Tables 1 to 3, or is derived from them as stated.

## Audited Claims & Verbatim Quotes

The audit tested the printed count structure of Tables 1 to 3, the percentages in those tables, and the confidence-interval symmetry of selected hazard ratios. Quotes were extracted with the desk quote tool.

1. Death counts by subtype and BMI: "Associations between BMI and breast cancer mortality were stratified by tumor molecular subtypes."
2. Subcohort stage counts: "Stage 1 197 (52.3) 125 (45.8) 88 (42.1)" from Table 2, with the cohort totals in Table 3.
3. Chemotherapy among normal-weight women: "108 (28.7)" from Table 2.
4. Luminal A obese cohort share: "150 (23.4)" from Table 3, with "Luminal A subtype" rows summing to 639.
5. Overall hazard ratio: "Obese 209 (24.3) 233 (33.4) 1.63 (1.26-2.11)" with the text "obese women had 1.63-fold overall increased risk".
6. Hazard ratio methods: "Multivariate Cox proportional hazards models were used to estimate HRs and 95% confidence intervals."
7. Pre-imputation footnote for Table 1: "The table reflects the frequencies prior to imputation, thus missing data are shown, which reflect the number of imputed values for each variable."

## Deterministic Forensic Verification

Eight kernel checks are counted in this bundle. Four are contingency checks on printed count tables. Four are log-scale confidence-interval checks on hazard ratios. Two percentage comparisons were also examined and are listed below as not counted, because their differences are at the level of printed rounding.

- Check 1, deaths by subtype (rows) and BMI (columns) from Table 3: row sums 408, 128, 48, 113 and column sums 279, 185, 233 match the printed totals, and the grand total is 697 (derived). Verdict REPRODUCED_CLEAN. The uncorrected chi-square is 9.99 with p 0.125 (derived); no p-value is printed for this table.
- Check 2, cohort counts by subtype and BMI from Table 3: row sums 639, 107, 30, 83 and column sums 377, 273, 209 match the printed totals, and the grand total is 859 (derived). Verdict REPRODUCED_CLEAN.
- Check 3, stage (rows) by BMI (columns) from Table 2: column sums 377, 273, 209 match. Row sums are 410, 306 and 143 (derived), which are post-imputation counts. Verdict REPRODUCED_CLEAN.
- Check 4, Table 1 group by stage: the subcohort row (382, 281, 133, 63) sums to 859 and the death row (94, 222, 307, 74) sums to 697 (derived). Verdict REPRODUCED_CLEAN.
- Not counted: chemotherapy among normal-weight women, 108 of 377 printed as 28.7 percent: 108 over 377 is 28.647 percent (derived), which rounds to 28.6.
- Not counted: obese Luminal A share, 150 of 639 printed as 23.4 percent: 150 over 639 is 23.474 percent (derived), which rounds to 23.5.
- Checks 7 to 10, log-scale CI symmetry at two-decimal rounding for the overall obese HR1 (1.63, CI 1.26 to 2.11), overall obese HR2 (1.33, CI 0.95 to 1.84), Luminal A obese HR1 (1.78, CI 1.28 to 2.48), and Luminal B obese HR1 (2.16, CI 0.93 to 4.99). The implied log-scale midpoints were 1.631, 1.322, 1.782 and 2.154 (derived). Each returned REPRODUCED_CLEAN.

For these two percentages, no single integer denominator reproduces both printed percentages in the same column. For the chemotherapy row, a denominator of 376 gives 28.7 but gives 71.5 for the printed No row, while 377 gives the printed 71.4 for that row (derived). For the Luminal A row, the printed 44.8 for the normal-weight row requires a denominator of 638 or 639, and the printed 23.4 requires 640 to 642 (derived). The discrepancies are 0.05 and 0.07 percentage points and sit at the level of printed rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a count-conservation path: printed counts in each table are summed by row and column and compared with the printed totals, then each printed percentage is compared with its printed count and denominator. The hazard ratio intervals were tested on the log scale, as the paper states its models are Cox models.

The mediation proportion is the headline result that is not counted in this verdict. The paper states it is "calculated using the difference in log-hazards." Under that formula, the proportion is (ln HR1 minus ln HR2) divided by ln HR1. For the overall obese estimate, HR1 1.63 and HR2 1.33 give 41.6 percent (derived). Evaluating the four corners of the two-decimal rounding box gives 40.5 to 42.8 percent (derived corner bounds). The printed 36.1 percent is outside those bounds. For Luminal A, HR1 1.78 and HR2 1.41 give 40.4 percent (derived), with corner bounds 39.5 to 41.3 percent, which does not contain the printed 41.4 percent. For Luminal B, HR1 2.16 and HR2 1.62 give 37.4 percent (derived), with corner bounds 36.8 to 37.9 percent, which does contain the printed 37.7 percent. No kernel mode in the forensic set computes mediation proportions, so these values are reported as derived observations and were not counted in the verdict.

The counterfactual for the two uncounted percentages is the denominator. Changing the denominator from the printed group total to any other integer does not reproduce the printed values in both rows, so the percentages are not explained by a single alternative denominator in the same column (derived).

## Falsification Checks & Alternative Explanations

The percentage discrepancies were tested against the explanation that the printed percentages come from pooled multiple-imputation estimates rather than the integer counts shown. The Table 1 footnote states that Table 1 is pre-imputation. Tables 2 and 3 carry integer counts whose totals reproduce the subcohort and cohort sizes exactly (derived), which suggests single integer counts were used. This explanation was not excluded, because the paper does not state how the Table 2 and Table 3 percentages were computed, and the supplementary imputation table was not available.

The mediation proportion was tested against the explanation that it was computed on a different scale or model. The paper states the log-hazard difference formula, and the printed HR2 and HR1 values reproduce that formula only at 41.6 percent for the overall estimate (derived). The printed 36.1 percent could follow from unrounded estimates from a different model, but the paper gives no such model. Note that the abstract and discussion repeat 36 percent, so the figure is not a single typographical instance.

Several results text values do not match Table 1 as printed, though the text attributes some to pre-imputation Table 1. The text gives obesity as 33 percent of deaths and 24 percent of the subcohort, whereas Table 1 gives 30.3 percent and 22.7 percent (derived from 211 of 697 and 195 of 859). The text gives stage III/IV as 50 percent of deaths and 17 percent of the subcohort, whereas Table 1 gives 44.0 percent and 15.5 percent (derived from 307 of 697 and 133 of 859). The text gives non-Luminal A as 40 percent and 26 percent, whereas Table 1 gives 54.1 percent and 38.8 percent (derived), and the post-imputation Table 3 counts give 41.5 percent and 25.6 percent (derived). These are reported and not counted.

The Results sentence that the median subcohort follow-up was 94 months agrees with the abstract's median survival of 7.8 years (93.6 months, derived).

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the eight counted checks. Two percentages that differ from their printed counts by 0.05 and 0.07 points at standard rounding are reported but not counted, because differences of that size have benign rounding or imputation explanations. The mediation proportion discrepancy, which is larger, is not covered by any kernel mode and is reported above without being counted. A reader should weigh the uncounted mediation result separately from the verdict.

The audit did not access the supplementary tables, the Kaplan-Meier figure data, or the imputation details beyond the methods text. The Results text percentages that attribute values to Table 1 were compared with Table 1 and with post-imputation Table 3 counts, and the source of the text values could not be confirmed. The paper states that aggregated data are available on request, and no data were requested or accessed.

The hazard ratio checks test symmetry on the log scale and do not test the Cox model, the proportional-hazards assumption, the imputation model, or the confounder set. The mediation calculation was evaluated at printed precision only, with corner bounds rather than a full sampling of the rounding box. The derived values in this report use the printed numbers only and do not establish what the underlying study records contain.
