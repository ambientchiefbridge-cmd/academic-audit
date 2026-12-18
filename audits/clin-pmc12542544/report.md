# Audit Report: Effect of vitamin D supplementation during pregnancy and lactation on the development of infants born to Tanzanian women living with HIV: a secondary analysis of a randomised controlled trial.

- Work ID: `clin-pmc12542544`
- Track: `clinical-trials`
- DOI: `10.1136/bmjopen-2024-098723`
- PMCID: `PMC12542544`
- Journal: BMJ open

## Target Work & Canonical Source Anchors

- `pmc_pmc12542544` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12542544&retmode=xml` (SHA-256: `a2dff537b639f0403d7119260ebde29f8202281cbe30c291cd1f0ee25694b54e`)
- `ctgov_nct02305927` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02305927` (SHA-256: `2c944754008fa8ad21d92397626db0bfeab11d53bfb93a8e7a55c7a46d79a0ab`)

The target is a secondary analysis of a randomised, triple-blind, placebo-controlled trial of maternal vitamin D3 in 2300 pregnant women living with HIV in Dar es Salaam, conducted June 2015 to October 2019. The analysis covers 1312 infants with CREDI data at 12 months (653 placebo, 659 vitamin D). The paper reports three tables and two figures, plus supplemental tables. The JATS full text is the canonical source. The registry record was not used for any sealed check.

## Audited Claims & Verbatim Quotes

The primary claim is a null effect of maternal vitamin D supplementation on overall CREDI z-scores at one year. Table 2 prints the placebo mean 0.10 (SD 1.13) and the vitamin D mean 0.14 (SD 1.15), with a standardised mean difference of 0.03 (95% CI -0.09 to 0.15) and p = 0.66. Table 1 footnote, the source of the sealed checks, reads: "*Data were available for 1237 infants on exclusive breastfeeding at 6 months, and for 1275 infants on breastfeeding reported within 7 days before the 12-month visit." The Methods state: "We conducted complete case analyses with the intention-to-treat approach as the primary analytic strategy."

## Deterministic Forensic Verification

Rows run: all printed percentages in the categorical blocks of Table 1 (eleven categorical items per arm, 31 printed cells per arm and 62 in total, with arm totals 653 and 659), the count sums of each block, the breastfeeding rows, and the Table 2 and Table 3 CI-midpoint and CI-containment consistency. Checks sealed: 3, all FINDING_CONFIRMED: two supplement_conservation denominator checks for the breastfeeding footnotes and one regression_consistency check for the Table 3 maternal age 18-24.9 row.

Table 1 percentages reproduce within 0.05 for every cell. The arm totals of 653 and 659 are the placebo and vitamin D totals in Table 2, and each block's counts sum to them. The breastfeeding denominators are not printed. For exclusive breastfeeding the printed percentages fix them uniquely: 323 of 607 is 53.2 percent and 380 of 616 is 61.7 percent, a sum of 1223. For the 7-day item the printed percentages allow a small range: 169 of 607 to 609 rounds to 27.8 percent and 165 of 615 to 616 rounds to 26.8 percent, a combined 1222 to 1225. That range includes 607 and 616, so the 7-day row is consistent with the exclusive breastfeeding denominators.

The footnote totals do not conserve against these denominators. With 1312 infants and a declared 75 missing for exclusive breastfeeding (1312 minus 1237), the expected count is 1237, against an arm-derived 1223, a gap of 14 infants. For the 7-day item (1312 minus 1275, a declared 37 missing), the expected count is 1275, a gap of 50 to 53 infants across the allowed range. Both are sealed as separate checks, since they rest on different footnote totals.

Table 3 row for maternal age 18-24.9 prints an SMD of 0.35 with CI (-0.83, 0.12). The estimate lies outside that interval, which the regression kernel flags, and this row is sealed as a finding. The CI midpoint is -0.355, the printed estimate with its sign reversed. The arm means (placebo -0.15, vitamin D 0.22) place vitamin D higher, which matches the positive SMD, so the interval appears to be printed on the opposite sign convention. Several other Table 3 rows show printed CI midpoints with the opposite sign to the printed SMD: maternal age 25 to 34.9 and 35 or older, both education groups, both previous-pregnancy groups and both income groups. In those rows the estimate still falls inside its printed interval, so the containment kernel passes them; they share the same sign-convention pattern as the sealed row.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the breastfeeding denominators, the counterfactual is the arm-level count that would reconcile with each footnote total. To reach the 1237 total with the vitamin D denominator fixed at 616, the placebo denominator would have to be 621. Then 323 of 621 is 52.0 percent, not the printed 53.2, and 169 of 621 is 27.2 percent, not the printed 27.8. To reach the 1275 total, the placebo denominator would have to be 659, giving 49.0 percent for exclusive breastfeeding and 25.6 percent for the 7-day item. Neither alternative reproduces the printed percentages, so no arm-level denominator reconciles both footnote totals with the printed values.

The primary claim is unaffected by these denominators. The Table 2 analysis uses the 1312 infants, not the breastfeeding subsets, so the discrepancy does not change the effect estimate. The headline impact is therefore recorded as not affecting the headline.

## Falsification Checks & Alternative Explanations

The footnote discrepancy was tested against the alternatives the paper does not rule out. Twin infants account for part of the difference between the 1295 mothers in the Table 1 header and the 1312 infants whose characteristics are counted; the paper states that clustering for twin infants was handled in the analysis. Twins explain the 17-count difference between maternal and infant totals, but they do not change the breastfeeding arm denominators, which are fixed by the percentages. The paper states complete-case analysis for the child development outcomes, and no missing-data rule is stated for the breastfeeding items. No alternative denominator tested reproduces the footnote totals.

The Table 2 CI midpoints match the printed SMDs within rounding, and the CI widths imply p-values close to those printed. The Table 3 18 to 24.9 row was tested under the sign-reversed convention. An estimate of -0.35 would sit inside the printed interval, but the arm means support a positive estimate, so no single convention makes the printed estimate, interval and means agree; the row stays a finding. The headline null result in Table 2 does not use this subgroup row.

## Limitations & Scope of Verdict

The verdict is limited to the JATS full text, the printed tables and footnotes, and the registry record used by the precheck. The supplemental tables (1, 3 and 5 to 7) and figure 1 were not retrieved or read as images, so claims resting on them are not verified. The derived arm denominators (607 and 616) are inferred from the printed percentages, not printed directly. The breastfeeding checks depend on the footnote totals being the intended denominators for those items; if the paper reports different totals in the supplement, the result could change. The registry was not used for a registry_diff check. Of the Table 3 sign pattern, only the 18-24.9 row fails containment and is sealed; the verdict does not characterise the intent of the authors or the reason for the footnote totals.
