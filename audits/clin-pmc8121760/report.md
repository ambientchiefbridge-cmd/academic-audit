# Audit Report: Efficacy of a low-dose candidate malaria vaccine, R21 in adjuvant Matrix-M, with seasonal administration to children in Burkina Faso: a randomised controlled trial

- Work ID: `clin-pmc8121760`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00943-0`
- PMCID: `PMC8121760`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a phase 2b double-blind randomized controlled trial of the R21/Matrix-M malaria vaccine in 450 children aged 5-17 months in Nanoro, Burkina Faso, published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)00943-0`, PMCID `PMC8121760`, OpenAlex `W3158225750`, cited 553 times in the catalog). Canonical source anchors are the JATS XML full text (`pmc_pmc8121760`, SHA-256 `e1fef5dc016b7ee31f10a26427b9dcce7895929f669c9dafc622571b98dd6ae7`) and ClinicalTrials.gov record `NCT03896724` (`ctgov_nct03896724`, SHA-256 `19f172ffe12e682f2fd76def8756f4c21e2586f355a37e7e69f2f01775c1aee9`). A second identifier (`NCT03143218`) is cited in the Discussion only as an external RTS,S/AS01 trial.

## Audited Claims & Verbatim Quotes

Five claims were anchored and audited: (1) Table 1 primary case-definition clinical malaria at 6 months (`43/146 (30%)` in Group 1, `38/146 (26%)` in Group 2, `105/147 (71%)` in Group 3); (2) Table 1 Groups 1 and 2 combined primary clinical malaria at 12 months (`89/292 (31%)` vs `106/147 (72%)`); (3) Table 1 individual-group primary clinical malaria at 12 months (`50/146 (34%)`, `39/146 (27%)`, `106/147 (72%)`); (4) the fever odds ratio comparing Group 2 versus Group 1 (`2·214 [95% CI 1·614–3·026]`); and (5) registration alignment with `NCT03896724`.

## Deterministic Forensic Verification

1. `chk-t1-primary-6m` (`contingency`): In Table 1, Group 1 primary malaria at 6 months prints `43/146 (30%)`. Exact division yields `43 / 146 = 29.452%`, which rounds to `29%`, not `30%`. Moreover, the paper's own Results text prints `"43 (29%) of 146 participants in group 1"`, directly contradicting Table 1 for the same fraction. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-combined-12m` (`contingency`): In Table 1, Groups 1 and 2 combined at 12 months (primary definition) prints `89/292 (31%)`. Exact division yields `89 / 292 = 30.479%`, which rounds to `30%` rather than `31%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-primary-12m` (`contingency`): Individual-group 12-month counts (`50/146`, `39/146`, `106/147`) yield `34.25%` (`34%`), `26.71%` (`27%`), and `72.11%` (`72%`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-fever-g2-vs-g1` (`table_ratio_and_subgroup`): For the fever odds ratio `2.214 (95% CI 1.614-3.026)`, the geometric midpoint is `2.210`, consistent with log-scale symmetry. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct03896724` (`registry_diff`): `NCT03896724` was first submitted on 2019-01-18, 109 days before the 2019-05-07 start date, records `ACTUAL` enrollment `450` matching the 450 randomized children, and aligns on the 6-month clinical malaria primary endpoint. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Examining all 16 `n/N (%)` cells in Table 1 reveals a consistent upward rounding (`ceiling`) pattern on four cells whose exact percentages fall between `x.45%` and `x.48%`: `43/146 = 29.45%` printed as `30%` (three times: Group 1 Primary 6m, Group 2 Secondary 6m, and Group 2 Secondary 12m) and `89/292 = 30.48%` printed as `31%`. Reproducing `30%` under standard rounding for numerator `43` would require a denominator `<= 145`, which contradicts the explicitly printed `43/146`.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes for any reduced-denominator explanation; the footnote states `"Primary analysis was based on a modified intention-to-treat population"` and prints the exact denominator (`146` and `292`) directly in each cell. We also noted two additional internal discrepancies not encoded as separate checks: (a) in the Results prose describing 12-month adjusted primary vaccine efficacy, the text prints `75% (95% CI 67–81)` for Group 1 and `77% (65–80)` for Group 2, whereas Table 1 lists Adjusted efficacy at 12 months (Primary) as `71% (59–79)` for Group 1, `76% (65–84)` for Group 2, and `73% (65–80)` for Groups 1 and 2 combined (`75% [67-81]` appears in Table 1 under Groups 1 and 2 combined Secondary 12m); and (b) in Table 2 after dose 3, `2 (2%)` redness (`2/146 = 1.37%`), `8 (6%)` swelling in Group 1 (`8/146 = 5.48%`), and `11 (8%)` swelling in Group 2 (`11/147 = 7.48%`) also exceed standard nearest-integer rounding.

## Limitations & Scope of Verdict

The confirmed findings concern percentage-rounding inconsistencies in Table 1 (`43/146` printed as `30%` and `89/292` printed as `31%`) alongside the noted Table 1-versus-prose adjusted efficacy mismatch. As stated in `what_still_stands`, the underlying case counts, primary efficacy conclusions (`p < 0.0001`), and prospective `NCT03896724` registration are unaffected.
