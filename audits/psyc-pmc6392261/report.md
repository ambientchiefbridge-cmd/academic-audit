# Audit Report: Perceived ease of flavored e-cigarette use and e-cigarette use progression among youth never tobacco users.

- Work ID: `psyc-pmc6392261`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0212353`
- PMCID: `PMC6392261`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6392261` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6392261&retmode=xml` (SHA-256: `a1edef0b702856a314250f82d2389b15c8578d49dca6015309bda4089fd8e070`)

The paper is a one-year prospective analysis of 6,983 never-tobacco youth aged 12 to 17 from waves 1 and 2 of the PATH Study. The exposure is perceived ease of flavored relative to unflavored e-cigarettes at wave 1. The outcomes are wave 1 susceptibility, wave 2 initiation and wave 2 past-30-day use. Analyses use Stata 14.0 survey methods with wave 2 weights and balanced repeated replications with Fay adjustment. Missing data are handled by listwise deletion, with less than 5 percent missing per model. The PDF was not retrieved; all values come from the JATS full text.

## Audited Claims & Verbatim Quotes

The Results text gives four shares for the full sample: 21.2% easier, 43.1% about the same, 4.1% more difficult and 32.6% not knowing. Table 2 gives adjusted odds ratios (AOR) with 95% confidence intervals for each of three outcomes. The Results text repeats three of these AORs and their intervals (easier: 1.43, 1.32 and 1.25) and states p < 0.05 for the initiation and past-30-day rows.

Quote used for the past-30-day row: "3.4% 1.25 [1.10, 2.47] About the Same". Quote used for the don't-know initiation row: "5.9% 0.81 [0.64, 1.19] 1.4% 0.77 [0.47, 1.30]". The text sentence giving the past-30-day result reads "(AOR = 1.25, CI = 1.10, 2.47, p <0.05)" in the Results section.

## Deterministic Forensic Verification

Rows run: nine Table 2 odds ratios through the log-scale midpoint kernel (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`); the three text AORs were checked against the table values and matched. Odds-ratio rows sealed: two. Both sealed odds-ratio rows are FINDING_CONFIRMED. A third check covers a Table 1 percentage that lies above its own interval (sealed row 3).

Sealed row 1, past-30-day, easier: printed AOR 1.25, CI 1.10 to 2.47. The log-scale midpoint of the printed bounds is 1.648 (derived), and the rounding range of that midpoint is 1.643 to 1.654 (derived), which excludes 1.25. The kernel reports asymmetry z = 1.34. A Wald test that takes the printed estimate and a standard error from the interval width gives p = 0.28 (derived), while the text reports p < 0.05 for the same row. The printed interval itself excludes 1, which agrees with p < 0.05, so the conflict is between the estimate and the interval. The estimate and the interval therefore cannot both be the symmetric interval the Methods describe. Tier 2, headline impact unclear.

Sealed row 2, don't-know initiation: printed AOR 0.81, CI 0.64 to 1.19. The log-scale midpoint is 0.873 (derived), with rounding range 0.868 to 0.878 (derived). The kernel reports asymmetry z = 0.47. The interval includes 1 under any printed rounding, so the row is non-significant either way. Tier 3, does not affect the headline.

Sealed row 3, Table 1, no e-cigarette initiation, "Don't Know" column: printed 33.7% with 95% CI 31.0 to 33.6. The estimate is above its own upper limit. The gap of 0.1 is small: before rounding the estimate is at least 33.65 and the upper limit at most 33.65, so rounding could at most bring the two together, and an interval ending exactly at its estimate is not a usable 95% interval. The interval midpoint is 32.3 (derived), 1.4 points below the estimate. The four percentages of the row (20.5, 41.5, 4.3 and 33.7) sum to 100.0, which favors the estimate over the interval. This is a containment check with no standard error printed. Tier 3, does not affect the headline. Every other Table 1 percentage lies inside its interval.

Rows not sealed: the other seven Table 2 odds ratios pass the kernel. The initiation AOR for easier use, 1.32 with CI 1.12 to 1.67, gives a midpoint of 1.368 (derived) and kernel asymmetry z = 0.348, just under the kernel threshold of 0.35; it is listed here as a near-threshold row and not sealed. The harder-use past-30-day AOR, 0.59 with CI 0.07 to 4.32, is inside the kernel tolerance because its interval is very wide.

Table 1 gives weighted percentages and CIs but no counts, so no contingency or denominator check was possible on it. Each Table 1 row's four percentages sum to between 99.9 and 100.1, within rounding (checked by hand, not sealed).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the past-30-day row, a symmetric log-scale interval with the printed bounds would be centered at 1.65 (derived). If the printed point estimate of 1.25 is correct and p < 0.05 holds, the log-scale standard error can be at most ln(1.25)/1.96 = 0.114 (derived), so the upper bound could be at most about 1.56 (derived); with the printed lower bound of 1.10 it would be about 1.42 (derived). Either the point estimate or the bounds are not what the Methods describe. The Stata 14.0 survey Wald form is not disclosed as asymmetric, so no asymmetric method is assumed to explain the gap.

For the don't-know initiation row, an estimate of 0.81 would be centered if the upper bound were about 1.03 with the printed lower bound, or if the lower bound were about 0.55 with the printed upper bound (derived). The defect is small and does not change significance.

Rerun under a benign alternative: setting `asymmetric_method_disclosed` to true would clear both odds-ratio checks, but the paper names no asymmetric interval method, so that alternative is not applied. Degrees of freedom do not affect log-scale symmetry, so a different df assumption does not clear either check. For the Table 1 row, an upper limit above 33.7 would clear the check; the paper does not print one.

## Falsification Checks & Alternative Explanations

Rounding: both printed bounds carry two decimals, so the midpoint range was computed from the bounds plus or minus 0.005 each (derived). The past-30-day estimate lies outside that range, and so does the don't-know estimate.

Subgroup denominators: the overall distribution and the susceptibility outcome come from listwise deletion, so the subgroup shares and overall values may come from different bases.

Weighted overall values not sealed: the susceptibility outcome overall is 28.9%. Weighting the four subgroup susceptibility rates (41.0%, 29.8%, 20.2%, 24.1%) by the Results shares gives 30.2% (derived). This comparison is inconclusive because the paper discloses listwise deletion and prints no n for the overall value, so the subgroup n's cannot be assumed to add up to it. The same applies to the initiation value of 7.5% and the past-30-day value of 2.0%, where the weighted sums are 7.8% and 2.2% (derived). These are reported as unsealed, not as findings.

Overall shares not sealed: the four Results shares for the full sample, 21.2 + 43.1 + 4.1 + 32.6, sum to 101.0 (derived). A single partition of one sample should sum to 100 within rounding, so the gap of 1.0 is outside the 0.2 rounding bound. No kernel check in the repository tests a percentage-only partition without counts, so this is reported as unsealed rather than sealed as a finding.

Alternative explanations for the sealed rows: a typo in the printed estimate, a bound transposition, or a different interval method for one row. None is stated in the paper, so each remains a discrepancy as printed.

## Limitations & Scope of Verdict

The audit covers the JATS full text of the article, including Tables 1 and 2 and the Methods and Results passages. No supplement was present. Table 1 gives weighted percentages with no counts, so counts-based checks could not be run on it. The published PATH public-use file was not retrieved, so weights, sample counts and the missing-data pattern could not be checked directly. The verdict is limited to the two printed odds ratios, one Table 1 percentage, and their intervals. The weighted-mean and share-sum observations are reported but not sealed. The verdict does not address the validity of the study design, its measures, or the interpretation of the associations.
