# Audit Report: Chile's 2014 sugar-sweetened beverage tax and changes in prices and purchases of sugar-sweetened beverages: An observational study in an urban environment.

- Work ID: `nutr-pmc6029755`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1002597`
- PMCID: `PMC6029755`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6029755` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6029755&retmode=xml` (SHA-256: `c37e1e47a49ddc3f6accdce8bb32d9eea2798090e11802e41a77eec624c854b1`)

Caro et al. (2018), published in *PLOS Medicine* (received November 3, 2017; accepted May 29, 2018; published July 3, 2018; 207-day editorial turnaround), evaluate Chile's October 1, 2014 modification to its existing 13% ad valorem beverage tax. The reform raised the tax to 18% on industrialized high-sugar beverages (H-SSBs, greater than 6.25 g sugar/100 mL) and lowered it to 10% on industrialized low- or no-sugar beverages (L-SSBs, less than 6.25 g sugar/100 mL), while leaving plain water, milk, 100% fruit juices, coffee, and tea untaxed. Using longitudinal Kantar WorldPanel Chile household purchase scanner data from January 1, 2013, through December 31, 2015, the authors analyze an analytic panel of 1,795 households present across all 36 months (`64,620` household-month observations) and `114,003` market-month product observations across three main tables: Table 1 (adjusted real prices via log-linear random effects with Duan smearing), Table 2 (monthly per capita purchased volume in mL via correlated random effects tobit models), and Table 3 (monthly per capita purchased calories in kcal via correlated random effects tobit models).

## Audited Claims & Verbatim Quotes

All audited numerical entries were anchored directly to `pmc_pmc6029755` (`PMC6029755_fullText.xml`). In Table 2 (`pmed.1002597.t002`), the `Untaxed` row reports household average monthly purchased volume changes relative to the counterfactual across low-SES, high-SES, and overall strata:

> "Untaxed - 472 ( - 723 , - 221) -213 (-497, 71) - 371 ( - 611 , - 131) - 4.3% ( - 6.6% , - 2.0%) 1.4% (-3.3%, 0.5%) - 3.1% ( - 5.1% , - 1.1%) 0.035"

The accompanying Table 2 footnote specifies the analytic sample and multiple-testing convention:

> "Note: Analytic sample considers only households present in the sample during the complete period. 95% CIs in parentheses. Results significantly different from zero indicated in bold, using the Sidak-Dunn method for multiple hypotheses testing (critical value alpha = 0.0102)."

In the Results narrative (`.//sec[@id='sec020']`), the authors summarize the high-SES untaxed beverage volume result as statistically null:

> "Specifically, relative to their respective counterfactuals, high-SES households had no change in the volume of untaxed beverages purchased, while low-SES households decreased the volume of untaxed beverage purchases by 4.3% (95% CI -6.6%--2.0%)."

For comparative cross-table verification, Table 2 reports overall H-SSB (`Taxed 18%`) volume change as `−3.4% (−5.9%, −0.9%)` and overall L-SSB (`Taxed 10%`) volume change as `10.7% (7.5%, 13.9%)`; Table 3 reports overall H-SSB calorie change as `−4.0% (−6.3%, −1.9%)`; and Table 1 reports carbonated H-SSB price change as `2.0% (1.0%, 3.0%)`.

## Deterministic Forensic Verification

Running `regression_consistency` across the primary outcome tables yields one confirmed mathematical contradiction (`REGRESSION_CI_STAT_IMPOSSIBILITY`, check `chk-1-t2-untaxed-highses-pct`) and four clean reproductions (`chk-2` through `chk-5`), alongside a clean `llm_and_reference_forensics` scan (`chk-6-llm-residue`, zero conversational prompt-residue hits):

1. **Table 2, Untaxed, High-SES percentage change (`chk-1-t2-untaxed-highses-pct`)**: With `beta = 1.4`, `ci_low = -3.3`, `ci_high = 0.5`, and `df_resid = 64619`, the kernel flags `point_estimate_outside_ci`. The reported point estimate (`+1.4%`) exceeds the upper 95% confidence limit (`+0.5%`) by `+0.9` percentage points and differs from the interval midpoint (`(-3.3 + 0.5) / 2 = -1.4%`) by `+2.8` percentage points.
2. **Table 2, Taxed 18% overall volume (`chk-2-t2-hssb-overall-pct`)**: `beta = -3.4`, `ci_low = -5.9`, `ci_high = -0.9` reproduces cleanly (`midpoint = -3.40%`, containment satisfied).
3. **Table 2, Taxed 10% overall volume (`chk-3-t2-lssb-overall-pct`)**: `beta = 10.7`, `ci_low = 7.5`, `ci_high = 13.9` reproduces cleanly (`midpoint = 10.70%`, containment satisfied).
4. **Table 3, Taxed 18% overall calories (`chk-4-t3-hssb-kcal-overall-pct`)**: `beta = -4.0`, `ci_low = -6.3`, `ci_high = -1.9` reproduces cleanly (`midpoint = -4.10%`, within 1-decimal rounding).
5. **Table 1, Carbonated H-SSBs overall price (`chk-5-t1-carb-hssb-price-pct`)**: `beta = 2.0`, `ci_low = 1.0`, `ci_high = 3.0` (`df_resid = 114002`) reproduces cleanly (`midpoint = 2.00%`, containment satisfied).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the correlated random effects tobit specification, the absolute difference and percentage change for any subgroup share the same underlying counterfactual baseline mean (`counterfactual_mean = absolute_difference / (percentage_change / 100)`). For High-SES untaxed volume in Table 2, the reported absolute difference is `−213 (−497, 71)` mL/person/month. Dividing `−213` by the 95% confidence-interval midpoint `−1.4%` (`−0.014`) yields a coherent counterfactual baseline of `15,214` mL/person/month. Under that same baseline, the upper bound `+71` mL corresponds to `+71 / 15,214 = +0.47%` (rounding to `+0.5%`), and the lower bound `−497` mL corresponds to `−497 / 15,214 = −3.27%` (rounding to `−3.3%`). A point estimate of `−1.4%` would reproduce both the symmetric confidence interval `(−3.3%, 0.5%)` and the negative absolute difference `−213` mL/person/month. Publishing `+1.4%` instead reverses the sign of the estimate, placing it outside its own confidence interval and contradicting the negative absolute change in the adjacent column.

## Falsification Checks & Alternative Explanations

We tested benign explanations for the Table 2 High-SES untaxed entry (`1.4% (−3.3%, 0.5%)`):

- **Rounding tolerance**: Maximum one-decimal rounding error is `±0.05` percentage points per bound (`±0.10` pp on the midpoint). The observed gap of `0.90` pp above the upper bound (`+0.5%`) and `2.80` pp from the midpoint (`−1.4%`) exceeds rounding bounds by an order of magnitude.
- **Nonlinear back-transformation or asymmetric bootstrap intervals**: Table 1 price regressions apply natural-log transformations and Duan smearing factors, which produce mild asymmetry in `L-SSB concentrates` (`−7.6% [−9.8%, −3.5%]`) while still keeping every point estimate inside its interval. By contrast, Table 2 models linear monthly volume via correlated random effects tobit, and every other percentage-change cell in Table 2 (20 of 21 cells) and Table 3 (12 of 12 cells) is symmetric around its point estimate within `0.1` percentage points.
- **Sidak–Dunn multiple-testing adjustment**: The Sidak–Dunn rule (`alpha = 0.0102` in Tables 1–2; `alpha = 0.0127` in Table 3) alters only boldface significance indicators, not 95% confidence interval containment.
- **Omitted negative sign / typographical sign inversion**: The counterfactual check shows `−1.4%` satisfies both interval symmetry and sign consistency with `−213` mL/person/month; however, the published XML and table text explicitly print `1.4%` without a minus sign.

## Limitations & Scope of Verdict

This audit covers the full JATS XML text, editorial metadata, and main Tables 1–3 of `PMC6029755`. Underlying commercial Kantar WorldPanel Chile microdata and supplementary PDF/DOC files (`S1–S8 Tables`, `S1–S4 Figs`) are not bundled in the canonical XML snapshot and were not re-estimated. The confirmed defect is localized to a single point estimate in Table 2 (`Untaxed`, High SES percentage change: `1.4%` vs. `95% CI −3.3% to 0.5%` and absolute change `−213` mL/person/month), likely reflecting a missing negative sign during table preparation rather than a model failure affecting the paper's headline H-SSB (`−3.4%` volume, `−4.0%` calories) or L-SSB (`+10.7%` volume) conclusions, which pass all audited interval-containment checks.
