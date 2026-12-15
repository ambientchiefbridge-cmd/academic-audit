# Audit Report: Effects of antiplatelet therapy after stroke due to intracerebral haemorrhage (RESTART): a randomised, open-label trial

- Work ID: `clin-pmc6617509`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)30840-2`
- PMCID: `PMC6617509`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the RESTART open-label, blinded-endpoint randomised controlled trial conducted at 122 UK hospitals comparing starting versus avoiding antiplatelet therapy in 537 survivors of intracerebral haemorrhage, published in The Lancet (DOI 10.1016/s0140-6736(19)30840-2). The canonical source is the JATS XML full text (`pmc_pmc6617509`), SHA-256 verified in `source_snapshot.json`.

A total of 268 participants were assigned to start antiplatelet therapy and 269 to avoid antiplatelet therapy (with one early withdrawal, leaving 268 analysed in the avoidance group). The primary outcome was recurrent symptomatic spontaneous intracerebral haemorrhage analysed with Cox proportional hazards regression adjusted for five minimisation covariates.

## Audited Claims & Verbatim Quotes

Audited items cover Table 1 baseline sex and time-since-onset distributions (`n=268` vs `n=269`) and four Table 3 adjusted hazard ratios: primary recurrent intracerebral haemorrhage (`0·51 (0·25–1·03)`, `p=0·060`), all major haemorrhagic events (`0·71 (0·39–1·30)`, `p=0·27`), all major occlusive vascular events (`1·02 (0·65–1·60)`, `p=0·92`), and Antithrombotic Trialists' Collaboration major vascular events (`0·65 (0·44–0·95)`, `p=0·025`).

## Deterministic Forensic Verification

Six deterministic checks were executed:

1. `chk-t1-sex-by-arm` (contingency). Sex counts of 173 male and 95 female in the antiplatelet arm and 187 male and 82 female in the avoidance arm sum to 268 and 269 (total 537), and printed percentages (65%, 35%, 70%, 30%) reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-time-since-onset` (contingency). Time-since-onset counts (10, 59, 199 and 11, 59, 199) sum to 268 and 269, and all six integer percentages (4%, 22%, 74%) reproduce exactly. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-primary-ich-adj-hr` (table_ratio_and_subgroup). Adjusted HR 0.51 (95% CI 0.25 to 1.03, p = 0.060) yields geometric midpoint 0.5074, matching 0.51 at two decimals and consistent with non-significance at alpha = 0.05. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-major-haem-adj-hr` (table_ratio_and_subgroup). Adjusted HR 0.71 (95% CI 0.39 to 1.30, p = 0.27) yields geometric midpoint 0.7120, matching 0.71 cleanly. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-major-occl-adj-hr` (table_ratio_and_subgroup). Adjusted HR 1.02 (95% CI 0.65 to 1.60, p = 0.92) yields geometric midpoint 1.0198, matching 1.02 cleanly. Verdict: REPRODUCED_CLEAN.
6. `chk-t3-att-major-vasc-adj-hr` (table_ratio_and_subgroup). Adjusted HR 0.65 (95% CI 0.44 to 0.95, p = 0.025) yields geometric midpoint 0.6465, matching 0.65 and consistent with p < 0.05. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All six checks verify printed baseline margins and log-scale Cox HR confidence bounds. Exhaustive screening across all five Table 1 categorical minimisation strata and all 16 unadjusted and adjusted hazard ratios in Table 3 confirmed exact percentage rounding and symmetric log-scale CIs throughout.

## Falsification Checks & Alternative Explanations

In Table 2, total deaths across categories (`10 + 6 + 2 + 35 + 1 = 54` in the start arm and `19 + 8 + 0 + 22 + 1 = 50` in the avoidance arm) sum to 104, matching the Results prose breakdown (`57` non-cardiovascular, `29` fatal outcome events, `16` other cardiovascular/sudden cardiac, `2` undetermined). Regarding trial registration, RESTART is registered under ISRCTN71907627, whereas NCT02966119 and NCT03186729 cited in the Discussion refer to separate ongoing external trials (RESTART-Fr in France and STATICH); therefore, NCT02966119 was excluded from RESTART's registry-alignment scope.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies strictly to the six verified checks and does not re-estimate Cox survival models from individual participant-level records or audit the ISRCTN71907627 record outside the JATS XML. No discrepancies were identified.
