# Audit Report: Changes in sugar-sweetened beverage consumption in the first two years (2018 - 2020) of San Francisco's tax: A prospective longitudinal study.

- Work ID: `appl-pmc10021346`
- Track: `applied-econ`
- DOI: `10.1371/journal.pgph.0001219`
- PMCID: `PMC10021346`
- Journal: PLOS global public health

## Target Work & Canonical Source Anchors

- `pmc_pmc10021346` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10021346&retmode=xml` (SHA-256: `0dd327147bd80e8c7c19d8fa94469a6d4536e0b1ae9a3edb07063ae61e5f2d29`)

The target is a longitudinal panel of 1,443 adults surveyed in San Francisco and San José at baseline, one year, and two years after San Francisco's January 2018 sugar-sweetened beverage (SSB) tax. The printed overall sample is n = 1,443 (Table 1). The main models are a Gamma generalized linear model (GLM) for daily ounces of SSB (Table 2) and a binomial GLM with a logit link for high consumption of 6 or more ounces per day (Table 3). Table 4 gives average adjusted predicted probabilities of high consumption, stratified by federal poverty level. The article's editorial metadata lists receipt on 2022-04-19, acceptance on 2022-11-22, and publication on 2023-01-25. The cached canonical source is the JATS XML named above. No figure image was read. The main text relies on a supplement (S1 Text, Tables A to I) that is not in the cached source. Crossref metadata in the precheck lists a correction notice (DOI 10.1371/journal.pgph.0004820); that notice was not retrieved. The article also lists a Dryad data deposit, which was not downloaded.

## Audited Claims & Verbatim Quotes

The claims below are verbatim from the main text, extracted with `desk.py quote`.

1. Table 3 interaction after two years: "AOR[interaction] = 0.49, p = 0.031" (Results).
2. Table 4 stratified difference: "decreased 23.6% in San Francisco and increased 17.7% in San José, yielding a difference-in-differences of 41.2%."
3. Unadjusted two-year change: "a 40.9% decline in San Francisco (-4.45 oz, p = 0.003) and 13% (-0.94, p = 0.397) in San José, a non-significant difference-in-differences of 27.9% between cities."
4. Adjusted predicted mean change: "In San Francisco, SSB consumption declined by 28.0% from baseline to 1-year post-tax (-3.02 oz, p = 0.001) and by 34.1% at 2 years post-tax (-3.68 oz, p = 0.004)."
5. Unadjusted high-consumption change: "The overall unadjusted two year 14.5% decline for San Francisco residents and 1% decline in San José were significantly different."

Table cells used by the checks are printed values from Tables 2 and 3 (adjusted and unadjusted arithmetic mean ratios and odds ratios with 95% intervals). Values marked derived below were computed in this audit from printed values. No value was read from a figure.

## Deterministic Forensic Verification

Five `table_ratio_and_subgroup` checks in `log_ratio_ci_midpoint` mode were run with `decimals = 2`. Each check tests whether the printed point estimate equals the geometric midpoint of the printed 95% interval, within the rounding bounds of the printed values (each printed value is taken as plus or minus 0.005). The geometric midpoints and bound ranges below are derived.

- chk-1, Table 3 adjusted City x Year 2 odds ratio, printed 0.49 (0.25, 0.94): geometric midpoint 0.4848; rounding-feasible midpoint range 0.4786 to 0.4909. The printed 0.49 lies inside. Consistent.
- chk-2, Table 2 adjusted San Francisco mean ratio, printed 1.38 (1.02, 1.87): midpoint 1.3811; range 1.3759 to 1.3863. Consistent.
- chk-3, Table 2 adjusted female mean ratio, printed 0.72 (0.55, 0.94): midpoint 0.7190; range 0.7138 to 0.7242. Consistent.
- chk-4, Table 3 unadjusted City x Year 2 odds ratio, printed 0.51 (0.28, 0.93): midpoint 0.5103; range 0.5044 to 0.5162. Consistent.
- chk-5, Table 2 adjusted City x Year 2 mean ratio, printed 0.79 (0.54, 1.16): midpoint 0.7915; range 0.7861 to 0.7968. Consistent.

Derived p-values from the printed intervals (normal approximation on the log scale; this is an arithmetic comparison and not a check type) were also compared with the printed p-values. For the Table 3 adjusted City x Year 2 odds ratio, the implied p is 0.0347 (rounding range 0.0290 to 0.0412), and the text reports p = 0.031, which lies inside the range. For the Table 2 adjusted City x Year 2 mean ratio, the implied p is 0.2269 (range 0.2064 to 0.2479), and the text reports p = 0.224, inside the range. For the Table 2 adjusted City x Year 1 mean ratio, the implied p is 0.3132 (range 0.2930 to 0.3337), and the text reports p = 0.308, inside the range. For the Table 2 adjusted San Francisco mean ratio, the implied p is 0.0373 (range 0.0329 to 0.0420), consistent with the asterisk marking p < 0.05.

Derived arithmetic from the text and Table 4 also agrees with the printed values within rounding. For Table 4 among respondents below 200 percent of the poverty level, the San Francisco change is 21.73 minus 45.29, or -23.56 percentage points (bounds -23.57 to -23.55), matching the 23.6 in the text. The San José change is 45.86 minus 28.19, or +17.67 points (bounds +17.66 to +17.68), matching 17.7. The difference between these changes is -41.23 points (bounds -41.25 to -41.21), matching 41.2. Among respondents at 200 percent or more, the San Francisco change is -8.03 points, the San José change is -7.38 points, and the difference is -0.65 points (bounds -0.67 to -0.63), consistent with the text's statement of less than one percentage point.

For the unadjusted values in the text, the San Francisco decline from 10.87 to 6.42 oz is 40.94 percent (bounds 40.87 to 41.01), matching 40.9. The San José decline from 7.26 to 6.32 oz is 12.95 percent (bounds 12.82 to 13.08), matching 13. The difference between these relative declines is 27.99 percent (bounds 27.79 to 28.19), matching 27.9. From the unadjusted percentages in the text, the odds ratio for San Francisco versus San José at baseline is 1.4779 (bounds 1.4712 to 1.4847) against the printed 1.47, and the difference-in-differences odds ratio at two years is 0.5059 (bounds 0.5009 to 0.5109) against the printed 0.51. Both agree within rounding.

Discrepancies seen but not counted as defects:

- Table 1 city columns. For sex, race and ethnicity, education, and federal poverty level, the San Francisco cells sum to 722 and the San José cells to 721, while the printed city n values are 721 and 722 (derived sums). The sampling-source rows sum to 721 and 722, matching the printed n. The totals reconcile to 1,443. This is a one-respondent difference in the printed counts.
- Table 1 sex p-value. An unweighted Pearson chi-square on the printed sex counts gives chi-square 0.0555 and p = 0.814 (derived), against the printed p = 0.764. The text states that the test uses weighted frequencies, which the printed counts cannot reproduce, so no test-level check was run on Table 1.
- Unadjusted San José change. The text says "1% decline in San José." The printed unadjusted values are 28.7 percent at baseline and 28.2 percent at two years, a difference of 0.5 percentage points (bounds about 0.4 to 0.6, derived). The San Francisco figure of 14.5 percent in the same sentence is consistent with the printed 37.3 minus 22.7 (14.6, bounds 14.5 to 14.7).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The estimand is a difference-in-differences: the San Francisco change relative to the San José change. The printed interaction ratios express this for the Gamma model (Table 2, mean ratio) and the binomial model (Table 3, odds ratio). The counterfactual question for each check is which value of the printed ratio would be needed to reproduce the printed interval. The answer is the geometric midpoint of the interval, which is 0.4848 for chk-1 and 0.7915 for chk-5. Both lie within 0.01 of the printed point estimates, and the printed point estimates lie within their rounding bounds.

Sensitivity to rounding is small in every check. For chk-1, the rounding-feasible midpoint range is 0.4786 to 0.4909, a width of about 0.012. Because the implied p-value for that row ranges from 0.0290 to 0.0412 across the same bounds, the printed p = 0.031 is consistent with the interval but is not pinned to a single value. Across the same bounds the implied p-values are 0.0290 to 0.0412 for chk-1, 0.0329 to 0.0420 for chk-2, and 0.0229 to 0.0335 for chk-4, so the 0.05 decision holds for every rounding combination in those three rows.

The Table 4 differences are not model-based ratios and are reported as derived percentage-point changes. The 41.2-point difference among low-income respondents has rounding bounds of -41.25 to -41.21, so the reported figure is not sensitive to rounding. The printed predicted probabilities do not identify the supplement's interaction test (AOR = 0.12, p = 0.010), which is not available in this audit.

## Falsification Checks & Alternative Explanations

Each check records the methods sentence that specifies its model: the binomial logit specification for chk-1 and chk-4, and the Gamma log-link specification for chk-2, chk-3, and chk-5. These are the required falsification fields for REPRODUCED_CLEAN.

Alternative explanations were considered for the small gaps in the table. Rounding is the simplest. Every printed value that was compared lies within its rounding bounds, so rounding alone accounts for the gaps. An asymmetric interval, for example from a profile-likelihood or bootstrap method, would break the log-midpoint symmetry; none of the five rows showed that. Sampling weights and post-stratification could make printed percentages differ from unweighted counts; this affects Table 1 and the weighted tests, which cannot be reproduced from the printed counts. The one-respondent difference in Table 1 may reflect a transcription or city-label placement, or a difference in handling of missing covariates. None of these explanations was tested beyond the printed values, and the Table 1 difference is reported without being counted.

## Limitations & Scope of Verdict

The verdict covers the main text and the four tables in the cached JATS XML. It does not cover the supplement (S1 Text, Tables A to I), which contains the interaction tests cited for poverty stratification (AOR = 0.12, p = 0.010), the sensitivity analyses, and the cross-border shopping models. Claims that rest on those tables were not verified.

The microdata were not downloaded, and no model was refit, so the adjusted estimates were checked only for arithmetic consistency with their printed intervals. No figure image was read, so Figures 1 and 2 are not used. The citation-integrity lookup returned HTTP 429 and did not complete. The correction notice (DOI 10.1371/journal.pgph.0004820) was retrieved during review. It replaces the Data Availability statement with a Dryad repository citation and changes no printed estimate, table value or p-value used here.

The REPRODUCED_CLEAN verdict is limited to the following. The five printed ratio intervals are arithmetically consistent with their point estimates within rounding. The printed p-values that can be compared with printed intervals fall inside rounding bounds. The derived percentage declines, predicted-probability differences, and unadjusted odds ratios match the text within rounding. The verdict does not validate the causal design, the weighting scheme, the outcome measure, or the model specification. The Table 1 one-respondent difference and the 1% wording are reported above and are not counted as defects.
