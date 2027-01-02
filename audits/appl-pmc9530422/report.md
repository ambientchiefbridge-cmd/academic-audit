# Audit Report: Assessing the sustainability of the Systems Analysis and Improvement Approach to increase HIV testing in family planning clinics in Mombasa, Kenya: results of a cluster randomized trial.

- Work ID: `appl-pmc9530422`
- Track: `applied-econ`
- DOI: `10.1186/s13012-022-01242-3`
- PMCID: `PMC9530422`

## Target Work & Canonical Source Anchors

This is Stage 2 of a two-stage cluster-randomized trial in 24 family planning clinics in Mombasa County, Kenya (12 clinics receiving the Systems Analysis and Improvement Approach, SAIA, and 12 control clinics). Stage 2 ran from February 2020 to January 2021. Its outcomes are the proportion of new clients offered pre-test counseling and tested for HIV in the final quarter, compared between arms. The canonical source is the PubMed Central JATS XML `pmc_pmc9530422` (`jats_xml`), SHA-256 `451704cfc0fa92f294463dfda202dbf37027efa3169b6aba702fa8dc2866251c`. The trial registration record `ctgov_nct02994355` is in the source snapshot but was not used in any check.

The source prints one table, Table 1, which describes the five-step SAIA cycle. It contains no counts, percentages or statistics. Figures 1 to 5 were not read as data. The supplement is not printed in the source and was not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the Stage 2 rate ratios for pre-test counseling (PRR 3.64, 95% CI 2.68 to 4.94) and HIV testing (PRR 3.23, 95% CI 2.29 to 4.55); the subgroup ratios for private and public clinics; the percentages stated with their counts; the Stage 1 figures restated in the Introduction; and the difference-in-differences values.

One quotation used as a source locator reads: "prevalence rate ratio [PRR]: 1.27, 95% confidence interval [CI], 1.15–1.30" (Introduction). Its printed interval does not fit the printed ratio under a symmetric interval on the log scale.

## Deterministic Forensic Verification

Log-ratio midpoint checks were run on the eight printed rate ratios and intervals. Seven pass. One fails (chk-1): the Stage 1 counseling ratio of 1.27 with bounds 1.15 and 1.30. The kernel reports an implied log midpoint of 1.223, an asymmetry z of 1.21, and verdict RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. The rounding ranges do not overlap: the printed ratio lies between 1.265 and 1.275, while the largest log midpoint the rounded bounds allow is 1.228.

Rows run: 8 rate-ratio intervals. Passed: 7. Failed: 1. Sealed: all 8 (chk-1 as FINDING_CONFIRMED; chk-2 to chk-8 as REPRODUCED_CLEAN).

Percentages stated with counts were recomputed. Each reproduces at its printed decimals: 56/144 = 38.9% (printed 39%); 160/196 = 81.6%; 55/245 = 22.4%; 118/195 = 60.5%; 45/240 = 18.75% (printed 18.8%); 740/868 = 85.3% (printed 85%); 1036/1542 = 67.2% (printed 67%); 364/859 = 42.4% (printed 42%); 485/1521 = 31.9% (printed 32%); 3/2105 = 0.14%; 3/3127 = 0.10%. These are not sealed: each is a direct count ratio, and the rate-ratio checks carry the substance.

The crude rate ratios from the printed counts are 3.636 for counseling (printed 3.64), 3.227 for testing (printed 3.23), 1.269 for Stage 1 counseling (printed 1.27), and 1.329 for Stage 1 testing (printed 1.33). The two Stage 2 ratios agree with their counts, and both their interval midpoints are consistent.

The intervention-to-control gap in the denominators is consistent with the Methods. Testing denominators (195 and 240) are smaller than counseling denominators (196 and 245), as the Methods require.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed Stage 1 ratio 1.27 is reproduced from the printed counts (740/868 over 1036/1542 = 1.269). The printed bounds 1.15 and 1.30 cannot both be the limits of a symmetric log-scale interval centred on 1.27. The Poisson model interval derived from the printed event counts (standard error sqrt(1/740 + 1/1036) = 0.0481 on the log scale) is 1.15 to 1.39. The same formula gives the other three printed intervals built on printed counts exactly: 1.16 to 1.52, 2.68 to 4.94 and 2.29 to 4.55. The printed lower bound of 1.15 therefore fits, and the upper bound of 1.30 is the value that does not. A one-digit slip from 1.39 would explain it, but the paper does not confirm this. No rounding bound closes the gap: the printed ratio would have to be below 1.228 to fit the printed bounds.

For the Stage 2 ratios, the printed intervals equal the Poisson model intervals with no adjustment for clinics (counseling 2.68 to 4.94; testing 2.29 to 4.55, both derived from the printed event counts). The Methods name Poisson regression and do not mention clustered or robust standard errors, although clinics were the randomized units. This is a point about the choice of variance estimator. It is stated here as an observation, because no kernel check tests it and the clinic-level counts are not printed.

## Falsification Checks & Alternative Explanations

For chk-1, the kernel was rerun with the asymmetric-method switch set to true (verdict: REPRODUCED_CLEAN). That rerun clears the pair, but the paper names no exact, profile or bootstrap interval, so the switch is not set. The Stage 1 interval method is not stated in this paper; the Stage 1 results are attributed to an earlier report, which was not retrieved. A different variance estimator (for example, clinic-clustered) would still centre the interval on the estimate, so it cannot by itself produce these bounds. The ratio is reproduced from counts printed in the same paragraph, which rules out a different ratio definition.

Alternative explanations not ruled out by the paper: a percentile bootstrap or other asymmetric interval for Stage 1 would explain the printed bounds. The paper does not state one, so this is noted rather than assumed.

Unsealed items, with reasons:

- Stage 2 intervals (printed 2.68 to 4.94 and 2.29 to 4.55). They reproduce from the printed event counts under a Poisson model without clinic adjustment; no kernel check tests whether an adjustment was needed.
- Private and public subgroup counts. Not printed, so those ratios cannot be recomputed. Their intervals are consistent on the log scale.
- Difference-in-differences values (54.5 and 17 percentage points). Their arithmetic is consistent with the printed changes, but the quarterly counts are not printed.
- Figures 2 to 5. Read only as stated in the text; no values were taken from the plots.
- Supplement. Not printed and not retrieved.

## Limitations & Scope of Verdict

The verdict rests on one kernel failure in a Stage 1 ratio restated in the Introduction. It does not test the trial's randomization, the cluster analysis, the fidelity data, or the qualitative interviews. The Stage 2 results that the Abstract and Conclusions rely on pass the checks that can be run on printed values. The headline impact is recorded as does_not_affect_headline, because the flagged interval is restated from the earlier publication and is not used for the Stage 2 conclusions. Because the Stage 1 interval method is not printed in this paper, the finding is limited to the printed values.
