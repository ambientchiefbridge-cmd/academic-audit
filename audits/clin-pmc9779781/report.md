# Audit Report: Molnupiravir plus usual care versus usual care alone as early treatment for adults with COVID-19 at increased risk of adverse outcomes (PANORAMIC): an open-label, platform-adaptive randomised controlled trial

- Work ID: `clin-pmc9779781`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)02597-1`
- PMCID: `PMC9779781`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the PANORAMIC platform-adaptive randomised trial evaluating molnupiravir plus usual care (`n=12 774`) versus usual care alone (`n=12 934`) in vaccinated adults with COVID-19 in the UK, published in The Lancet in 2022 (`10.1016/s0140-6736(22)02597-1`, `PMC9779781`, OpenAlex `W4312134853`, cited 458 times in the catalog snapshot). The canonical source anchor in `source_snapshot.json` is the Europe PMC / NCBI JATS full-text XML (`pmc_pmc9779781`), verified by SHA-256 digest.

The Methods state that the trial is registered with ISRCTN (`30448031`) with no ClinicalTrials.gov `NCT` identifier. The JATS file contains three tables (Table 1 baseline characteristics; Table 2 primary and secondary outcomes using Bayesian models; Table 3 viral substudy outcomes) and four figure records. No figure image was read.

## Audited Claims & Verbatim Quotes

Four printed claims across Tables 1, 2, and 3 were anchored to exact XML elements:

1. Table 1 baseline sex (`tbl1`): `Sex Female 7422 (58%) 7631 (59%) Male 5349 (42%) 5299 (41%) Other 3 (<1%) 4 (<1%)`.
2. Table 2 primary outcome (`tbl2`): `Hospitalisation or death 105/12 529 (1%) 98/12 525 (1%) 1·06 (0·81-1·41) * .. 0·33 *`.
3. Table 3 Day 7 virology primary endpoint (`tbl3`): `Day 7 7/34 (21%) 1/39 (3%) 20·72 (1·12-102·23) 0·039`.
4. Table 3 Day 5 intensive viral substudy row (`tbl3`): `Day 2 1/33 (3%) 0/38 (0) .. .. Day 3 1/34 (3%) 0/38 (0) .. .. Day 4 2/34 (6%) 0/39 (0) .. .. Day 5 5/28 (15%) 0/38 (0) .. .. Day 6 6/33 (18%) 1/39 (3%)`.

## Deterministic Forensic Verification

Three checks reproduced cleanly and one confirmed a percentage-denominator conservation failure:

1. `chk-t1-sex-by-arm` (`contingency`): Sex counts (`7422 + 5349 + 3 = 12,774`; `7631 + 5299 + 4 = 12,934`) match arm totals, and printed percentages (`58%`, `42%`, `59%`, `41%`) reproduce exactly. Verdict: clean.
2. `chk-t2-primary-hosp-death` (`contingency`): Primary outcome events (`105/12,529 = 0.84%` and `98/12,525 = 0.78%`) both round to the printed `1%`. Verdict: clean.
3. `chk-t3-viral-day7` (`contingency`): Day 7 undetectable viral load proportions (`7/34 = 20.59%` and `1/39 = 2.56%`) round cleanly to `21%` and `3%`. Verdict: clean.
4. `chk-t3-viral-day5-pct` (`contingency`): In Table 3 (`Intensive samples`, `Undetectable viral load`, `Day 5`), the molnupiravir cell prints `5/28 (15%)`. Exact arithmetic gives `5 / 28 = 17.8571%`, which rounds to `18%` (and truncates to `17%`), leaving a `2.86` percentage-point gap from `15%`. Verdict: confirmed contingency percentage-to-count mismatch (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

With denominator `28`, no integer numerator produces `15%`: `4/28 = 14.29%` (rounds to `14%`) and `5/28 = 17.86%` (rounds to `18%`). Inspecting adjacent rows in the same intensive-sampling molnupiravir column shows denominators of `33` (Day 2: `1/33`), `34` (Day 3: `1/34`), `34` (Day 4: `2/34`), `33` (Day 6: `6/33`), and `34` (Day 7: `7/34`). Both `5/33 = 15.15%` and `5/34 = 14.71%` round to `15%`, whereas `5/28` gives `18%`. Thus, the discrepancy reflects either a typographic error in the printed Day 5 denominator (`28` instead of `33` or `34`) or a percentage calculation mismatch (`15%` instead of `18%`).

## Falsification Checks & Alternative Explanations

We checked the Table 3 footnotes and the full Results and Methods prose for any explanation of the `5/28 (15%)` cell (such as model-adjusted proportions, exclusion of invalid samples, or imputation). The Table 3 footnote explicitly states `Data are n/N (%) or geometric mean (geometric SD)`, confirming that percentages in `n/N (%)` cells represent raw empirical proportions rather than adjusted model estimates, and no prose passage mentions `5/28` or explains a `15%` figure at Day 5. We also verified that Bayesian credible intervals (`95% BCI`) in Table 2 and the Firth logistic regression confidence interval on Day 7 (`20.72 [1.12-102.23]`) use disclosed non-Wald methods and were appropriately not flagged.

## Limitations & Scope of Verdict

This audit is confined to the published JATS XML tables and text; the online appendix, raw virology swab logs, and figure bitmaps were not inspected, and the automated reference-retraction lookup returned HTTP 429 during precheck. What still stands: the main trial's primary clinical outcome (`105/12,529` vs `98/12,525`), all Table 1 and Table 2 values, and the Day 7 primary virology substudy endpoint (`7/34 [21%]` vs `1/39 [3%]`, `p=0.039`) are unaffected by this isolated Day 5 cell discrepancy in Table 3.
