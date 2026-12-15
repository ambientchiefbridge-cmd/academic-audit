# Audit Report: Efficacy of the adjuvanted subunit protein COVID-19 vaccine, SCB-2019: a phase 2 and 3 multicentre, double-blind, randomised, placebo-controlled trial

- Work ID: `clin-pmc8776284`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)00055-1`
- PMCID: `PMC8776284`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the phase 2 and 3 SPECTRA trial of the SCB-2019 COVID-19 vaccine published in The Lancet (DOI `10.1016/s0140-6736(22)00055-1`), audited under the clinical-trials track. Canonical source anchors are the Europe PMC JATS full-text XML (`pmc_pmc8776284`) and ClinicalTrials.gov record `NCT04672395` (`ctgov_nct04672395`), with SHA-256 digests recorded in `source_snapshot.json`. At the August 10, 2021 interim efficacy cutoff, 30 174 participants were enrolled, 30 128 received at least one dose (15 064 SCB-2019, 15 064 placebo), and 12 355 baseline SARS-CoV-2-naive participants formed the per-protocol population (6251 SCB-2019, 6104 placebo).

## Audited Claims & Verbatim Quotes

Four claims were anchored verbatim in the canonical XML: (1) Table 1 safety-set sex counts and percentages, `"Sex Male 16 009 (53·1%) 7978 (53·0%) 8031 (53·3%)"`; (2) Table 1 per-protocol sex counts and percentages, `"3392 (54·3%) 3391 (55·6%) ... 2859 (45·7%) 2713 (44·4%)"`; (3) Table 2 adjudicated RT-PCR-confirmed case and sequencing counts, `"Total adjudicated cases 248 (100%) 63 (100%) 185 (100%) 207 (100%) 52 (100%) 155 (100%) Virus sequenced 213 (86%) 54 (86%) 159 (86%) 179 (86%) 45 (87%) 134 (86%)"`; and (4) registration reference `"NCT04672395"` in the Statistical analysis section.

## Deterministic Forensic Verification

1. `chk-t1-safety-sex` (`contingency`): Safety-set sex counts (`7978` male, `7086` female in SCB-2019; `8031` male, `7033` female in placebo) sum to `15 064` per arm and `30 128` total (`16 009` male, `14 119` female). All six one-decimal percentages (`53.1%`, `53.0%`, `53.3%`, `46.9%`, `47.0%`, `46.7%`) match exact rounding. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-pp-sex` (`contingency`): Per-protocol sex counts (`3392` male, `2859` female in SCB-2019; `3391` male, `2713` female in placebo) sum to `6251` and `6104` (total `12 355`), and all four percentages (`54.3%`, `55.6%`, `45.7%`, `44.4%`) reproduce exactly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-case-sequencing` (`contingency`): Per-protocol adjudicated cases (`52` SCB-2019, `155` placebo, `207` total) partition cleanly into sequenced (`45` and `134`, total `179`) and not yet sequenced (`7` and `21`, total `28`), with all rounded integer percentages (`87%`, `86%`, `86%`, `14%`) reproduced. Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct04672395` (`registry_diff`): Record `NCT04672395` was first submitted on 2020-12-16, 98 days before the 2021-03-24 study start date. Registered primary endpoints match the trial's coprimary reactogenicity and efficacy endpoints, and the interim enrolled count (`30 174`) aligns with final registry enrollment (`31 454`; ratio `0.9593`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exhaustive checking across all five columns of Table 1 (age groups, high-risk status, ethnicity, race, baseline SARS-CoV-2 serostatus, history of COVID-19, and country) confirmed zero percentage discrepancies across all 30 128 safety-set and 12 355 per-protocol participants. In Table 3, incidence rate ratios (`1 - IRR`) computed directly from printed case counts and follow-up person-years (`517.3` vs `506.1`) reproduce the printed vaccine efficacy point estimates (`67.2%` overall, `83.7%` moderate-to-severe, `78.7%` delta, `91.8%` gamma, `58.6%` mu) to one decimal place. Because the primary efficacy analysis used exact conditional binomial confidence intervals with group-sequential type-I error adjustment (`95.72%` and `97.86%` CIs), asymmetric log-scale CI checks were deliberately excluded in accordance with the Methods.

## Falsification Checks & Alternative Explanations

Sensitivity checks verified that Table 2 variant percentages (`73/169 = 43%`, `13/169 = 8%`, `60/169 = 36%` in full analysis set; `56/146 = 38%`, `10/146 = 7%`, `46/146 = 32%` in per-protocol) consistently use total identified variants (`169` and `146`) as their denominators rather than total adjudicated cases (`248` and `207`). The slight enrollment difference between the August 2021 cutoff (`30 174`) and final `NCT04672395` enrollment (`31 454`) is accounted for by continued enrollment in the ongoing phase 2/3 trial, including subsequent adolescent and booster cohorts listed on the registry.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the audited Table 1 and Table 2 counts and percentages, Table 3 person-year incidence rate verification, and `NCT04672395` registry alignment. Individual-level raw sequencing records, ePRO reactogenicity diary entries, and supplementary appendix files were outside the JATS XML source snapshot.
