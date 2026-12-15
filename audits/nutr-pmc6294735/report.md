# Audit Report: Global patterns of mortality in international migrants: a systematic review and meta-analysis

- Work ID: `nutr-pmc6294735`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32781-8`
- PMCID: `PMC6294735`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2018 systematic review and meta-analysis of mortality in international migrants published in The Lancet (DOI 10.1016/s0140-6736(18)32781-8; PMCID PMC6294735). The canonical anchor is the NCBI PMC JATS full-text XML (`pmc_pmc6294735`), whose SHA-256 hash is recorded in `source_snapshot.json`. No ClinicalTrials.gov identifier is associated with this review; the study was registered with PROSPERO (CRD42017073608).

All values examined in this report come from the JATS XML abstract, Methods, Results, and summary table. The paper reports 12 480 records identified, 2743 duplicates removed, 424 full-text articles assessed (eight unlocated), 106 eligible studies yielding 6283 datapoints, and 96 unique studies contributing 5464 mortality estimates across more than 15.2 million migrants after removing duplicates. No figure image was digitized, and the supplementary appendix PDF was not retrieved into the snapshot.

## Audited Claims & Verbatim Quotes

Six printed quantitative claims were selected for deterministic verification: the breakdown of the 5464 mortality estimates by destination country income group, the breakdown by migrant subgroup, and four pooled standardised mortality ratios (SMRs) with 95% confidence intervals (all-cause, male, refugee, and asylum seeker). Verbatim quotes and XPath locators are recorded in `proof.json`.

In the Results (`cesec60`), the income-group breakdown reads "Of 5464 mortality estimates, 5327 (97%) estimates were from high-income countries, 115 (2%) were from middle-income countries," with the remaining 22 (<1%) from low-income countries. The subgroup breakdown reads "110 estimates for refugees, 144 estimates for asylum seekers, and six estimates for labour migrants. Migrant subgroup could not be determined for 5204 mortality estimates". The all-cause SMR reads "0·70 [95% CI 0·65-0·76]" in both the Abstract and Results, male SMR reads "0·72 [0·63-0·81]", refugee SMR reads "0·50 [0·46-0·54]", and asylum seeker SMR reads "1·05 [0·89-1·24]".

## Deterministic Forensic Verification

Six deterministic checks were executed against the JATS XML:

1. `chk-estimates-by-income` (contingency). The counts 5327, 115, and 22 sum to 5464, matching the stated total of 5464 mortality estimates. The derived shares are 97.49% and 2.10%, matching the printed 97% and 2% at zero decimals, while 22/5464 is 0.40% (<1%). Verdict: REPRODUCED_CLEAN.
2. `chk-estimates-by-subgroup` (contingency). The subgroup counts 110, 144, 6, and 5204 sum to 5464 with zero remainder. Verdict: REPRODUCED_CLEAN.
3. `chk-smr-all-cause` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of 0.65 and 0.76 is 0.7029 (derived), consistent with the printed 0.70 within two-decimal rounding. Verdict: REPRODUCED_CLEAN.
4. `chk-smr-male` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of 0.63 and 0.81 is 0.7144 (derived). Allowing half-unit rounding on the printed bounds gives a feasible midpoint interval of 0.709 to 0.719, which overlaps the printed 0.72 interval (0.715 to 0.725). Verdict: REPRODUCED_CLEAN.
5. `chk-smr-refugees` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of 0.46 and 0.54 is 0.4984 (derived), inside the printed 0.50 rounding interval (0.495 to 0.505). Verdict: REPRODUCED_CLEAN.
6. `chk-smr-asylum-seekers` (table_ratio_and_subgroup, `log_ratio_ci_midpoint`). The geometric midpoint of 0.89 and 1.24 is 1.0505 (derived), matching 1.05. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each checked ratio uses log-scale midpoint symmetry, consistent with random-effects pooling on log-transformed SMRs in `metafor`. Additional SMRs reported in the Abstract and Results—female migrants (0.75 [0.67-0.84], geometric midpoint 0.750), infectious diseases (2.4 [1.8-3.2], midpoint 2.400), external causes (1.3 [1.1-1.5], midpoint 1.285), undetermined intent (8.8 [5.5-14.1], midpoint 8.806), assault (2.7 [1.9-3.7], midpoint 2.651), viral hepatitis (2.9 [1.6-5.1], midpoint 2.857), tuberculosis (6.0 [3.0-11.7], midpoint 5.925), and HIV (3.6 [1.4-9.7], midpoint 3.685)—all satisfy bound-rounding overlap with their printed point estimates.

For sensitivity to rounding, the male all-cause SMR sits near the upper edge of its bound-rounding midpoint range (0.7144 derived vs 0.715 lower bound of 0.72), a 0.0006 difference attributable to rounding both bounds and the pooled estimate independently to two decimals.

## Falsification Checks & Alternative Explanations

We checked alternative explanations for the non-integral UN DESA population breakdown cited in the Results (165 million plus 81 million plus 11 million equals 257 million against 258 million total); this 1 million gap is consistent with integer-million rounding of each component. In the main Table, Newcastle-Ottawa Scale percentage scores (63%, 88%, 100%) correspond to 5/8, 7/8, and 8/8 items rounded to zero decimals. No retrospective clinical trial registration check applies because this is a PROSPERO-registered systematic review and meta-analysis, not a randomized trial. Automated precheck reference screening returned HTTP 429 from external endpoints, so reference retraction status was not externally queried beyond local XML checks.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is restricted to the internal arithmetic consistency of the printed mortality estimate counts, percentages, and pooled SMR confidence intervals in the main JATS XML text. Because individual study-level SMRs and standard errors for the 5464 datapoints reside in the supplementary appendix and forest-plot figures rather than XML tables, full DerSimonian-Laird or REML meta-analysis recalculation was not performed. Within the verified scope, all checked values reproduce cleanly without discrepancy.
