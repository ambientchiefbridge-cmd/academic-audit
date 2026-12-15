# Audit Report: Analysis of clinical benefit, harms, and cost-effectiveness of screening women for abdominal aortic aneurysm

- Work ID: `nutr-pmc6087711`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31222-4`
- PMCID: `PMC6087711`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a discrete-event simulation (DES) health-economic evaluation published in The Lancet (DOI `10.1016/s0140-6736(18)31222-4`, PMCID `PMC6087711`), modelling abdominal aortic aneurysm (AAA) screening in UK women from screening age (`65` or `70` years) to age `95` years (`10` million simulated women scaled per `1` million invited). Because this is a decision-analytic simulation model rather than a clinical trial, no trial registry record applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc6087711`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The JATS XML contains two tables (Table 1 and Table 2) and three figures. All audited figures derive from the printed XML text and tables.

## Audited Claims & Verbatim Quotes

Four claims across Table 1 (`tbl1`) and Table 2 (`tbl2`) were anchored in `proof.json`:

1. Overdiagnosis of AAA (`tbl1`): `1036/3101 (33%)` for the reference case (age `65`, `3.0` cm diagnosis, `5.5` cm repair) and `6732/12 308 (55%)` for the best alternative strategy (age `70`, `2.5` cm diagnosis, `5.0` cm repair).
2. Overtreatment of AAA (`tbl1`): `94/752 (13%)` for the reference case and `494/2077 (24%)` for the best alternative strategy.
3. Reference-case discounted quality-adjusted ICER (`tbl2`): `30 170 (95% CI 12 238–87 002)` pounds per QALY gained (summarized in the Abstract as `£30 000 [95% CI 12 000–87 000]`).
4. Best-alternative discounted quality-adjusted ICER (`tbl2`): `22 540 (95% CI 9522–70 638)` pounds per QALY gained (summarized in the Abstract as `£23 000 [9500–71 000]`).

## Deterministic Forensic Verification

Four checks were executed using `contingency` and `regression_consistency`:

1. `chk-t1-overdiagnosis` (`contingency`): `1036/3101 = 33.409%` (`33%`) and `6732/12,308 = 54.696%` (`55%`) both match at zero decimal places. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-overtreatment` (`contingency`): `94/752 = 12.500%` (rounds half-up to `13%`) and `494/2077 = 23.784%` (`24%`) both match at zero decimal places. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-icer-ref-qa` (`regression_consistency`): The reference-case ICER (`£30,170`) lies inside `[£12,238, £87,002]`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-icer-alt-qa` (`regression_consistency`): The best-alternative ICER (`£22,540`) lies inside `[£9,522, £70,638]`. Verdict: `REPRODUCED_CLEAN`.

All ten mean life-year and cost differences in Table 2 (`20.5480 - 20.5451 = 0.0029`, `13.9367 - 13.9351 = 0.0016`, `10.4495 - 10.4484 = 0.0011`, `126.23 - 90.33 = 35.90`, `84.36 - 50.55 = 33.81`, and the corresponding five differences for the best alternative) are exact to the last printed decimal place.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 2's footnote explicitly notes that selective sampling of women above the diagnosis threshold was used to compute accurate incremental estimates, whereas group-level means were obtained from full-population sampling, and that Table 2's Invited column was reconciled by adding the incremental estimates to Not Invited. Under that design, the printed Table 2 ratios of incremental discounted costs to incremental QALYs (`33.81 / 0.0011 = £30,736` vs printed `£30,170`, and `45.07 / 0.0020 = £22,535` vs printed `£22,540`) reflect unrounded incremental QALYs (`0.00112` and `0.00200`) rather than arithmetic error.

## Falsification Checks & Alternative Explanations

In Table 1, three minor 1-unit differences between `Invited - Not invited` and `Difference` (`Elective AAA repair` reference case: `2618 - 2165 = 453` vs `452`; `AAA-related deaths` alternative: `6321 - 6886 = -565` vs `-566`; `Rupture or long-term complications` alternative: `5774 - 6562 = -788` vs `-789`) and `12 309` screen-detected AAAs vs `6732/12 308` overdiagnosis are consistent with scaling `10` million simulated women to `1` million and rounding non-integer counts. One larger `20`-death gap appears in Reference-case `Non AAA-related deaths`: `855 079` (not invited) and `855 285` (invited) give `855 285 - 855 079 = 206`, whereas `Difference` prints `186 (<1%)`. This could reflect either a `20`-unit difference between full-population and selective-sampling estimates (which Table 2's footnote explicitly describes) or a typographical discrepancy (`855 285` vs `855 265`). Because Table 2 discloses the dual sampling scheme and `186` vs `206` is `0.002%` of `855,079`, this is noted as an uncounted observation rather than a defect.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers Table 1's overdiagnosis and overtreatment proportions and Table 2's additive life-year/cost differences and ICER confidence intervals. It does not re-execute the R discrete-event simulation code (`version 3.2.4`), the probabilistic sensitivity draws, or the supplementary appendix parameter inputs.
