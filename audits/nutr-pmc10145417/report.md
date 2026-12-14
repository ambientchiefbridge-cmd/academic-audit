# Audit Report: The Impact of Long-Term Air Pollution Exposure on Type 1 Diabetes Mellitus-Related Mortality among U.S. Medicare Beneficiaries.

- Work ID: `nutr-pmc10145417`
- Track: `nutrition-epi`
- DOI: `10.3390/toxics11040336`
- PMCID: `PMC10145417`
- Journal: Toxics

## Target Work & Canonical Source Anchors

The target is a cohort study of U.S. Medicare beneficiaries (Honda, Kazemiparkouhi and Suh, Toxics, 2023). It estimates hazard ratios for type 1 diabetes mellitus-related mortality per 10 units of 12-month average PM2.5 and NO2 exposure, for 2000 to 2008, using Cox proportional hazards models stratified by age, sex, race, and ZIP code.

The canonical source is the PMC JATS full-text record, anchored in the source snapshot as `pmc_pmc10145417` (`jats_xml`, SHA-256 `b1d12829fc94714c9861c4984ab88ea5d1e506c0081184cad3b6f8b0f1f5724d`). The audit used only that cached full text: Table 1 (baseline and death demographics), Table 2 (hazard ratios by exposure window), and the Methods and Results text. The precheck found no supplement. No figure image was used for any number in this report.

Each value below is labelled as printed (stated in the paper), derived (computed by the audit from printed values), or figure-only (read from a figure image; none were used).

## Audited Claims & Verbatim Quotes

Table 1 prints 52,902,921 beneficiaries and 32,596 type 1 diabetes deaths. Its subgroup rows (age, sex, race, urbanicity, urban income, NO2 data availability, and BRFSS data availability) each carry a count and a one-decimal percentage. The Methods (Section 2.2) describe the enrollment population as 53 million Medicare beneficiaries. Table 2 prints the 60-month PM2.5 hazard ratio as 1.527 with a 95% interval of 1.235 to 1.889.

The audit checked whether the printed subgroup counts sum to their printed totals, whether the printed percentages reproduce from those counts, and whether the printed Table 2 interval is consistent with its printed estimate. Quotes were extracted with the verified `quote` tool and are stored as `source_locator` objects in `proof.json`.

## Deterministic Forensic Verification

Seven `supplement_conservation` checks in `denominator_conservation` mode and one `table_ratio_and_subgroup` check in `log_ratio_ci_midpoint` mode were run.

Count conservation (derived sums, all exact):

- Persons, age: 38,534,953 + 14,367,968 = 52,902,921 (printed total).
- Persons, sex: 29,928,520 + 22,974,401 = 52,902,921.
- Persons, race (five printed categories): 52,902,921.
- Persons, urban income: 7,818,031 + 15,468,091 + 16,369,880 = 39,656,002, equal to the printed urban total.
- Deaths, age: 12,247 + 20,349 = 32,596.
- Deaths, sex: 18,982 + 13,614 = 32,596.
- Deaths, race: 262 + 4,520 + 828 + 26,512 + 474 = 32,596.

Percentage reproduction: the 32 printed percentage cells in the subgroup rows were recomputed from printed counts over 52,902,921 (persons) or 32,596 (deaths). All 32 reproduce at one-decimal rounding. The largest deviation is Black persons, derived 8.5502 against printed 8.6 (deviation 0.0498 points, inside the 0.05-point half-unit). Urban and nonurban percentages use the full population as denominator, not the sum of the two rows.

Interval consistency (derived): the geometric mean of the printed 60-month bounds is the square root of (1.235 x 1.889), or 1.5274. The printed estimate is 1.527, a difference of 0.0004, inside the 0.001 tolerance for a three-decimal value.

Derived sensitivity: at one-decimal precision the kernel tolerance is 0.10 points. No percentage cell exceeds that tolerance, so none would flag.

Figure-only values: none used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation logic. Each printed subgroup set was tested against its printed total, and each printed percentage was tested against its own count and the printed total. Because all seven count sets reconcile exactly, there is no arithmetic counterfactual to report for this verdict. A counterfactual would require a different printed count or percentage, and none of the checked cells requires one.

The 60-month Table 2 check was tested the same way. The derived midpoint is 1.5274 against the printed 1.527. A printed midpoint would have to differ from 1.5274 by more than 0.001, that is, fall below 1.5264 or above 1.5284, to flag. The printed 1.527 differs by 0.0004 and does not flag.

The text states that the Black PM2.5 and NO2 hazard ratios are 70.8 percent and 32.9 percent higher than the White ratios. Using the printed NO2 values (Black 1.586, White 1.193), the derived difference is 32.94 percent, which reproduces the printed 32.9. The PM2.5 figure of 70.8 percent depends on a White PM2.5 hazard ratio that is not printed in the text. It would have to be read from Figure 1, which was not read, so that figure is not verified.

## Falsification Checks & Alternative Explanations

Alternative explanation for the count sums: a subgroup could be derived as the remainder of its total, which would make it reconcile by construction. The paper does not say how each category was computed, so the sums show internal consistency only. They do not show the underlying records were counted correctly.

Alternative explanation for the Table 2 12-month row: the printed 12-month PM2.5 row (1.136, 0.993 to 1.301) differs from the 12-month single-pollutant estimate in the abstract and Results (1.183, 1.037 to 1.349). Footnote c states that Table 2 uses the subset of ZIP codes with complete 12- to 60-month data. That disclosure accounts for the gap, so it is not counted as a finding.

Duplicated rows: no whole row in Table 1 or Table 2 is duplicated. Each row differs in its counts or estimates, so no cloned-tuple concern arises.

Discrepancies seen but not counted:

1. Table 1, ZIP-code row: the deaths cell 24,934 printed as 62.6 percent. Against the 38,715 printed in the same row, the derived value is 64.4 percent. Against 39,804 ZIP codes, the number in Table 2 footnote b, the derived value is 62.64 percent, which reproduces. The row mixes ZIP-code counts with person and death counts, so the intended denominator cannot be fixed from the paper.
2. ZIP-code totals differ: 38,715 in Table 1 and Section 2.4, and 39,804 in Table 2 footnote b.
3. Race categories: the Methods list Asian, Black, Hispanic, and White. Table 1 also prints an "Other" row (2.0 percent of persons, 1.5 percent of deaths). The five-category sums reconcile exactly, so the omission is in the Methods wording only.
4. Abstract and Results differ at the third decimal: Black PM2.5 upper bound 2.542 against 2.543, and women PM2.5 1.297 (1.101 to 1.529) against 1.298 (1.102 to 1.529).
5. Urbanicity footnote a states 97.5 percent coverage. Derived beneficiary coverage is 51,553,210 / 52,902,921 = 97.45 percent, which rounds to 97.4. The footnote may use a population or ZIP base, so this is not counted.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of Table 1 subgroup sums, the Table 1 percentages, and one Table 2 interval midpoint. It does not verify the Cox model estimates, the exposure models, the covariate construction, or any figure value. The data-availability statement says the Medicare data are not public, so no model can be re-run from source. The precheck found no supplement, so no supplementary tables were examined.

Eight checks were recorded: seven count-conservation checks and one interval midpoint check. The seven count-conservation checks are the substantive set for the clean verdict, and this meets the two-check minimum. Discrepancies listed above were not counted and are not findings.
