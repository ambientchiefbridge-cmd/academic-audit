# Audit Report: Effectiveness of a nurse-led intensive home-visitation programme for first-time teenage mothers (Building Blocks): a pragmatic randomised controlled trial

- Work ID: `clin-pmc4707160`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(15)00392-x`
- PMCID: `PMC4707160`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Building Blocks pragmatic, open-label, individually randomised controlled trial evaluating the Family Nurse Partnership (FNP) programme plus usual care versus usual care alone across 18 English partnerships, published in The Lancet (DOI 10.1016/s0140-6736(15)00392-x). The canonical source anchor is the PMC JATS XML full text (`pmc_pmc4707160`), whose SHA-256 hash is recorded in `source_snapshot.json`.

All numerical figures come from the JATS full text unless marked as derived. Between June 16, 2009, and July 28, 2010, 1645 nulliparous women aged 19 years or younger were recruited, 5 were excluded for non-eligibility, and 22 withdrew consent for data use, leaving 1618 mothers (808 FNP, 810 usual care) and 1510 babies (742 FNP, 768 usual care) in Tables 1 and 2. No figure image was inspected, and precheck reference lookup returned HTTP 429.

## Audited Claims & Verbatim Quotes

Five deterministic checks were executed on the three binary primary outcomes and adjusted odds ratios in Table 2 plus Table 1 baseline ethnic origin counts. Table 2 reports smoking in late pregnancy as "Women who smoked 304/547 (56%) 306/545 (56%) 610/1092 (56%) -0·6% (-7·3 to 6·2) 0·90 ‡ (0·64 to 1·28) 0·51", subsequent pregnancies within 24 months as "426/643 (66%) 427/646 (66%) 853/1289 (66%) 0·2% (-5·8 to 6·1) 1·01 ‡ (0·77 to 1·33) 0·92", and child emergency attendance or admission within 24 months as "587/725 (81%) 577/753 (77%) 1164/1478 (79%) 4·3% (0·2 to 8·5) 1·32 ‡ (0·99 to 1·76) 0·03". Table 1 ethnic origin counts read "White 711 (88%) 714 (88%) Mixed 47 (6%) 42 (5%) Asian 16 (2%) 11 (1%) Black 31 (4%) 40 (5%) Other 3 (<1%)".

## Deterministic Forensic Verification

Five forensic kernel checks were executed against `pmc_pmc4707160`.

1. `chk-t2-smoking-counts` (`contingency`). Late-pregnancy smoking counts are 304 of 547 (56%; derived 55.58%) in FNP and 306 of 545 (56%; derived 56.15%) in usual care, summing to 610 of 1092 (56%; derived 55.86%). Non-smoking counts (243 and 239; 44%) complete the denominators. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-emergency-counts` (`contingency`). Child emergency attendance or hospital admission counts are 587 of 725 (81%; derived 80.97%) in FNP and 577 of 753 (77%; derived 76.63%) in usual care, summing to 1164 of 1478 (79%; derived 78.76%). Non-event counts (138 and 176; 19% and 23%) match exactly. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-or-smoking` (`table_ratio_and_subgroup`). Adjusted OR for late-pregnancy smoking is 0.90 (97.5% CI 0.64 to 1.28, p = 0.51). The derived geometric midpoint is 0.905 (asymmetry z = 0.0365), consistent with 0.90 within rounding bounds, and derived Wald p at 97.5% CI calibration is 0.506 against printed p = 0.51. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-or-emergency` (`table_ratio_and_subgroup`). Adjusted OR for emergency attendance or admission is 1.32 (97.5% CI 0.99 to 1.76, p = 0.03). The derived geometric midpoint is 1.320 (asymmetry z = 0.0001), and derived Wald p using the 97.5% CI (Bonferroni alpha = 0.025 for four co-primary outcomes) is 0.0306 against printed p = 0.03, explaining why p = 0.03 is non-significant at the prespecified 2.5% threshold while the 97.5% CI includes 1.0. Verdict: REPRODUCED_CLEAN.
5. `chk-t1-ethnicity` (`contingency`). Table 1 ethnic origin counts sum to 808 (FNP) and 810 (usual care), and all printed percentages (88%, 6%, 2%, 4%; 88%, 5%, 1%, 5%) reproduce cleanly at 0 decimals. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every primary binary outcome count, percentage, unadjusted risk difference (-0.6%, 0.2%, 4.3%), and adjusted odds ratio with 97.5% CI (0.90, 1.01, 1.32) in Table 2 is internally consistent. Varying the Table 2 CI bounds by plus or minus 0.005 changes the derived geometric midpoint by less than 0.006 across all three odds ratios.

## Falsification Checks & Alternative Explanations

Because Table 2 uses 97.5% CIs rather than 95% CIs to control family-wise error across four primary outcomes (Methods state alpha = 0.025), evaluating `1.32 (0.99 to 1.76)` at `ci_level=0.975` is essential; naively assuming a 95% CI would misinterpret `p=0.03` relative to the lower bound of 0.99.

Two minor non-primary discrepancies were observed and recorded without changing the primary verdict: (a) in Table 1, two baseline rows round down at the 0.5 boundary (`174/808 = 21.535%` printed as `21%` under paid job, and `482/810 = 59.506%` printed as `59%` under gestation <16 weeks), yielding 99% category totals; and (b) in the final Results paragraph on serious adverse events, the prose prints "310 [38%] of 808 mother–child dyads in the usual care group vs 357 [44%] of 810 participants in the FNP group", reversing the arm denominators relative to Tables 1 and 2 (FNP n=808, usual care n=810).

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the Table 2 co-primary outcomes, risk differences, and 97.5% CI odds ratios plus Table 1 baseline ethnicity counts. It does not audit secondary outcomes in the supplementary appendix, the ISRCTN23019866 registry entry, or the economic evaluation models.
