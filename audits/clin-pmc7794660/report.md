# Audit Report: Immunogenicity and safety of fractional doses of yellow fever vaccines (YEFE)

- Work ID: `clin-pmc7794660`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)32520-4`
- PMCID: `PMC7794660`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited target is the randomised, double-blind, non-inferiority trial comparing one-fifth fractional doses against standard doses across all four WHO-prequalified yellow fever vaccines in Uganda and Kenya (DOI 10.1016/s0140-6736(20)32520-4). The canonical sources are the PubMed Central JATS XML (`pmc_pmc7794660`) and ClinicalTrials.gov record NCT02991495 (`ctgov_nct02991495`), recorded with SHA-256 hashes in `source_snapshot.json`.

The trial randomised 960 adults across eight groups (120 per arm), with 959 vaccinated participants in Table 2 and Table 4 (119 in Chumakov fractional dose) and 900 participants in the Day 28 per-protocol analysis. No figure image was read.

## Audited Claims & Verbatim Quotes

Four claims were verified against verbatim locators in `proof.json`:

1. Table 3 Sanofi Pasteur Day 365 GMT ratio (`tbl3`): fractional GMT 5088 (95% CI 3724 to 6950), standard GMT 4047 (2989 to 5479), printed ratio `-1.26 (-0.82 to 1.94)`.
2. Day 28 per-protocol proportion (`cesec100`): "included 900 (93.6%) of 960 randomly assigned participants."
3. Table 3 Institut Pasteur Dakar Day 28 GMT ratio (`tbl3`): fractional GMT 4279, standard GMT 2576, printed ratio `1.66 (1.04 to 2.65)`.
4. ClinicalTrials.gov registration (`cesec20`): NCT02991495.

## Deterministic Forensic Verification

1. `chk-t3-sanofi-d365-gmt-ratio` (table_ratio_and_subgroup): Both the point estimate (-1.26) and lower 95% CI bound (-0.82) are negative. Because geometric mean titres are strictly positive (5088 and 4047) and their ratio is computed by exponentiating the difference of log-transformed titres, a negative ratio or negative lower CI bound is mathematically impossible. Verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.
2. `chk-pp-900-of-960` (contingency): The printed numerator 900 matches both `960 - 49 - 11 = 900` and the sum of Day 28 Table 3 per-protocol sample sizes (`111+117+111+114+112+110+113+112 = 900`). Dividing 900 by 960 gives 93.75%, which rounds to 93.8% under both round-half-up and round-half-even rules, contradicting 93.6%. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t3-ipd-d28-gmt-ratio` (table_ratio_and_subgroup): The geometric midpoint of 1.04 and 2.65 is 1.6601, matching the printed 1.66 and the GMT quotient 4279/2576 = 1.6611. Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct02991495` (registry_diff): Submission on 2016-12-07 preceded the 2017-11-06 trial start by 334 days. The primary outcome (PRNT50 seroconversion at Day 28) matches. Registry enrollment of 1630 exceeds 900 analyzed adults, which is explained by substudies in 420 children and 250 HIV-positive adults disclosed in the Discussion. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Sanofi Pasteur Day 365, `5088 / 4047 = +1.2572` (+1.26 rounded to two decimals) and `sqrt(0.82 * 1.94) = +1.2613`. Adjacent Table 3 cells in the same row report negative seroconversion percentage differences (`-1.83 [-5.49 to 2.77]`), indicating that minus signs were carried onto the positive GMT ratio `+1.26 (0.82 to 1.94)` during table typesetting. For the per-protocol percentage, `900 / 960 = 93.75%` (93.8%) and `900 / 959 = 93.85%`; only `899 / 960 = 93.65%` would round to 93.6%, which conflicts with the stated counts (`960 - 49 - 11 = 900` and Table 3 arm totals summing to 900).

## Falsification Checks & Alternative Explanations

All 12 GMT ratios and all seroconversion percentages in Table 3, all `n (%)` counts in Table 2 and Table 4 (against the 959 vaccinated denominators), and prose ratios were checked. The remaining 11 GMT ratios in Table 3 are positive and match their log-scale CI midpoints within rounding tolerance. One minor denominator detail was checked: Table 2 and Table 4 list 119 participants in the Chumakov fractional arm (total 959 vaccinated) versus 120 randomised in Results paragraph 1 (total 960), consistent with one randomised participant not being vaccinated.

## Limitations & Scope of Verdict

The confirmed findings do not alter the trial's non-inferiority conclusions at Day 28 or the durability of seroconversion at Day 365. Supplementary appendix tables and pre-completion ClinicalTrials.gov history snapshots were not inspected. Crossref reference checks returned HTTP 429 during precheck.
