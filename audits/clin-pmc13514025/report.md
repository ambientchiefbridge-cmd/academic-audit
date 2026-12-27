# Audit Report: Changes in evidence used for FDA Novel Drug Approvals: 2016-2024.

- Work ID: `clin-pmc13514025`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0342878`
- PMCID: `PMC13514025`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a descriptive review of the studies used in FDA novel drug approvals from 2016 to 2024, linked to ClinicalTrials.gov records. The abstract gives N = 6,763 studies linked to approved drugs. The analysed quantities are the number of trials per approval (three categories: one, two, or three or more), the sponsor share of studies by year (Table 1), and the public posting delay for results. The audited source is the JATS full text in the PMC record (`pmc_pmc13514025`, SHA-256 recorded in the source anchor above). Figures 1 to 3 were not read as images, and no supplementary file is in the cached source. The ClinicalTrials.gov records behind the counts were not retrieved, so no registry comparison was made.

## Audited Claims & Verbatim Quotes

The audit covered the Results sentences that give test statistics, the Table 1 sponsor shares, the regression sentence in the funding section, and the abstract count. The sealed checks quote the Results sentence for the chi-square test, the Results sentences for the two ANOVA trend tests, and the Methods sentences that name the tests. Verbatim quotes are in the proof. The principal quotes are the chi-square result "X² = 26.20, df = 8, p < .0001" (Results, Number of trials in approvals), the ANOVA results "F 1/6753 = 417.98" and "F 1/6006 = 129.96" (same section), the regression "percent industry funded = 0.037 X year - 73.74; R 2 = .45" (Results, Funding sources), and the Table 1 row "Industry 44.6% 43.5% 55.2% 66.4% 42.2% 68.5% 66.1% 69.9% 80.4%".

## Deterministic Forensic Verification

Three nhst checks were sealed. Two are REPRODUCED_CLEAN and one is a discrepancy. The two passing checks recompute the ANOVA linear-trend tests from their printed F statistics and printed degrees of freedom (F(1, 6753) = 417.98 with p < .0001, and F(1, 6006) = 129.96 with p < .001). The recomputed p values are 3.5e-90 and 8.5e-30 (derived), so both printed bounds hold. The failing check recomputes the chi-square test X² = 26.20 with df = 8. The recomputed p is 0.00097 (derived), which rounds to .0010 and is not below .0001. The rounding bounds on the statistic (26.195 to 26.205) give p between 0.00097 and 0.00097 (derived), so no value within the printed precision reaches .0001. The verdict code is MINOR_NHST_DRIFT with the p-value operator "<", and the significance decision at alpha 0.05 is unchanged.

Rows run: two ANOVA F tests, one chi-square test, the Table 1 year columns (nine columns of five shares each), and the text-to-table comparisons for the NIH share and the industry shares. Rows sealed: three. Rows not sealed are listed below.

Table 1 has no counts and no column n, so the shares cannot be tested as percentages of a count. The nine year-columns sum to 100.0 except 2021 (99.9) and 2022 (100.1). Five one-decimal entries can each deviate by up to 0.05, so a column total can deviate by up to 0.25 from 100; both values are inside that range. For each year, whole-number denominators that reproduce every printed share exist (derived by searching denominators up to 3,000): 166 (2016), 414 (2017), 87 (2018), 223 (2019), 83 (2020), 343 (2021), 381 (2022), 229 (2023) and 296 (2024). Since the paper prints no n, no percentage check was sealed.

The regression sentence was recomputed from the nine printed industry shares in Table 1. The derived OLS slope is 4.105 percentage points per year (0.04105 on the proportion scale), the intercept is -8232 (percent scale), R² is 0.668, and the two-sided p is 0.007. The printed values are slope 0.037, intercept -73.74, R² .45 and p < .01. The printed equation does not reproduce from Table 1, and the printed R² of .45 with nine points would give an F(1, 7) p of 0.048 (derived). The paper does not state that the regression used the nine annual shares, so the discrepancy was not sealed.

The chi-square X² = 48.19 with p < 0.001 gives no df in the text. The nine-year by three-category table implies df 16 (derived), where p = 4.4e-05, which is consistent with the printed bound. The df was not printed, so no check was sealed.

The text values for NIH (2.97% in 2016, 0.41% in 2023) round to the printed Table 1 values of 3% and 0.4%. This was checked by hand; no check was sealed for it.

The Discussion says industry sponsors "accounted for the majority of funding across all years". Table 1 prints industry shares below half in 2016 (44.6%), 2017 (43.5%) and 2020 (42.2%), and adding the "Industry & Other" row still leaves 2016 and 2020 below half. No kernel compares a worded claim with a table cell, so this is listed here and is not sealed.

The checks report the overall verdict FINDING_CONFIRMED with headline_finding_impact does_not_affect_headline and severity tier 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed chi-square check, the degrees of freedom were varied to test whether a benign alternative reproduces the printed bound. With df 7, p = 0.00046; with df 9, p = 0.00189; with df 10, p = 0.00348 (all derived). None of these is below .0001. At df 8 the recomputed value is .00097, which is .0010 at four decimals and would be reported as p < .001. The df of 8 matches a nine-year by two-group table (9 - 1 times 2 - 1 = 8), so the printed df is the value the structure implies. The Yates correction applies only to 2 by 2 tables and does not apply to this table. The paper names the Pearson test, so the uncorrected statistic is the one that was tested.

The significance decision at alpha 0.05 is the same under every value tested, so the misstatement does not change whether the trend is significant.

## Falsification Checks & Alternative Explanations

The falsification fields for the chi-square check were completed. The model adjustment field states that the paper names no covariate adjustment and no correction. The methods field quotes the Methods sentence "A Pearson chi-square test was employed to evaluate changes in the distribution of the number of trials used for approval." The tailedness field records that the chi-square p is an upper tail and that the paper names no one-sided test.

Alternative explanations were tested. A different degrees-of-freedom value (7, 9 or 10) does not reproduce the printed bound. A continuity correction does not apply to a 9 by 2 table. A rounding explanation does not apply, because the bounds of the statistic remain above the printed p. A typographical explanation (".0001" for ".001") is the most direct reading, but the paper does not state it, so the verdict reports the mismatch rather than the cause.

The unsealed items were tested against alternatives as well. The regression discrepancy could be explained by a different unit of analysis, such as study-level data, which the paper does not describe. The ANOVA degrees of freedom (6753 and 6006) differ from the abstract N of 6763 by a number that depends on the unit and the exclusions, which the paper does not state. The Table 1 shares fit whole-number denominators in every year, so no alternative denominator was excluded by the arithmetic alone.

## Limitations & Scope of Verdict

The verdict covers the cached JATS full text. Figures 1 to 3 were not read as images, so the means, the percentages of approvals by trial count, and the phase shares that appear only in figures were not checked. No supplementary file is in the cached source. The ClinicalTrials.gov records were not retrieved, so the sponsor classification, the posting dates and the exclusion counts could not be compared with the source database. The Discussion's external figures (the 65% single-study review) and the Introduction's uncollected-fines estimate were not checked against their sources.

The sealed finding concerns one printed p value in a secondary trend test. It does not bear on the headline claims: the decline in trials per approval, the rise in industry sponsorship, and the posting delay. The regression on industry share and the Table 1 shares were not sealed, because the unit of analysis and the denominator are not printed. Those items are reported with their recomputed values so that a reader can compare them with the source. The verdict does not assess whether the policy changes caused the trends, which the paper itself says the design cannot establish.

Counts for this bundle: 3 checks sealed, 2 REPRODUCED_CLEAN and 1 failing. Rows run: two ANOVA tests, one chi-square test, Table 1 (nine columns, five shares each), the NIH and industry text values, and the regression equation. Rows sealed: three. Rows not sealed: Table 1 shares (no n printed), the regression, the chi-square with X² = 48.19 (df not printed), the text means and the figure-only percentages.
