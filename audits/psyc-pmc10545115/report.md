# Audit Report: Impact of taxes and warning labels on red meat purchases among US consumers: A randomized controlled trial.

- Work ID: `psyc-pmc10545115`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmed.1004284`
- PMCID: `PMC10545115`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10545115` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10545115&retmode=xml` (SHA-256: `bba7a08dbe03a9ae84dedf4b4de19367aa9defda938667a41766b04cf96e0624`)
- `ctgov_nct04716010` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04716010` (SHA-256: `ff00ffb0d4f89c05ebe82f92721055d5b40dfe0a1bebda06579188d9af252b18`)

Taillie et al. (2023) conducted a 4-arm randomized controlled trial (`NCT04716010`) between October 18, 2021 and October 28, 2021 in a naturalistic online grocery store. Among 5,533 screened US adult consumers, 4,160 were enrolled/randomized (4,158 shown in Figure 2, 4,106 starting the shopping task in S9 Table) and 3,518 completed the shopping task across four conditions: control (`n = 887`), health and environmental warning labels (`n = 891`), a 30% red meat tax (`n = 874`), and combined warning labels plus tax (`n = 866`). The manuscript was received April 3, 2023, accepted August 22, 2023 (141-day editorial turnaround), and published September 18, 2023 in *PLoS Medicine*. Co-primary outcomes were the percentage and count of shopping basket products containing red meat, analyzed via fractional probit and Poisson regression models with robust standard errors and no baseline covariates.

## Audited Claims & Verbatim Quotes

Two primary-outcome confidence interval claims in the Results section (`pmc_pmc10545115`, `.//sec[@id='sec020']`) diverge from the arm-level summary data recorded in ClinicalTrials.gov (`ctgov_nct04716010`):

- Warning label count claim (`pmc_pmc10545115`): `"the shopping basket for the control condition was 3.5 items (95% CI [3.4 items, 3.6 items]), compared to 3.2 items (95% CI [3.0 items, 3.5 items]) in the warning label condition ( p = 0.002)"`
- Tax count claim (`pmc_pmc10545115`): `"and 3.1 items (95% CI [2.8 items, 3.3 items]) in the tax condition ( p < 0.001)."`
- Registered arm means, SDs, and sample sizes (`ctgov_nct04716010`): `"measurements": [ { "groupId": "OG000", "value": "3.5", "spread": "1.7" }, { "groupId": "OG001", "value": "3.2", "spread": "1.8" }, { "groupId": "OG002", "value": "3.1", "spread": "1.6" }, { "groupId": "OG003", "value": "2.7", "spread": "1.6" } ]` with arm counts `BG000 = 887`, `BG001 = 891`, `BG002 = 874`, `BG003 = 866` (`total = 3,518`).
- Stated statistical model (`pmc_pmc10545115`, `.//sec[@id='sec008']`): `"We used Poisson and fractional probit regression models for the count and percent of items in the basket that contained red meat, respectively, and linear regression models for the remaining outcomes, with condition as the independent variable. We used robust standard errors in all models"`
- Secondary calorie claim (`pmc_pmc10545115`, `.//abstract`): `"Compared to the control, the combined condition reduced calories purchased (-311.9 kcals, 95% CI [-589.1 kcals, -34.7 kcals], p = 0.027)"`

## Deterministic Forensic Verification

Seven deterministic checks in `proof.json` were executed against the SHA-256-pinned XML and ClinicalTrials.gov JSON sources:

1. `chk_warning_count_ci` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`): In a saturated 4-arm model with `n = 891`, `mean = 3.2`, and `SD = 1.8` (`ctgov_nct04716010` and `S3 Table`), the standard error of the arm mean is `1.8 / sqrt(891) = 0.060302` (`df_resid = 3514`). The expected 95% confidence interval is `[3.0818, 3.3182]` (width `0.2364`). The published interval `[3.0, 3.5]` (width `0.50`) fails the `ci_se_algebraic_mismatch` bound even under a `0.05` 1-decimal rounding tolerance (`|3.3182 - 3.5| = 0.1818`).
2. `chk_tax_count_ci` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`): With `n = 874`, `mean = 3.1`, and `SD = 1.6`, the standard error is `1.6 / sqrt(874) = 0.054121` (`df_resid = 3514`), yielding an expected 95% confidence interval of `[2.9939, 3.2061]` (width `0.2122`). The published interval `[2.8, 3.3]` (width `0.50`) violates algebraic consistency at the lower bound by `0.1939`.
3. `chk_calories_combined_ci` (`regression_consistency` -> `REPRODUCED_CLEAN`): For the combined-arm calorie reduction (`beta = -311.9`, `95% CI [-589.1, -34.7]`), the implied `SE = 141.43` reproduces `[-589.1932, -34.6068]`.
4. `chk_calories_combined_nhst` (`nhst` -> `REPRODUCED_CLEAN`): The implied `t = -2.2053` (`df = 3514`) yields two-sided `p = 0.0275`, matching the reported `p = 0.027`.
5. `chk_registry_nct04716010` (`registry_diff` -> `REPRODUCED_CLEAN`): `NCT04716010` was submitted January 14, 2021 (277 days before study start), pre-specified both co-primary outcomes verbatim, and recorded `4,160` enrolled vs `3,518` analyzed participants (ratio `0.8457`, within the 25% attrition threshold).
6. `chk_table1_gender_contingency` (`contingency` -> `REPRODUCED_CLEAN`): Table 1 gender counts sum exactly to row totals (`2,126`, `1,377`, `15`) and arm totals (`887`, `891`, `874`, `866`; `N = 3,518`).
7. `chk_table1_baseline_carlisle` (`baseline_carlisle` -> `REPRODUCED_CLEAN`): Carlisle-Stouffer aggregation across all 9 categorical baseline variables in Table 1 yields `p = 0.7813` (correlation-adjusted `p = 0.9012`, Fisher `p = 0.4455`), consistent with intact random assignment.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To reproduce the published 95% confidence interval width of `0.50` (`[3.0, 3.5]` and `[2.8, 3.3]`) for sample sizes `891` and `874`, the arm standard errors would have to be `SE = 0.50 / (2 * 1.9606) = 0.1275`, corresponding to sample standard deviations of `SD = 3.81` (Warning Label) and `SD = 3.77` (Tax)—more than double the documented `SD = 1.8` and `SD = 1.6` reported in both `NCT04716010` and `S3 Table`. Moreover, if the Warning Label arm truly had `SE = 0.1275`, comparing `3.2` against the Control arm (`3.5`, `SE = 0.0571`) yields `SE_diff = 0.1397`, `z = -2.147`, and `p = 0.0318`, contradicting the reported `p = 0.002` by more than an order of magnitude (and placing the Control mean `3.5` inside the Warning Label 95% CI). Conversely, using the true `SD = 1.8` and `SD = 1.6`, the counterfactual 95% CIs are `[3.1, 3.3]` and `[3.0, 3.2]`, and pairwise comparisons yield `p = 0.0003` (or `0.002` under robust/Poisson variance) and `p < 0.001`.

## Falsification Checks & Alternative Explanations

We tested four alternative explanations for the wide, asymmetric count confidence intervals:
1. *Poisson model-based vs. robust sandwich SEs and log-link endpoint transformation*: Under the saturated 4-arm Poisson model (`condition` only), model-based Poisson SEs are `sqrt(3.2 / 891) = 0.0599` and `sqrt(3.1 / 874) = 0.0596`, and exponentiated Wald CIs (`exp(xb +/- 1.96 * SE_log)`) yield `[3.084, 3.320]` and `[2.985, 3.219]`. Neither model-based variance nor log-link transformation produces `[3.0, 3.5]` or `[2.8, 3.3]`.
2. *Covariate adjustment or sensitivity-model substitution*: Supplemental sensitivity tables (`S5 Table` and `S11 Table` for Heckman, IPW, expenditure-trimmed, and duration-trimmed models) all report difference CIs of `-0.3 (-0.4, -0.1)` and `-0.4 (-0.6, -0.3)`, confirming standard errors near `0.06`.
3. *Graphical corroboration in Figure 3 Panel B*: Direct pixel inspection of `pmed.1004284.g003.jpg` confirms the plotted error bars span approximately `[3.10, 3.33]` for Warning Label and `[3.00, 3.22]` for Tax, matching `NCT04716010` rather than the main-text prose.
4. *Separate editorial table-header mismatch in Table 2*: In `Table 2` (`pmed.1004284.t002`), columns 2–4 carry the header `"Difference vs. control (95% CI)"`, yet rows 1–3 (`Total calories`, `Total saturated fat`, `Total sodium`) display arm means (`10,040.5`, `9,632.5`, `9,504.0`; `155.8`, `145.2`, `142.7`; `18.0`, `17.6`, `17.9`) while only row 4 (`Grams of products containing red meat`) displays differences vs. control (`-78.5`, `-320.5`, `-421.4`). This is a formatting header error rather than an algebraic CI contradiction.

## Limitations & Scope of Verdict

This audit verified the JATS XML full text (`PMC10545115`) and ClinicalTrials.gov API v2 record (`NCT04716010`), supplemented by published figure and supplementary table inspection for falsification. Participant-level microdata were not deposited in `PMC10545115`, so raw regression re-estimation from individual shopping baskets could not be executed in a sandbox. The confirmed finding is strictly confined to the algebraic impossibility of the two published count-outcome 95% confidence intervals (`[3.0, 3.5]` and `[2.8, 3.3]`) in the Results narrative relative to the study's own registered arm parameters (`NCT04716010`), `S3 Table`, `S5 Table`, and `Figure 3 Panel B`. All checked baseline balance, registry alignment, primary percentage CIs, and secondary calorie regression checks reproduced cleanly, and no inference of personal intent is drawn.
