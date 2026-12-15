# Audit Report: Antibiotic or silver versus standard ventriculoperitoneal shunts (BASICS): a multicentre, single-blinded, randomised trial and economic evaluation

- Work ID: `clin-pmc6999649`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31603-4`
- PMCID: `PMC6999649`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the BASICS randomised controlled trial published in The Lancet (DOI 10.1016/s0140-6736(19)31603-4, PMCID PMC6999649). The trial randomised 1605 hydrocephalus patients undergoing first ventriculoperitoneal shunt insertion across 21 UK and Ireland neurosurgical centres to standard (n=536), antibiotic-impregnated (n=538), or silver-impregnated (n=531) shunts, registered with ISRCTN49474281. The canonical source anchored in `source_snapshot.json` is the NCBI PMC JATS XML full text (`pmc_pmc6999649`). No appendix PDF or figure image was parsed.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to the JATS XML. First, the Abstract states: "135 (25%) patients in the standard shunt group, 127 (23%) in the antibiotic shunt group, and 134 (36%) in the silver shunt group had adverse events". The Results repeat this ranking: "654 adverse events were reported in 413 (26%) of all patients who received a shunt. The proportion of patients experiencing an event was highest for those with silver shunts (134 [36%]), followed by those with standard shunts (135 [25%]), and was lowest for those with antibiotic shunts (127 [23%]; appendix p 20)." Second, Table 2 gives primary-outcome shunt revision counts (`32 [6%]` of `533`, `12 [2%]` of `535`, `31 [6%]` of `526`). Third, Table 3 gives primary cause-specific hazard ratios (`0·38 [0·18–0·80; 0·0038]` for antibiotic and `0·99 [0·56–1·74; 0·96]` for silver). Fourth, Table 1 gives age-category allocations across the three arms (`1605` total).

## Deterministic Forensic Verification

1. `chk-ae-silver-shunt-pct` (`contingency`): **CONTINGENCY_MARGIN_IMPOSSIBILITY**. For `n=531` randomised silver-shunt patients (or `n=526` evaluable for the primary outcome), `134` patients equals `25.24%` (`25.48%`), rounding to `25%`, not `36%`. Moreover, the sum `135 + 127 + 134 = 396` does not equal the `413 (26%)` total patients with adverse events stated in the immediately preceding sentence in Results (`413/1601 = 25.80%`).
2. `chk-t2-primary-infection-by-arm` (`contingency`): **REPRODUCED_CLEAN**. Evaluable arm counts `533 + 535 + 526 = 1594` and central-review infection revisions `32 + 12 + 31 = 75` reproduce all printed counts and percentages (`6%`, `2%`, `6%`, `5%`).
3. `chk-t3-primary-abx-cshr` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. Using the stated `97.5%` confidence level (`alpha = 0.025`), `0.38 (0.18–0.80)` has geometric midpoint `0.3795` and implied Wald `p = 0.0036`, matching the printed `p = 0.0038`.
4. `chk-t1-age-category-by-arm` (`contingency`): **REPRODUCED_CLEAN**. All Table 1 age-stratum cell counts sum exactly to arm and overall totals (`1605`).
5. `chk-t3-silver-cshr` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. Silver `csHR 0.99 (97.5% CI 0.56–1.74)` has geometric midpoint `0.9871` and implied Wald `p = 0.968`, matching `0.96`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To yield `36%` from `134` patients, the silver-shunt denominator would need to lie between `368` and `377` (`134/372 = 36.02%`). Conversely, under `n=531` (or `n=526`), `36%` would require approximately `191` patients (`191/531 = 35.97%`), which would push the arm sum to `135 + 127 + 191 = 453`, contradicting the reported total of `413`. Because `134/531 = 25.24%` and `135/536 = 25.19%`, the silver and standard shunt adverse-event proportions are nearly identical (`25%`), so the prose statement ranking silver shunts substantially higher (`36%` vs `25%`) rests on the miscomputed percentage.

## Falsification Checks & Alternative Explanations

Methods state that safety analyses used "the type of shunt in situ". In Results, `1601` patients received a shunt and `1585 (98.8%)` received their allocated shunt, leaving at most `16` crossovers (`1601 - 1585 = 16`). Even if all `16` crossovers had been assigned to silver and received another shunt (`531 - 16 = 515`), `134/515 = 26.02%`, still far below `36%`. Note also that antibiotic `127/538 = 23.61%` rounds to `24%` (printed `23%`, consistent with truncation). Two minor secondary discrepancies were observed but not counted as kernel failures: (a) Results prose states `p=0.0018` for `<65 years` (`csHR 0.55, 97.5% CI 0.31–0.97`), whereas Table 3 and Wald recomputation give `p=0.018` (`0.0188`); and (b) Table 3 age-group event counts for any-cause revision sum to `226 + 118 + 55 = 399`, whereas Results text reports `225` paediatric revisions (`225 + 118 + 55 = 398`).

## Limitations & Scope of Verdict

This audit covers the JATS XML main text and Tables 1–3; the health economic models, appendix p 20 adverse-event breakdown, and ISRCTN49474281 registry page were not ingested. The confirmed adverse-event percentage error (`134 [36%]`) does not affect the trial's primary shunt-infection efficacy conclusions (`csHR 0.38, 97.5% CI 0.18–0.80, p=0.0038`), which reproduce cleanly.
