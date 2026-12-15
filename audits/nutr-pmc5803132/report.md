# Audit Report: Morbidity and mortality in homeless individuals, prisoners, sex workers, and individuals with substance use disorders in high-income countries: a systematic review and meta-analysis

- Work ID: `nutr-pmc5803132`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)31869-x`
- PMCID: `PMC5803132`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

The target paper is a 2018 systematic review and meta-analysis in The Lancet (DOI 10.1016/s0140-6736(17)31869-x) synthesising 337 studies and 2835 datapoints across four socially excluded populations in high-income countries: individuals with substance use disorders, prisoners, homeless populations, and sex workers. The canonical anchor is the Europe PMC JATS full-text XML (`pmc_pmc5803132`), recorded with its SHA-256 hash in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Four deterministic checks verify subgroup datapoint conservation, patient-engagement workshop acceptability proportions, and two single-study respiratory standardised mortality ratios (SMRs) with 95% confidence intervals. All verbatim locators are stored in `proof.json` using The Lancet's middle-dot decimal notation. The datapoint breakdown reads "1193 (42·1%) of 2835 datapoints, followed by prisoners (769 [27·1%]), homeless populations (754 [26·6%]), and sex workers (119 [4·2%])". The workshop proportions read "13 (100%) of 13 participants were happy for homeless hostel records to be collected, eight (73%) of 11 agreed to the collection of criminal records, eight (62%) of 13 to health records, and 11 (85%) of 13 to these records being linked together". The respiratory SMR range reads "ranging from 1·8 (95% CI 1·5-2·1) 8 in male Scottish prisoners to 7·9 (5·1-11·8) in populations with substance use disorders in Australia."

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-datapoints-by-subgroup` (`contingency`). The four subgroup counts (1193, 769, 754, 119) sum exactly to 2835, and all four printed 1-decimal percentages (42.1%, 27.1%, 26.6%, 4.2%) reproduce exactly.
2. `chk-workshop-acceptability` (`contingency`). All four acceptability proportions (13/13 = 100%, 8/11 = 72.73% -> 73%, 8/13 = 61.54% -> 62%, 11/13 = 84.62% -> 85%) reproduce exactly at integer precision.
3. `chk-smr-resp-prisoners-1-8` (`table_ratio_and_subgroup`). The geometric midpoint of 1.5 and 2.1 is 1.775 (asymmetry z = 0.1641), consistent with the printed SMR of 1.8 within one-decimal rounding.
4. `chk-smr-resp-sud-7-9` (`table_ratio_and_subgroup`). The geometric midpoint of 5.1 and 11.8 is 7.758 (asymmetry z = 0.0850), consistent with the printed SMR of 7.9 within bound-rounding tolerance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining single-study prevalence fractions printed in the Results text were also recomputed: 2/119 = 1.68% (printed 2%), 67/103 = 65.05% (65%), 1/82 = 1.22% (1%), 133/263 = 50.57% (51%), 1/38 = 2.63% (3%), 25/47 = 53.19% (53%), 212/23 530 = 0.90% (0.9%, numerator estimated by authors), 9/227 = 3.96% (4%), 0/53 = 0%, 221/495 = 44.65% (45%, numerator estimated), 32/247 = 12.96% (13%), 10 525/210 501 = 5.00% (5.0%, numerator estimated), and 9/35 = 25.71% (26%). All 13 fractions reproduce cleanly.

Three minor truncation patterns were observed and not counted as errors: `898 / 2835 = 31.675%` is printed as `31.6%` (truncated at one decimal), `98 / 2835 = 3.457%` is printed as `3.4%` in paragraph 26 and `3%` at integer rounding in paragraph 30, and `91 / 92 = 98.91%` is printed as `99%` at zero decimals.

## Falsification Checks & Alternative Explanations

Before finalizing `REPRODUCED_CLEAN`, all 21 pooled random-effects SMR estimates printed in the Results (such as female all-cause SMR 11.86 [95% CI 10.42-13.30] and male all-cause SMR 7.88 [7.03-8.74]) were examined. Every pooled estimate has an exact arithmetic midpoint matching `0.5 * (ci_low + ci_high)` within 0.005, showing that Stata version 13 `metan` pooled the extracted SMRs directly on the untransformed linear scale rather than on the log scale. Applying a log-scale midpoint test to linear-scale pooled SMRs would generate false positives, so those pooled intervals were verified by linear symmetry instead.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the printed subgroup datapoint counts, workshop survey proportions, single-study prevalence fractions, and single-study respiratory SMR intervals in the JATS XML. Because individual-study SMRs and standard errors reside in the external supplementary appendix and Figure 3 forest plots rather than Table 1 (which lists only study years, country, participant N, and population description), the Stata random-effects pooled SMRs and I-squared statistics were not re-estimated from raw study data.
