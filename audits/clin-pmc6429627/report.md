# Audit Report: Efficacy and safety of statin therapy in older people: a meta-analysis of individual participant data from 28 randomised controlled trials

- Work ID: `clin-pmc6429627`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31942-1`
- PMCID: `PMC6429627`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is an individual participant data meta-analysis by the Cholesterol Treatment Trialists' (CTT) Collaboration published in The Lancet in 2019 (DOI `10.1016/s0140-6736(18)31942-1`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6429627`) with its SHA-256 hash recorded in `source_snapshot.json`.

The meta-analysis pools 28 randomised controlled trials comprising 186 854 participants: individual participant data from 22 statin-versus-control trials (n=134 537), summary data from one trial (n=12 705), and individual participant data from five intensive-versus-standard statin trials (n=39 612). Note that an unrelated ongoing trial (STAREE) is mentioned in the Discussion and is not a registration record for this meta-analysis. The JATS file contains one table (Table 1) and five figure captions; figure images were not digitized.

## Audited Claims & Verbatim Quotes

Five claims were extracted from Table 1 and the Abstract/Results for deterministic verification:

1. Sex counts by age group in Table 1 (`tbl1`): `Sex Male 125 783 (73%) 8476 (59%) Female 46 538 (27%) 6007 (41%)` under column headers `≤75 years (n=172 321)` and `>75 years (n=14 483)`.
2. History of vascular disease in Table 1 (`tbl1`): `History of vascular disease 96 088 (56%) 8034 (55%)`.
3. Overall major vascular events rate ratio: `21% (RR 0·79, 95% CI 0·77-0·81) proportional reduction in major vascular events per 1·0 mmol/L reduction in LDL cholesterol`.
4. Overall major coronary events rate ratio: `24% (RR 0·76, 95% CI 0·73-0·79) proportional reduction in major coronary events per 1·0 mmol/L reduction in LDL cholesterol`.
5. Overall vascular mortality rate ratio: `12% (RR 0·88, 95% CI 0·85-0·91) proportional reduction in vascular mortality per 1·0 mmol/L reduction in LDL cholesterol`.

## Deterministic Forensic Verification

All five deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-t1-sex-by-age` (contingency): Male plus female counts sum to `125 783 + 46 538 = 172 321` for participants aged 75 years or younger and `8476 + 6007 = 14 483` for those older than 75 years. The sum `186 804` plus the 50 excluded participants with missing age (49 from MEGA and one from A to Z) equals `186 854`. All four integer-rounded percentages (`73%`, `27%`, `59%`, `41%`) match exact divisions (`72.99%`, `27.01%`, `58.52%`, `41.48%`).
2. `chk-t1-vascular-history` (contingency): Vascular disease counts (`96 088` of `172 321` = `55.76%` and `8034` of `14 483` = `55.47%`) match the printed `56%` and `55%` at zero decimals.
3. `chk-rr-major-vascular-events` (table_ratio_and_subgroup): The geometric midpoint of `[0.77, 0.81]` is `0.7897`, matching the printed rate ratio `0.79`.
4. `chk-rr-major-coronary-events` (table_ratio_and_subgroup): The geometric midpoint of `[0.73, 0.79]` is `0.7594`, matching the printed rate ratio `0.76`.
5. `chk-rr-vascular-mortality` (table_ratio_and_subgroup): The geometric midpoint of `[0.85, 0.91]` is `0.8795`, matching the printed rate ratio `0.88`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every verified quantity rests directly on printed counts, denominators, or confidence interval bounds without parametric assumptions beyond the log-scale symmetry used in inverse-variance log-rank meta-analysis (`S/V ± 1.96 / sqrt(V)`), which the Statistical analysis section explicitly specifies. Rounding sensitivity on the two-decimal confidence bounds (`±0.005`) produces midpoint ranges within `±0.005` of the printed rate ratios in every case. Additional summary rate ratios in the Abstract and Results (`0.75 [0.73-0.78]`, `0.84 [0.80-0.89]`, `0.96 [0.92-1.01]`, and `0.91 [0.88-0.93]`) were also checked offline and sit within rounding bounds of their geometric midpoints.

## Falsification Checks & Alternative Explanations

In Table 1, spaces act as thousands separators (`172 321`, `125 783`) and middle dots act as decimal points (`61·6`). Reading `172 321` without Lancet typography normalization would Falsely break count sums; here both total columns and all binary/categorical rows in Table 1 reconcile to `172 321` and `14 483` after accounting for the 50 missing-age exclusions noted in the Table 1 footnote and Results text. Similarly, the six age-group counts reported in the Results (`39 242 + 31 434 + 37 764 + 36 567 + 27 314 + 14 483`) sum to `186 804`, leaving `50` participants for `186 854`.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the five audited checks on Table 1 baseline counts/percentages and the headline rate ratios and confidence intervals. It does not verify trial-level log-rank `(o - e)` statistics or subgroup estimates embedded inside Figures 1 to 5 or the supplementary appendix, because individual participant data and figure-embedded numerical tables were not part of the JATS source snapshot. The precheck reference lookup returned HTTP 429, so bibliography DOIs were not resolved externally.
