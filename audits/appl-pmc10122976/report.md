# Audit Report: Medicaid expansion and variability in mortality in the USA: a national, observational cohort study.

- Work ID: `appl-pmc10122976`
- Track: `applied-econ`
- DOI: `10.1016/s2468-2667(21)00252-8`
- PMCID: `PMC10122976`
- Journal: The Lancet. Public health

## Target Work & Canonical Source Anchors

- `pmc_pmc10122976` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10122976&retmode=xml` (SHA-256: `9ad8b0bceb0e8583b0b31fca3b3a4647e19197112e36c69167f69e7215ff28d9`)

The target is a national observational cohort study published in The Lancet Public Health in 2022. It uses state-level death-certificate rates for adults aged 25 to 64 years from CDC WONDER, linked to covariates from federal registries, for 2010 to 2018. The primary analysis is a multivariable difference-in-differences model comparing 32 expansion jurisdictions (31 states and the District of Columbia) with 17 non-expansion states. The cached source is the full-text JATS XML listed above. The PDF, the supplementary appendix (pages 3 to 27) and the figure images were not downloaded. The precheck found two tables, no printed test statistics and no p values, so the checks below use the printed counts and percentages that can be recomputed from the text and tables.

## Audited Claims & Verbatim Quotes

The audit examined four groups of printed claims.

1. Primary estimate. The Results text and Table 2 report an all-cause difference-in-differences of -11.8 deaths per 100 000 adults per year (95% CI -21.3 to -2.2). Results: "expansion states had 11·8 fewer deaths per 100 000 adults per year (95% CI 2·2-21·3) from any cause after Medicaid expansion than in non-expansion states." Table 2: "All causes 351·1 -11·8 (-21·3 to -2·2)".
2. County-level sensitivity counts. "the number of included counties varied by year from 2475 (79%) of 3143 counties (or county equivalents) in 2010 to 2513 (80%) in 2018 in this sensitivity analysis".
3. Uninsured change. "the decrease in the proportion of uninsured adults was greater in expansion states (-10·5% absolute change; -51·9% relative change) than in non-expansion states (-7·7% absolute change; -30·3% relative change)."
4. Sample composition. "The study included 31 expansion states and the District of Columbia, and 17 non-expansion states." The abstract gives 32 expansion states and 17 non-expansion states.

## Deterministic Forensic Verification

The audit ran 2 substantive checks and sealed 2. Both reproduced. A third comparison (the Results text against Table 2) was recomputed by hand and is not sealed, for the reason given below.

- chk-1, county count in 2010. 2475 / 3143 = 78.75%, which rounds to the printed 79% at whole-number precision. The difference of 0.25 points is inside the half-unit tolerance of 0.5 points. Reproduced.
- chk-2, county count in 2018. 2513 / 3143 = 79.96%, which rounds to the printed 80%. The difference of 0.04 points is inside the half-unit tolerance. Reproduced.
- Text against table, not sealed. The all-cause estimate in the Results text (-11·8 deaths per 100 000 adults per year, multivariable difference-in-differences) and the all-causes row of Table 2 (-11·8) agree when recomputed by hand, and the abstract prints the same value. The printed decimals use a middle dot, which cannot be bound to a numeric input, so the comparison is listed as unsealed with the reason "middle-dot decimal, cannot be bound".

The sealed checks use printed values only.

Checks run and not sealed, with the reason for each:

- Uninsured change, relative figures. Using the 2010 baselines printed in Table 1 (19.9% for expansion states and 25.7% for non-expansion states) and the printed absolute changes (-10.5 and -7.7 points), the relative changes are -52.8% (rounding bounds -53.15% to -52.38%) and -30.0% (bounds -30.21% to -29.71%). The printed -51.9% and -30.3% lie outside these bounds. The text does not state whether these changes use the population weights of Table 1 or the same age range, so the gap is not established as a discrepancy. It is listed as unsealed.
- Baseline all-cause mortality for expansion states. The Results text prints 311.2 per 100 000 ("age-adjusted") and Table 2 prints 351.1 ("adjusted", with a footnote listing demographic and economic covariates). The two labels describe different adjustments, so the values are not a matched pair. The row is unsealed.
- Table 1 census-region counts. Expansion counts 7 + 8 + 7 + 10 = 32 and non-expansion counts 1 + 3 + 10 + 3 = 17, which match the printed group sizes. The printed percentages (for example 7 (25.6%) of 32) do not equal count divided by group size. The footnote states that percentages are population-weighted, and the weights are not printed. Count-only sums are not substantive, so this row is not sealed.
- Table 1 means and SDs. These are weighted by state population aged 25 to 64 years. GRIM and GRIMMER do not apply to population-weighted values.
- Table 2 interval containment. All eight estimates lie inside their printed intervals, and each interval midpoint is within rounding of the printed estimate (for example, the all-cause midpoint is -11.75 against the printed -11.8). These are containment checks and are not counted as substantive.
- Table 2 partitions. Baseline internal plus external causes give 274.6 + 76.6 = 351.2 against the printed all-cause 351.1, a difference of 0.1. Difference-in-differences estimates give -11.2 + (-0.5) = -11.7 against -11.8. Both differences are inside the sum of the half-unit roundings (0.1). The rows are covariate-adjusted model outputs, so the partition is not a raw-mean conservation check.
- Abstract and Results figures for expansion states. The Results text gives 31 expansion states plus the District of Columbia, which equals the 32 in the abstract. Early (6) and late (7) adopters are part of the 25 states implemented on 1 January 2014 plus 7 late states, which totals 32. The early-adopter list in the text names six entries including the District of Columbia, while the text calls them six states. This is a wording point and is not a numeric check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the county percentages, whole-number rounding allows any count from 2468 to 2498 to print as 79% of 3143, and any count from 2499 to 2530 to print as 80%. The printed counts 2475 and 2513 fall inside these ranges. These bounds are derived from the printed denominator 3143 and the half-unit rounding of whole-number percentages.

For the uninsured relative figure, the printed -51.9% would be reproduced by a 2010 baseline near 20.2% (10.5 / 0.519 = 20.23), or by an absolute change near -10.3 points on the printed 19.9% baseline (0.519 * 19.9 = 10.33). For the non-expansion figure, the printed -30.3% would be reproduced by a baseline near 25.4% (7.7 / 0.303 = 25.41). The printed Table 1 baselines are 19.9% and 25.7%. These values are derived for comparison only. The audit does not treat either as the paper's method.

The primary difference-in-differences estimate has no recomputable counterfactual here. Its sensitivity to the choice of weights, covariates, the Conley-Taber inference and the Holm correction cannot be assessed from the printed tables, because the state-year data and the covariates were not retrieved.

## Falsification Checks & Alternative Explanations

For the county percentages, the alternative explanation is a different denominator. The paper prints 3143 counties or county equivalents as the total for both years. With that denominator, both printed percentages reproduce, so no other denominator is needed to explain the figures.

For the text-to-table comparison, the alternative explanation is that the Results sentence copies the Table 2 value. A hand comparison confirms only that the printed values agree. It does not test whether the model is correctly specified.

For the uninsured relative figures, three alternative explanations remain open and cannot be separated from the printed values. First, the text values may use population weights that differ from Table 1. Second, the uninsured measure may cover a different age range from the 25 to 64 years used in Table 1. Third, the relative change may be an average of each state's own relative change, which need not equal the ratio of the two averages. The paper states none of these, so the comparison remains unsealed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the two checks listed above and nothing else. It rests on 2 substantive checks, both county-count percentages, which is the minimum for this verdict. The primary estimate, the state-specific estimates, the Conley-Taber intervals, the Holm-adjusted significance levels, the interrupted time-series results, the county-level, income and insurance sensitivity analyses and the cause-specific models were not recomputed, because their inputs (CDC WONDER state-year data and the covariate sources) were not retrieved and their methods are not fully printed. The supplementary appendix and the figure images were not downloaded or read, so the state-level values in the abstract and the Figure 2 estimates are not verified. The uninsured relative figures are unsealed. The verdict does not assess the causal interpretation of the estimates or the policy conclusions drawn from them.
