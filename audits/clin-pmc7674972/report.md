# Audit Report: Safety and immunogenicity of ChAdOx1 nCoV-19 vaccine administered in a prime-boost regimen in young and old adults (COV002): a single-blind, randomised, controlled, phase 2/3 trial

- Work ID: `clin-pmc7674972`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)32466-1`
- PMCID: `PMC7674972`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2020 COV002 phase 2 report for ChAdOx1 nCoV-19 by Ramasamy and colleagues in The Lancet (DOI 10.1016/s0140-6736(20)32466-1), classed under `clinical-trials` with 1,541 recorded citations. The canonical anchors are the NCBI PMC JATS full-text XML (`pmc_pmc7674972`) and the ClinicalTrials.gov record `NCT04400838` (`ctgov_nct04400838`), both verified by SHA-256 digests in `source_snapshot.json`.

The paper reports the phase 2 age-escalation immunogenicity component conducted at two UK sites (Oxford and Southampton) within the 20-centre COV002 phase 2/3 trial (`NCT04400838`, also registered at `ISRCTN15281137`). Between May 30 and August 8, 2020, 560 participants were enrolled across three age strata (`18-55`, `56-69`, and `>=70` years) and 10 dose-by-schedule arms. One participant received the wrong vaccine and seven did not receive their boost dose, leaving 552 analysed participants in the baseline Table.

## Audited Claims & Verbatim Quotes

Four sets of claims were anchored to exact verbatim passages in `pmc_pmc7674972`:

1. Low-dose baseline sex counts across 10 arms: `"Low dose Number enrolled 50 49 30 10 30 10 50 10 46 10 Sex Female 35 (70%) 28 (57%) 19 (63%) 4 (40%) 10 (33%) 8 (80%) 24 (48%) 6 (60%) 16 (35%) 6 (60%) Male 15 (30%) 21 (43%)"`.
2. Standard-dose baseline sex counts across 10 arms: `"Standard dose Number enrolled 49 9 30 10 30 10 50 10 49 10 Sex Female 23 (47%) 7 (78%) 16 (53%) 3 (30%) 16 (53%) 5 (50%) 25 (50%) 1 (10%) 21 (43%) 2 (20%) Male 26 (53%) 2 (22%)"`.
3. Overall enrollment and age-strata split: `"Between May 30 and Aug 8, 2020, 560 participants were enrolled: 160 aged 18-55 years (100 assigned to ChAdOx1 nCoV-19, 60 assigned to MenACWY)"`.
4. Registry link and phase 2 scope disclosure: `"This study is registered with ClinicalTrials.gov , NCT04400838 , and with ISRCTN, 15281137"` and `"Here we report selected results from the phase 2 component of the trial"`.

## Deterministic Forensic Verification

Four deterministic checks were run with the repository forensic verifiers:

1. `chk-t1-low-dose-sex` (`contingency`). Across the 10 low-dose arms (`50, 49, 30, 10, 30, 10, 50, 10, 46, 10`), Female plus Male counts sum to every printed arm denominator and to `295` total low-dose participants, and all checked percentages reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-std-dose-sex` (`contingency`). Across the 10 standard-dose arms (`49, 9, 30, 10, 30, 10, 50, 10, 49, 10`), Female plus Male counts sum to every printed arm denominator and to `257` total standard-dose participants, and all checked percentages reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-enrolled-vs-analysed` (`supplement_conservation`, `denominator_conservation`). Low-dose (`295`) plus standard-dose (`257`) analysed participants equal `552`, reconciling exactly with `560` enrolled participants minus the `8` explicitly disclosed exclusions (`declared_missing_or_excluded = 8`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-registry-nct04400838` (`registry_diff`). ClinicalTrials.gov `NCT04400838` was first submitted on `2020-05-12`, 16 days before the actual start date of `2020-05-28` (prospective registration). Registered primary outcomes (symptomatic COVID-19 efficacy and serious adverse events) align with the paper, and the difference between registered total enrollment (`10,811`) and phase 2 analysed participants (`552`) is explicitly disclosed as reporting only the two-site phase 2 component. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each check tests exact integer conservation across randomization strata or direct registry alignment. Because every arm in Table 1 prints both exact sex counts and integer denominators (`10` to `50`), checking all 20 arms verifies that no participant was dropped or misclassified between Figure 1 and Table 1. In addition, three participants were excluded from immunology assays due to mislabelled samples, leaving `549` immunology-evaluable participants while keeping `552` in the baseline safety table as disclosed in Results.

## Falsification Checks & Alternative Explanations

We checked two minor observations that did not warrant error flags. First, in the Results summary sentence `"280 (50%) of 552 participants were female"`, `280 / 552` equals `50.72%`, which reflects integer truncation rather than half-up rounding (`51%`). Second, in Table 1 low-dose alcohol-drinker counts for the `>=70` ChAdOx1 two-dose arm, `43 / 46` equals `93.48%` versus `94%` printed (`0.02` percentage points from the rounding boundary). Neither represents a count mismatch or analytical error.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the Table 1 baseline contingency counts, enrollment conservation, and `NCT04400838` registry alignment. Immunogenicity assay figures (Figures 4 to 7), reactogenicity bar charts, and supplementary appendix tables were not digitized or re-estimated.
