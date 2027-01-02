# Audit Report: The role of doulas in respectful care for communities of color and Medicaid recipients.

- Work ID: `nutr-pmc9796025`
- Track: `nutrition-epi`
- DOI: `10.1111/birt.12655`
- PMCID: `PMC9796025`
- Journal: Birth (Berkeley, Calif.)

## Target Work & Canonical Source Anchors

The audited article is a 2022 cross-sectional analysis of the Listening to Mothers in California survey (2018). The source is the JATS XML for PMC9796025, recorded as `pmc_pmc9796025` (`jats_xml`, SHA-256 `57d3e29468ccda663cf386090125f4839357cdc3abb0eb216da0eedcca4fd06f`). The survey had 2539 completed interviews (response rate 54%). The analytic sample is 1977 women. The article reports 1977 as the analytic n, with 1651 women without a doula and 326 with one. Supplementary Tables S1 and S2 were not retrieved and are not used. Figures 1 and 2 are image files. Their values are not used as inputs, and any figure-only value is identified as such below.

Three tables are in the source. Table 1 gives counts and weighted percentages with 95% CIs by doula status. Table 2 gives weighted percentages of high respectful care with 95% CIs. Table 3 gives unadjusted and adjusted odds ratios, and ratios of odds ratios, with 95% CIs.

## Audited Claims & Verbatim Quotes

The sealed claims compare one methods sentence with Table 1. The sentence reads: "The proportion missing was 2.4% for education, 2.7% for marital status, and 1.3% for provider classification, 0% for parity, and 14.7% for income." The same sentence is placed after "We imputed missing responses on these six covariates", and the six covariates are listed in the analysis section.

The matching rows in Table 1 read "Missing 12 0.7 [0.4, 1.3]" (Education), "Missing 16 0.9 [0.5, 1.5]" (Marital status), "Missing 16 0.7 [0.4, 1.2]" (Birth provider) and "Missing 242 12.2 [10.7, 13.8]" (Income). Each row gives the unweighted count of 1977 women and a weighted percentage. The Parity block has no Missing row, which matches the stated 0%.

Other claims checked against the tables are the abstract odds ratio "1.4 (95% CI: 1.0–1.8)", the Results statement "Overall, 15.7% were supported by a doula", the high-respectful-care percentages "49.6% of women (95% CI: 43.9–55.3)" and "43.3% without (40.8–45.8)", and the ratio-of-odds-ratios values "2.4 [0.8–7.0]", "2.8 [0.9–8.3]" and "2.0 [1.2–3.4]".

## Deterministic Forensic Verification

Claim-consistency matched checks: 30 text-to-table pairs were run with the kernel's matched rule. Of these, 26 pass and 4 fail. The 4 failures are the missing-data percentages sealed below, as separate checks (education, marital status, birth provider, income). The 26 passing pairs are the abstract odds ratio, the overall doula share, the high-respectful-care percentages, the Table 1 race, insurance, income, and language shares used in the Results, and the Table 3 ratios quoted in the text.

Log-ratio midpoint checks: all 61 ratio cells in Table 3 (unadjusted, adjusted, race-interaction and insurance-interaction columns) were run with the kernel's `log_ratio_ci_midpoint` rule, at the printed decimals. All 61 are feasible. None is sealed.

CI containment: Table 1 has 77 percentage cells. Of these, 76 parse, and all 76 lie inside their CI. The 77th is the Income, Above poverty, Yes-column cell printed "41.9 [36.4,4 7.7]", which the lead check flagged as "41.9 36.44". The lead is a parsing artifact of the space, not a containment failure: with the limit read as 47.7 the CI is [36.4, 47.7] and contains 41.9, so the lead is not sealed. The space in "4 7.7" appears to be a typesetting break in the source. Read as 47.7, the cell lies inside its CI. Table 2 has 54 cells and Table 3 has 61 cells, and all lie inside their CIs.

Count reconciliation: every Table 1 block sums to 1977. The No-doula column sums to 1651 and the Yes column to 326 in each block that has a column split. Table 1 percentages are weighted, so they cannot be reproduced from the counts. These count sums are therefore reconciliation checks only and are not counted as substantive.

Rows run, passed and sealed, counted by script: matched text-to-table pairs, 30 run, 26 pass, 4 sealed; log-ratio midpoint, 61 run, 61 pass, 0 sealed; CI containment, 76 + 54 + 61 = 191 cells run, 191 pass, none sealed; count reconciliation, 9 Table 1 blocks run, 9 pass. The verifier reports 4 checks, all CLAIM_CONSISTENCY_MISMATCH.

Sealed claims, all on the missing-data sentence: education 2.4% against 0.7% (Table 1, weighted; 0.6% unweighted); marital status 2.7% against 0.9% (0.8% unweighted); birth provider 1.3% against 0.7% (0.8% unweighted); income 14.7% against 12.2% (12.2% unweighted). Each gap exceeds the two half-units of tolerance at one decimal (0.1). All four are reported with the mechanism diagram at `diagrams/mechanism.svg`.

![Sealed missing-data comparisons against Table 1](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Each sealed value was rerun under the readings the paper does not rule out. The printed percentages are weighted. The unweighted readings, computed from the counts in Table 1, are 12/1977 = 0.6% (education), 16/1977 = 0.8% (marital status), 16/1977 = 0.8% (birth provider) and 242/1977 = 12.2% (income). None of these matches the text value.

The text percentages imply the following counts, computed as percentage times 1977. Education implies about 47.4 women against 12 printed. Marital status implies about 53.4 against 16. Birth provider implies about 25.7 against 16. Income implies about 290.6 against 242. The differences are 35.4, 37.4, 9.7 and 48.6 women (derived).

Some denominators would reproduce a text value from the printed count. For education, 12 missing women give 2.4% at a denominator between 490 and 510. For marital status, 16 give 2.7% at 582 to 603. For birth provider, 16 give 1.3% at 1186 to 1279. For income, 242 gives 14.7% at 1641 to 1651 (derived). None of these denominators is printed in the article. The one nearest to a printed count, 1651, is the number of women without a doula. That reading does not hold, because the No-doula column of Table 1 places only 192 of the 242 missing-income women, giving 192/1651 = 11.6%.

The income row also conflicts with the complete-case sample. The paper reports a complete-case n of 1687 (printed). That implies 1977 minus 1687, or 290, women with a missing covariate. Table 1 gives 242, 12, 16 and 16 missing women for income, education, marital status and birth provider. The parity and language blocks have no Missing row. The union of missing women cannot exceed the sum, so the maximum is 286. The printed complete-case n therefore leaves at least 1691 complete cases by Table 1 arithmetic, not 1687. No kernel mode tests a union bound, so this is reported and not sealed.

## Falsification Checks & Alternative Explanations

The kernel was rerun for each sealed check under the unweighted and alternative-denominator readings listed above. Each check still fails under every reading the paper does not rule out. The required falsification fields are present in each sealed check.

Near-threshold rows that pass the kernel's rule but sit at its edge are as follows. First, the overall doula share is 15.7% in the Results and 15.6% in Table 1, a gap of 0.1, which equals two half-units at one decimal. Second, the non-Hispanic white stratum is 1.0 [0.5–1.8] in the Results, while Table 3 prints the doula odds ratio 0.9 [0.5, 1.8] for the same model and CI. The gap is also 0.1, which passes at the boundary. Note that a single value cannot print as 0.9 and 1.0 under either rounding convention, so the Results figure should be read against the table.

Stratum-specific odds ratios in the abstract and Results are not printed in any table. Products of printed Table 3 values, with rounding bounds, give 2.52 (range 2.34–2.71) for non-Hispanic Black women against 2.7 in the text, 2.16 (2.00–2.33) for Asian/PI women against 2.3, and 1.17 (1.06–1.28) for Hispanic women against 1.3. The Medi-Cal stratum, 1.80 (1.66–1.95), matches 1.8. The first three are consistent only at the upper edge of their rounding range. They are listed as unsealed because the paper derives them from postestimation in Figure 1, which is not a printed table.

The sample flow from 2539 respondents to 1977 analytic women is not fully itemized. The text gives exclusions of 14, 15, 66 and 27 women, totalling 122. The remaining 440 are explained only by the requirement of valid answers to the respectful-care questions, which were asked of vaginal births and of cesareans after labor. No count is printed for that group, so the gap is explained and not sealed.

Unsealed items: the complete-case n of 1687 (Table S1 not retrieved; union bound above); the predicted probabilities 0.71, 0.68, 0.48, 0.54 and 0.39 (figure-only values, not used); and the abstract and Results values 1.8 [1.3–2.5] and 2.3 [0.9–5.6], which are stratum estimates not printed in any table. Weighted Table 2 percentages are not testable for conservation, because the paper states they are survey-weighted.

## Limitations & Scope of Verdict

The verdict rests on four sealed claim-consistency checks about one sentence. The odds ratios in Table 3 are consistent with their printed CIs and with the log-midpoint rule, but that is a consistency test, not a reproduction of the regression. The source data and imputation output are not available in the cache, so the model results cannot be recomputed here.

Table 1 percentages are weighted. Weighted percentages cannot be reproduced from printed counts, so the reconciliations here use counts only. The one parsed CI with a space inside its upper limit was read as 47.7, which is an inference from the source typesetting. Supplementary Tables S1 and S2 were not retrieved. The verdict therefore covers only the printed article and its JATS text. The figures are not used as numeric inputs.
