# Audit Report: Progressive exercise compared with best practice advice, with or without corticosteroid injection, for the treatment of patients with rotator cuff disorders (GRASP): a multicentre, pragmatic, 2 × 2 factorial, randomised controlled trial

- Work ID: `clin-pmc8343092`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00846-1`
- PMCID: `PMC8343092`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GRASP multicentre 2 x 2 factorial randomised controlled trial comparing progressive exercise versus best practice advice, with or without subacromial corticosteroid injection, across 708 patients with rotator cuff disorders in 20 UK NHS trusts, published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)00846-1`, PMCID `PMC8343092`). The canonical source anchor in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc8343092`). The trial was registered with ISRCTN (`ISRCTN16539266`) and EudraCT (`2016-002991-28`); no ClinicalTrials.gov JSON record exists.

## Audited Claims & Verbatim Quotes

Five quantitative claims covering treatment adherence, baseline randomisation, and the primary Shoulder Pain and Disability Index (SPADI) outcome were anchored to exact spans in the JATS XML:

1. Table 1 corticosteroid injection adherence (`.//table-wrap[@id='tbl1']`): `"Injection received .. 168 (94%) .. 171 (94%) Injection not received .. 10 (6%) .. 11 (6%)"`.
2. Table 2 baseline sex counts across the four factorial arms (`.//table-wrap[@id='tbl2']`): `"Sex * Male 87 (50%) 89 (50%) 90 (52%) 93 (51%) Female 87 (50%) 89 (50%) 84 (48%) 89 (49%)"`.
3. Table 2 continuous baseline characteristics (`.//table-wrap[@id='tbl2']`): `"Age, years 55·9 (13·1) 56·5 (12·4) 54·6 (13·7) 54·8 (13·2)"`.
4. Table 3 primary SPADI outcome at 8 weeks for best practice advice versus progressive exercise (`.//table-wrap[@id='tbl3']`): `"36·96 (1·32); n=297 38·7 (22·9); n=326 39·50 (1·26); n=316 2·54 (-2·16 to 7·23) 0·16"`.
5. Table 3 primary SPADI outcome over 12 months for best practice advice versus progressive exercise (`.//table-wrap[@id='tbl3']`): `"29·41 (1·08); n=339 28·1 (24·2); n=343 28·75 (1·03); n=343 -0·66 (-4·52 to 3·20) 0·66"`.

## Deterministic Forensic Verification

All five deterministic checks returned clean results:

1. `chk-t1-injection-received` (contingency): Injection adherence counts sum exactly to `178` (`168 + 10`) and `182` (`171 + 11`; `360` total) and reproduce `94%` and `6%`.
2. `chk-t2-sex` (contingency): Baseline sex counts sum exactly to the four arm sizes (`174, 178, 174, 182`; `708` total) and reproduce all printed percentages at zero decimals.
3. `chk-baseline-carlisle` (baseline_carlisle): Across six continuous baseline variables comparing best practice advice (`n=174`) and injection plus best practice advice (`n=178`), the correlation-adjusted Stouffer statistic is `Z = -0.031` (`p = 0.976`), confirming balanced randomisation.
4. `chk-t3-spadi-8w-pe` (regression_consistency): The 8-week SPADI adjusted mean difference (`2.54`) equals the exact difference of adjusted group means (`39.50 - 36.96 = 2.54`) and lies at the exact midpoint (`2.535`) of its `99% CI (-2.16 to 7.23)`.
5. `chk-t3-spadi-over12m-pe` (regression_consistency): The over-12-month SPADI adjusted mean difference (`-0.66`) equals the difference of adjusted group means (`28.75 - 29.41 = -0.66`) and lies at the exact midpoint (`-0.660`) of its `99% CI (-4.52 to 3.20)`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all rows of Table 3 (primary SPADI outcome), the adjusted group means (`Adjusted mean (SE)`), between-group adjusted differences, and 99% CIs reconcile exactly. Furthermore, in Table 3 and Table 4 for the injection versus no-injection comparison, `SPADI overall` equals the average of `SPADI pain` and `SPADI function` within `0.02–0.30` points across every timepoint.

## Falsification Checks & Alternative Explanations

Inspection of Table 4 (`Adjusted mean differences for secondary outcomes`, `.//table-wrap[@id='tbl4']`) revealed two typesetting or column-copy discrepancies that lie outside the deterministic kernel checks above and are recorded transparently here:

1. In `SPADI pain subscale score`, the `Best practice advice` column prints `49·9 (1·4); n=300` (8 weeks), `32·0 (1·4); n=289` (6 months), `25·8 (1·4); n=290` (12 months), and `36·0 (1·3); n=339` (over 12 months), which is an exact duplicate of the `No injection` column (note that `n=300, 289, 290` match `No injection` rather than `Best practice advice`'s `n=298, 288, 288` in `SPADI function`). Meanwhile, the `Progressive exercise` column prints `25·9 (1·3); n=316`, `20·6 (1·3); n=307`, and `39·5 (1·3); n=307`, which match the Table 3 overall SPADI adjusted means (`25·87`, `20·57`, `39·50`) rotated across timepoints (6 months, 12 months, 8 weeks). As a result, `25·9 - 49·9 = -24·0` conflicts with the printed adjusted difference `2·12 (−1·94 to 6·17)`. The between-group differences (`2·12`, `−3·06`, `−4·01`, `−1·61`) appear consistent with the uncorrupted model, as averaging them with `SPADI function` differences approximates the Table 3 overall SPADI differences.
2. In `Fear-avoidance belief questionnaire (physical activity)` (`Over 12 months`), the `No injection` and `Injection` cells print `8·22 (0·10); n=316` and `8·41 (0·10); n=340`, which duplicate the `Global impression of treatment` (`Over 12 months`) cells (`8·22 (0·10); n=317` and `8·41 (0·10); n=347`) and yield a raw difference of `0·19` with narrow SEs (`0·10`) against the printed difference `0·02 (−0·74 to 0·77)`.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies strictly to the five verified checks on Table 1, Table 2, and Table 3 (primary SPADI outcome). Minor formatting artifacts in Table 1 (`1 (<%)` missing the `1`), Table 2 (`Height, m` SD rounded to `0·0`), and Table 4 header (`Adjusted mean (SD)` instead of `(SE)`) were also noted. The Table 4 secondary-outcome cell-copy discrepancies do not affect the primary SPADI findings in Table 3 or the trial's clinical and cost-effectiveness conclusions.
