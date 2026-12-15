# Audit Report: The SANAD II study of the effectiveness and cost-effectiveness of levetiracetam, zonisamide, or lamotrigine for newly diagnosed focal epilepsy: an open-label, non-inferiority, multicentre, phase 4, randomised controlled trial

- Work ID: `clin-pmc8047799`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00247-6`
- PMCID: `PMC8047799`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the phase 4 SANAD II randomised controlled trial comparing lamotrigine (n=330), levetiracetam (n=332), and zonisamide (n=328; total N=990) in newly diagnosed focal epilepsy, published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)00247-6`, PMCID `PMC8047799`). The canonical source anchor in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc8047799`). The paper reports prospective registration with ISRCTN (30294119) and EudraCT (2012-001884-64); no ClinicalTrials.gov JSON record exists for this UK trial.

## Audited Claims & Verbatim Quotes

Five quantitative claims were extracted and verified against the JATS XML:

1. Per-protocol treatment failures before 12-month remission in Results (`.//sec[@id='cesec100']`): `"failures before achieving 12-month remission (ie, 78 [24%] participants in the lamotrigine group, 177 [35%] participants in the levetiracetam group, and 127 [39%] participants in the zonisamide group)"`.
2. Table 1 baseline sex distribution (`.//table-wrap[@id='tbl1']`): `"Gender Male 186 (56%) 190 (57%) 185 (56%) 561 (57%) Female 144 (44%) 142 (43%) 143 (44%) 429 (43%)"`.
3. Table 2 psychiatric adverse reactions in the safety population (`.//table-wrap[@id='tbl2']`): `"Lamotrigine (n=328) Levetiracetam (n=330) Zonisamide (n=324) Psychiatric disorders 58 147 103 43 (13%) 98 (30%) 73 (23%)"`.
4. Primary intention-to-treat non-inferiority hazard ratio for levetiracetam versus lamotrigine (`.//sec[@id='cesec100']`): `"1·18 [97·5% CI 0·95 to 1·47] unadjusted"`.
5. Primary intention-to-treat non-inferiority hazard ratio for zonisamide versus lamotrigine (`.//sec[@id='cesec100']`): `"HR (1·03 [0·83 to 1·28] unadjusted"`.

## Deterministic Forensic Verification

1. `chk-pp-failure-levetiracetam` (contingency): The Results text reports `177 [35%]` treatment failures before 12-month remission in the levetiracetam group. However, only 332 participants were randomly assigned to levetiracetam, and the per-protocol analysis excluded 15 participants with major protocol deviations and 16 later found not to have epilepsy across the trial, so the per-protocol levetiracetam denominator cannot exceed 332. At the upper bound `N=332`, `177 / 332 = 53.31%`, which conflicts with the printed `35%` by 18.31 percentage points. This check confirmed a percentage-to-count impossibility.
2. `chk-t1-gender` (contingency): Table 1 sex counts (`[186, 144]`, `[190, 142]`, `[185, 143]`) sum to the exact arm totals (`330, 332, 328`), column totals (`561, 429`), grand total (`990`), and zero-decimal percentages (`56%, 44%, 57%, 43%, 56%, 44%, 57%, 43%`).
3. `chk-t2-psychiatric` (contingency): Table 2 participant counts for psychiatric adverse reactions (`43/328 = 13.1%`, `98/330 = 29.7%`, `73/324 = 22.5%`) reproduce the printed percentages (`13%`, `30%`, `23%`).
4. `chk-hr-itt-lev-vs-lam` (table_ratio_and_subgroup): The geometric midpoint of the 97.5% CI bounds `[0.95, 1.47]` is `1.182`, matching the printed HR `1.18` within rounding.
5. `chk-hr-itt-zon-vs-lam` (table_ratio_and_subgroup): The geometric midpoint of `[0.83, 1.28]` is `1.031`, matching the printed HR `1.03` within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Results paragraph summarizing the competing-risks Fine and Gray per-protocol model, the other two arms align closely with their randomized denominators (`78 / 330 = 23.6%`, printed `24%`; `127 / 328 = 38.7%`, printed `39%`). For levetiracetam (`n=332`), achieving a rounded percentage of `35%` for a count of `177` requires an integer denominator between `499` (`177/499 = 35.47%`) and `513` (`177/513 = 34.50%`), at least 167 participants above the randomized arm size. Conversely, `117 / 332 = 35.24%` rounds to `35%` (and `112` to `116` out of a post-exclusion denominator near `320–328` also rounds to `35%`). Notably, the number `177` appears earlier in Results (`"177 (17·9%) of 990 participants were younger than 18 years"`). Thus, `177 [35%]` is consistent with a one-digit typographical error (`177` printed in place of `117`, or similar count near `115`).

## Falsification Checks & Alternative Explanations

We checked the Methods and Results for any larger pooled denominator or subgroup redefinition. The per-protocol analysis included fewer participants than the intention-to-treat cohort (`990` total across three arms minus `31` excluded), meaning any true per-protocol levetiracetam denominator satisfies `301 <= N_lev_PP <= 332`, making `177 / N_lev_PP >= 53.31%` strictly unavoidable. We also verified all event column sums in Table 2 (`251`, `328`, `351`) and Table 3 net health benefit identities (`QALYs - Costs/20000`), all of which matched exactly.

## Limitations & Scope of Verdict

This audit verified Table 1 sex counts, Table 2 psychiatric adverse reaction counts, the primary ITT hazard ratios, and the narrative per-protocol failure count. Individual-patient survival curves, appendix sensitivity tables, and raw health-economic simulation outputs were not available in the XML and were not re-executed. Because the discrepancy is confined to a single count-percentage mismatch in the narrative summary of competing-risk treatment failures (`177 [35%]`), the primary trial endpoints, safety tables, cost-effectiveness results, and clinical conclusions favoring lamotrigine remain unaffected.
