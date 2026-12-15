# Audit Report: Antivirals for post-exposure prophylaxis of influenza: a systematic review and network meta-analysis

- Work ID: `nutr-pmc11369964`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01357-6`
- PMCID: `PMC11369964`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a WHO-funded systematic review and frequentist random-effects network meta-analysis of 33 randomised controlled trials (19 096 individuals) evaluating six antivirals (zanamivir, oseltamivir, laninamivir, baloxavir, amantadine, and rimantadine) for post-exposure prophylaxis of influenza, registered on PROSPERO (`CRD42023466450`). The canonical anchor is the JATS full-text XML (`pmc_pmc11369964`), hashed in `source_snapshot.json`. No ClinicalTrials.gov NCT identifier is linked to the review itself. The XML contains zero inline tables and three figure captions (`fig1` to `fig3`); numerical forest-plot summaries and GRADE tables reside in Figure 3 and the online appendix. Precheck reference lookups returned HTTP 429, so external DOI checks were not executed.

## Audited Claims & Verbatim Quotes

Seven deterministic checks were anchored directly to the Results and Abstract of `pmc_pmc11369964`. First through fifth, the Results state the risk ratios (95% CIs) for laboratory-confirmed seasonal symptomatic influenza versus placebo or standard care across 19 trials (15 645 individuals): zanamivir `0·35 (0·25-0·50)`, oseltamivir `0·40 (0·26-0·62)`, laninamivir `0·43 (0·30-0·63)`, baloxavir `0·43 (0·23-0·79)`, and rimantadine `0·76 (0·28-2·06)`. Sixth and seventh, the Results partition the 33 eligible trials into seven cluster-randomised trials plus 26 individually randomised trials, and into 13 trials assessing post-exposure prophylaxis with clear exposure definitions plus 20 trials with unclear exposure status or pre-exposure prophylaxis.

## Deterministic Forensic Verification

1. `chk-rr-zanamivir` (`table_ratio_and_subgroup`): Geometric midpoint of 0.25 and 0.50 is 0.3536, matching 0.35. Verdict: `REPRODUCED_CLEAN`.
2. `chk-rr-oseltamivir` (`table_ratio_and_subgroup`): Geometric midpoint of 0.26 and 0.62 is 0.4015, matching 0.40. Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-laninamivir` (`table_ratio_and_subgroup`): Geometric midpoint of 0.30 and 0.63 is 0.4347, matching 0.43. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-baloxavir` (`table_ratio_and_subgroup`): Geometric midpoint of 0.23 and 0.79 is 0.4263, matching 0.43. Verdict: `REPRODUCED_CLEAN`.
5. `chk-rr-rimantadine` (`table_ratio_and_subgroup`): Geometric midpoint of 0.28 and 2.06 is 0.7595, matching 0.76. Verdict: `REPRODUCED_CLEAN`.
6. `chk-trials-design-partition` (`supplement_conservation`): `7 + 26 = 33` eligible trials, zero unexplained discrepancy. Verdict: `REPRODUCED_CLEAN`.
7. `chk-trials-exposure-partition` (`supplement_conservation`): `13 + 20 = 33` eligible trials, zero unexplained discrepancy. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five risk-ratio intervals satisfy exact log-scale symmetry within two-decimal rounding bounds, with absolute differences between the printed point estimate and the exact geometric midpoint of the printed bounds ranging from 0.0005 (rimantadine) to 0.0047 (laninamivir). Across the 33 eligible trials, both cited reference lists (`12, 27-58` in the text) and the design/exposure breakdowns reconcile cleanly (`7 + 26 = 33` and `13 + 20 = 33`), and outcome-specific trial lists also match their stated counts (`19` trials for symptomatic influenza, `4` for hospital admission, `15` for all-cause mortality, `13` for drug-related adverse events, and `16` for serious adverse events).

## Falsification Checks & Alternative Explanations

All reference-number lists accompanying trial counts in the Results were checked for internal consistency. One minor citation overlap appears in the 13 post-exposure prophylaxis trials where the text states that eight trials administered antiviral treatment to index patients (`12, 34, 35, 37, 38, 46, 48, 51`), four trials did not (`42, 43, 48, 55`), and one trial did not specify (`29`): the counts sum to 13 (`8 + 4 + 1 = 13`), while reference `48` is listed in both the treated and untreated index-patient groups. Because a single multi-arm or sub-study publication can contribute to both categories and the arithmetic total of 13 is preserved, this is recorded as an uncounted observation rather than an arithmetic contradiction.

## Limitations & Scope of Verdict

This audit verifies only the printed summary risk ratios, 95% confidence bounds, and trial-count partitions in the JATS XML. Because the JATS file contains zero inline numerical tables, the forest plots in Figures 2-3, the frequentist network meta-analysis pooled weights, and the online appendix tables were not independently recomputed. The verdict `REPRODUCED_CLEAN` applies strictly to the seven verified checks.
