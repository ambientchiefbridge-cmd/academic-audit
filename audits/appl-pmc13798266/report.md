# Audit Report: Comparative cost analysis of Eluvia versus Zilver PTX in treating femoropopliteal peripheral artery disease utilizing real-world data

- Work ID: `appl-pmc13798266`
- Track: `applied-econ`
- DOI: `10.57264/cer-2026-0126`
- PMCID: `PMC13798266`
- Journal: Journal of Comparative Effectiveness Research (2026)

## Target Work & Canonical Source Anchors

- `pmc_pmc13798266` (`jats_xml`): the cached full text of the article, with Table 1 (baseline characteristics), Table 2 (unadjusted hospital costs), Table 3 (adjusted estimated costs) and the Methods. Figure 1 is an image and was not retrieved; its legend was read.
- The study is a retrospective cohort of 7,208 adults treated for femoropopliteal artery disease with Eluvia (n = 4,218) or Zilver PTX (n = 2,990) in the Premier Healthcare Database between April 2019 and March 2022. Costs are hospital-based only, excluding medications, and are reported for the index procedure and for 1- and 2-year post-discharge periods.
- Supplementary Table 1 (ICD-10 codes) is cited but is not in the cached text.

## Audited Claims & Verbatim Quotes

- Results: "Unadjusted mean hospital-based index procedure costs were similar between groups (Eluvia, $28,631 vs Zilver PTX, $28,359; difference, -$272; p = 0.7233)."
- Results: "After adjustment, mean index procedure hospital-based costs did not differ significantly between treatment groups ($30,031, p = 0.8491)."
- Results: "Eluvia was associated with lower adjusted cumulative hospital-based costs at the 1-year (difference, $4,017; p = 0.0066) and 2-year (difference, $6250; p = 0.0021) follow-up."
- Results: "The Eluvia cohort included fewer patients with a score of 0 (73.5% vs 75.9%) and more patients with a CCI score of 3 or higher (11.0% vs 8.9%, p = 0.0194)."
- Methods: "Chi-squared tests were used to compare demographic and clinical characteristics between the Eluvia and Zilver PTX cohorts."
- Methods: "Missing or unknown values for categorical variables were retained as separate categories when available and are reported descriptively in Table 1."

## Deterministic Forensic Verification

Eight checks were sealed, all of them contingency checks on Table 1 counts. Six are discrepancies: the dyslipidemia p-value, the sex p-value and four percentages. Two reproduce. The verdict is FINDING_CONFIRMED.

The largest discrepancy is the dyslipidemia row. The printed counts are 942 of 4,218 (Eluvia) and 657 of 2,990 (Zilver PTX), with p = 0.5523. The Methods name chi-squared tests. Computed on the printed counts, the Yates-corrected chi-squared p is 0.7389, the uncorrected chi-squared p is 0.7173, and the Fisher exact p is 0.7300. None rounds to 0.5523. The printed value is the same as the hyperlipidemia row's p, whose counts (953 and 657) are different, which suggests the p was copied. The decision at alpha 0.05 is unchanged, because both values are non-significant.

The two reproduced checks cover the chronic kidney disease row (Yates-corrected p = 0.0063, matching the printed value to four decimals) and the four-category comorbidity index comparison (uncorrected chi-squared p = 0.019428, printed 0.0194). These are counted as clean.

The sex row prints p = 0.9999. On the printed counts (1,690 of 4,218 and 1,198 of 2,990 women) the uncorrected chi-squared p is 0.9997, and the Yates and Fisher values are 1.0000. None prints as 0.9999, so the row is sealed at the lowest tier. A display limit just below 1 would explain it.

The remaining comorbidity rows all reproduce under the Yates-corrected test. They are not sealed as clean checks; CKD stands for them. Multi-category p-values for race, ethnicity, region and encounter location are all below 0.0001 on the printed counts. Age group and facility type reproduce at 0.1167 and 0.1348.

Table 2 and Table 3 subtraction is consistent. Every unadjusted difference in Table 2 equals the Zilver PTX mean minus the Eluvia mean to the dollar, across 15 rows. Adjusted differences in Table 3 recompute from the printed means. Four of them are off by one dollar (outpatient index, CKD index, CLTI 1-year and CLTI 2-year), which is inside the rounding of two separately rounded means, and they are not sealed.

Percentages in Table 1 were recomputed for 76 printed values. Seventy-two reproduce to one decimal. Four miss by just over half a unit and are sealed at the lowest tier:

- Eluvia myocardial infarction, 293 of 4,218: 6.946%, printed 7.0%.
- Eluvia comorbidity index score 2, 272 of 4,218: 6.449%, printed 6.5%.
- Eluvia South region, 2,402 of 4,218: 56.946%, printed 57.0%.
- Zilver PTX age 65 and over, 1,927 of 2,990: 64.448%, printed 64.5%.

All four give the printed value if the percentage is rounded first to two decimals and then to one (6.946 to 6.95 to 7.0), so double rounding is the likely cause.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed dyslipidemia discrepancy, replacing the printed p of 0.5523 with the Yates-corrected value of 0.7389 leaves the decision unchanged at alpha 0.05. The uncorrected and Fisher forms also give non-significant results. The discrepancy therefore changes no conclusion about dyslipidemia, and dyslipidemia is not part of the headline cost finding.

For the headline finding, the adjusted post-discharge differences of $4,017 at one year and $6,250 at two years are the quantities the abstract relies on. Each recomputes exactly from the printed adjusted means (38,561 minus 34,544, and 55,271 minus 49,021). Their p-values come from bootstrap-based GLM inference and cannot be checked from the printed tables. The headline rests on the printed point estimates and on the bootstrap p-values that were not recomputed.

The adjusted dollar values are coarser than they look. Every adjusted mean in Table 3 equals exp(k/100) for a whole number k: 34,544 is exp(10.45), 38,561 is exp(10.56), 49,021 is exp(10.80) and 55,271 is exp(10.92). The same amounts recur in unrelated rows; $49,021 appears three times. The dollar values were therefore converted from log-scale estimates rounded to two decimals, and each carries about 0.5% rounding error. That puts the one-year difference between about $3,650 and $4,380 and the two-year difference between about $5,730 and $6,770. It also explains why both stents show exactly $30,031 and a $0 index difference with p = 0.8491. The direction of the headline does not change. No kernel tests this pattern, so it is not sealed.

A sensitivity check on the unadjusted index comparison shows a small gap. Welch's t from the printed summaries gives p = 0.7227, against the printed 0.7233. The inpatient index comparison shows a larger gap: Welch's t gives p = 0.4425, against the printed 0.1355. Both differences leave the non-significant decision unchanged, but the inpatient value is not reproduced and is reported as an unsealed discrepancy. No kernel takes two-sample summary statistics, so neither is sealed.

## Falsification Checks & Alternative Explanations

Alternative 1: the dyslipidemia p was computed on a different population. The printed N values (4,218 and 2,990) match Table 1 and the Results text, so the denominators are as printed. The copied-looking p (identical to the hyperlipidemia row) points to a transcription error rather than a different population.

Alternative 2: the CKD and comorbidity index p-values were computed with a different test. Both reproduce under a named form (Yates for the binary CKD row, uncorrected chi-squared for the four-category index), so they are not evidence of the discrepancy pattern.

Alternative 3: the inpatient index p-value reflects a model rather than a two-sample test. The Methods say unadjusted costs use two-sample t-tests, so Welch's form is the closest named test. Under it the p is about 0.44, not 0.1355. The discrepancy is noted, not sealed.

Alternative 4: rounding explains the percentage and dollar differences. The one-dollar differences are inside the combined rounding of two printed means. The four percentages are outside half a unit under ordinary rounding and fit only if rounded twice, so they stay sealed.

Alternative 5: the post-discharge denominators were restricted to patients with positive costs, as the Methods state. The restricted counts are not printed, so the post-discharge means cannot be checked against a denominator. This limits verification of the follow-up comparisons but does not create a discrepancy in the printed values.

Wording conflict, not sealed. The shareable abstract says Eluvia was associated with "similar adjusted hospital-based index procedure costs and follow-up costs at 1 and 2 years". The main abstract reports significantly lower follow-up costs for Eluvia at both times. The two statements do not agree as worded. No kernel compares wording.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of the printed tables and the sealed contingency tests in this cached full text. Figure 1 and the supplementary ICD-10 table were not retrieved. Bootstrap-based p-values, GLM confidence intervals and two-sample t-test p-values that need summary statistics were not sealed, because no kernel checks them in this bundle. The Yates correction is not named in the Methods, so its use is inferred from the reproduction of the printed values.

The sealed discrepancies are two p-values and four percentages in Table 1. Their headline impact is recorded as does_not_affect_headline, because none is part of the cost conclusions and no decision changes. The unsealed inpatient index discrepancy is also outside the headline. The adjusted post-discharge differences that carry the headline were recomputed from the printed means and are arithmetically consistent, but their significance levels could not be checked. The findings describe the article's tables and do not assess the study design, the causal interpretation, or whether the cost estimates are correct.
