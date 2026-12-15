# Audit Report: Smartphone-enabled video-observed versus directly observed treatment for tuberculosis: a multicentre, analyst-blinded, randomised, controlled superiority trial

- Work ID: `clin-pmc6429626`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32993-3`
- PMCID: `PMC6429626`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the multicentre randomised controlled superiority trial comparing smartphone-enabled video-observed therapy (VOT, n=112) with directly observed treatment (DOT, n=114) for active tuberculosis in England, published in The Lancet in March 2019 (DOI `10.1016/s0140-6736(18)32993-3`, PMCID `PMC6429626`). The canonical source anchored in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc6429626`). The trial was prospectively registered with the ISRCTN registry (`ISRCTN26184967`, registered April 17, 2014, prior to the Sept 1, 2014 enrollment start).

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to exact spans in the JATS XML:

1. Table 3 Total and Age group rows (`.//table-wrap[@id='tbl3']`): `"Total11435 (31%)11278 (69%)..Age group (years)16–346115 (25%)6245 (73%)0·43935–544516 (36%)3525 (71%)..≥5584 (50%)138 (62%)"`.
2. Table 1 baseline Age row (`.//table-wrap[@id='tbl1']`): `"Age (years)16–3461 (54%)27 (48%)64 (57%)58 (57%)35–5445 (40%)22 (39%)35 (31%)32 (32%)≥558 (7%)7 (13%)13 (12%)"`.
3. Table 2 ITT main adjusted odds ratio (`.//table-wrap[@id='tbl2']`): `"Main‡35 (31%)78 (70%)5·18 (2·94–9·12)<0·00015·48 (3·10–9·68)<0·0001"`.
4. Table 2 restricted main adjusted odds ratio (`.//table-wrap[@id='tbl2']`): `"Main35 (63%)78 (77%)2·03 (1·00–4·15)0·0512·23 (1·16–4·27)0·0162·52 (1·17–5·47)0·019"`.

## Deterministic Forensic Verification

Two Table 3 contingency checks failed margin and percentage conservation, while the Table 1 and Table 2 control checks passed:

1. `chk-t3-age-vot-margin` (`contingency`): In Table 3, the VOT `Age group (years)` subgroup counts are printed as `62` (`16–34`), `35` (`35–54`), and `13` (`>=55`), which sum to `110` rather than the stated VOT total `112` (a 2-participant deficit), whereas the corresponding VOT event counts (`45 + 25 + 8 = 78`) match the full `78` VOT events. Non-event counts implied by the printed rows sum to `32` (`17 + 10 + 5`) instead of `34` (`112 - 78`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t3-total-vot-pct` (`contingency`): In Table 3's `Total` row, the VOT arm prints `78 (69%)` out of `112`. Exact calculation gives `78 / 112 = 69.64%`, which rounds to `70%` at zero decimals—consistent with Table 2, the Summary, and the Results text, all of which print `78 (70%)`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-age-by-arm` (`contingency`): Table 1 baseline age counts sum cleanly to `114` for DOT (`61 + 45 + 8`) and `112` for VOT (`64 + 35 + 13`), with all three VOT percentages (`57%`, `31%`, `12%`) reproducing at zero decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-itt-or` (`table_ratio_and_subgroup`): The ITT partially adjusted odds ratio `5.48 (95% CI 3.10–9.68)` matches its log-scale midpoint (`5.478`, `z = 0.0013`) and is consistent with `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-restricted-or` (`table_ratio_and_subgroup`): The restricted fully adjusted odds ratio `2.52 (95% CI 1.17–5.47)` matches its log-scale midpoint (`2.530`, `z = 0.0099`) and `p = 0.019`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 establishes that all `112` participants randomly assigned to VOT had known ages (`64` aged 16–34, `35` aged 35–54, and `13` aged >=55; sum `112`). In Table 3, every other demographic and risk-factor category (eleven in total) sums to `112` in the VOT arm and explicitly includes an `Unknown` row whenever any value is missing. Age group has no `Unknown` row in Table 3 and retains `35` and `13` in the older strata alongside `45 + 25 + 8 = 78` events, indicating that `62` in the `16–34` VOT cell is a transcription error for `64`. Substituting `62` for `64` shifts the printed percentage in that cell from `45/64 = 70.31%` (`70%`) to `45/62 = 72.58%` (`73%`). Similarly, `78 (69%)` in the Table 3 Total row reflects downward truncation of `69.64%`, differing from `78 (70%)` elsewhere in the same article.

## Falsification Checks & Alternative Explanations

We checked Table 3 footnotes and the Results section (`cesec90`) for any restricted-sample exclusion or missing-age explanation; none exists, as Table 3 covers the full `114` DOT and `112` VOT intention-to-treat cohorts. Three additional prose-versus-table discrepancies were noted in the text without separate kernel checks: (a) the Results text prints `"78 (70%) of 122 patients on VOT"`, a typographical error for `112`; (b) the Summary prints the restricted fully adjusted OR as `"2·52; 95% CI 1·17–5·54; p=0·017"`, whereas Table 2 prints `"2·52 (1·17–5·47)"` and `"p=0·019"`; and (c) the Discussion prints `"91% vs 46%"` initial uptake, whereas the Results report `101 (90%) of 112` on VOT and `56 (49%) of 114` on DOT.

## Limitations & Scope of Verdict

This audit checks tabular margins, percentages, and logistic regression odds-ratio intervals in the published JATS XML; individual-level dose-observation logs, cost-effectiveness calculations, and adverse-event counts were not re-executed from raw files. In Table 1, the DOT 35–54 cell prints `45 (40%)` where `45/114 = 39.47%` (within 0.53 percentage points of 40%), which is noted as a minor rounding edge case. The Table 3 age-margin and rounding discrepancies do not alter the trial's primary ITT conclusion or clinical interpretation.
