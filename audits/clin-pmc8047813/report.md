# Audit Report: The SANAD II study of the effectiveness and cost-effectiveness of valproate versus levetiracetam for newly diagnosed generalised and unclassifiable epilepsy: an open-label, non-inferiority, multicentre, phase 4, randomised controlled trial

- Work ID: `clin-pmc8047813`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00246-4`
- PMCID: `PMC8047813`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the SANAD II open-label, non-inferiority, phase 4 randomised controlled trial published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)00246-4`, PMCID `PMC8047813`, cited 261 times). The canonical source anchor is the JATS full-text XML (`pmc_pmc8047813`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial is registered at ISRCTN (`30294119`) and EudraCT (`2012-001884-64`).

Values in this section are printed unless labelled otherwise. Between April 30, 2013, and Aug 2, 2016, 520 participants were randomly assigned 1:1 to valproate (n=260) or levetiracetam (n=260). The safety analysis included 257 valproate and 258 levetiracetam participants who received at least one dose. The base-case health-economic analysis covered all 520 participants, partitioned into children aged younger than 16 years (n=312) and adults and adolescents aged 16 years or older (n=208). The JATS file contains three tables and three figures. No figure image or supplementary appendix file was read.

## Audited Claims & Verbatim Quotes

Five claims across the Abstract, Table 1, Table 3, and Results were audited against verbatim JATS locators stored in `proof.json`. In Table 3, the adults and adolescents (`n=208`) net health benefit row reads `"Net health benefit at £20 000 per QALY 1·407 (1·200 to 1·425) 1·456 (1·330 to 1·497) -0·090 (-0·208 to 0·018)"`, while the children (`n=312`) row prints `"1·407 (1·254 to 1·430)"` and the base-case (`n=520`) row prints `"1·385 (1·236 to 1·410)"`. In the Abstract, safety counts read `"Adverse reactions were reported by 96 (37%) participants randomly assigned to valproate and 107 (42%) participants randomly assigned to levetiracetam."` In Table 1, sex counts read `"Gender Male 167 (64%) 170 (65%) 337 (65%) Female 93 (36%) 90 (35%) 183 (35%)"`. Primary and secondary hazard ratios read `"HR 1·19 [95% CI 0·96-1·47]"` (12-month remission) and `"HR 1·43 [95% CI 1·06 to 1·92]"` (24-month remission).

## Deterministic Forensic Verification

Five deterministic checks were run: two confirmed arithmetic errors (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` and `CONTINGENCY_MARGIN_IMPOSSIBILITY`) and three returned `REPRODUCED_CLEAN`.

1. `chk-t3-nhb-subgroup-conservation` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`). Combining levetiracetam net health benefit across children (`n=312, mean=1.407`) and adults (`n=208, mean=1.407`) yields a weighted mean of `1.407` QALYs rather than the base-case `1.385` QALYs (gap `0.022`, vs max rounding gap `0.001`). Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-abs-lev-ar-pct` (`contingency`). Against safety `n=258`, `107/258 = 41.473%` (which rounds to `41%`, as printed in the Results text), disagreeing with the Abstract's `42%`. Even against randomised `n=260`, `107/260 = 41.154%` still rounds to `41%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-sex-by-arm` (`contingency`). Table 1 gender counts (`167 + 93 = 260`, `170 + 90 = 260`; column totals `337`, `183`; total `520`) and all four percentages (`64%, 36%, 65%, 35%`) reproduce exactly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-hr-12m-remission` (`table_ratio_and_subgroup`). For `HR 1.19 (0.96–1.47)`, the geometric midpoint is `1.1879`, matching `1.19`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-hr-24m-remission` (`table_ratio_and_subgroup`). For `HR 1.43 (1.06–1.92)`, the geometric midpoint is `1.4266`, matching `1.43`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 3, net health benefit at a £20 000 per QALY threshold is defined in the Methods as `QALYs - Costs / 20 000`. Every other Table 3 cell satisfies that identity to three decimals (`1.603 - 4350/20000 = 1.3855`, `1.637 - 4246/20000 = 1.4247`, `1.624 - 4336/20000 = 1.4072`, `1.626 - 4360/20000 = 1.4080`, `1.654 - 3957/20000 = 1.4562`). For adults aged 16 years or older on levetiracetam, `1.576 - 4316/20000` equals `1.3602` (`1.360`), not `1.407`. Substituting `1.360` yields an incremental difference `1.360 - 1.456 = -0.096` (close to the printed `-0.090`, whereas `1.407 - 1.456 = -0.049`) and a weighted mean `(312 * 1.407 + 208 * 1.360)/520 = 1.388` (within `0.003` of `1.385`). Thus `1.407` in the adult row is a copy-paste duplication from the children row above it.

## Falsification Checks & Alternative Explanations

Because Table 3 reports regression-adjusted estimates, slight differences between unweighted subgroup averages and base-case adjusted means are expected: for example, valproate net health benefit gives `(312 * 1.408 + 208 * 1.456)/520 = 1.4272` vs `1.425` (a `0.0022` shift) and levetiracetam QALYs give `1.6048` vs `1.603` (`0.0018`). However, regression adjustment cannot make two subgroup means both equal to `1.407` while their pooled base-case mean is `1.385`, nor can it alter the algebraic definition `QALYs - Cost/20 000 = 1.360` within the adult row itself.

A separate uncounted text-versus-table discrepancy was observed: Results prose prints base-case incremental QALYs as `-0.035 (-0.137 to 0.032)`, whereas Table 3 prints `-0.035 (-0.103 to 0.077)`.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies to the duplicated `1.407` cell in Table 3, the Abstract `107 (42%)` vs Results `107 (41%)` rounding mismatch, and the noted incremental QALY CI discrepancy between prose and Table 3. All primary and secondary clinical efficacy hazard ratios, Table 1 baseline counts, and the qualitative health-economic conclusion (valproate dominating levetiracetam) remain intact.
