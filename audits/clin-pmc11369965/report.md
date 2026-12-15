# Audit Report: Antivirals for treatment of severe influenza: a systematic review and network meta-analysis

- Work ID: `clin-pmc11369965`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(24)01307-2`
- PMCID: `PMC11369965`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a WHO-funded systematic review and frequentist random-effects network meta-analysis of direct-acting antivirals for severe influenza published in The Lancet (DOI 10.1016/s0140-6736(24)01307-2). Searching databases up to Sept 20, 2023, the authors included eight randomised controlled trials comprising 1424 hospitalised participants, of which six trials entered the network meta-analysis. The canonical local anchor is the PMC JATS XML (`pmc_pmc11369965`), recorded with its SHA-256 digest in `source_snapshot.json`. The systematic review protocol was registered with PROSPERO (CRD42023456650).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to Tables 1 and 2 and the Abstract:

1. Table 1 participant totals across all eight included RCTs: Chen et al (2020) 40, Dawood et al (2016) 30, de Jong et al (2014) 121, Ison et al (2003) 41, Ison et al (2013) 137, Kumar et al (2022) 366, Marty et al (2017) 615, and Ramirez et al (2018) 74, versus the stated total of 1424 participants.
2. Table 2 mortality RR for oseltamivir vs standard care or placebo: `0.53 (95% CI 0.07 to 4.24)`.
3. Table 2 mortality RR for peramivir vs standard care or placebo: `0.40 (95% CI 0.03 to 4.72)`.
4. Table 2 mortality RR for oseltamivir vs zanamivir: `0.91 (95% CI 0.44 to 1.87)`.

## Deterministic Forensic Verification

All four kernel checks returned `REPRODUCED_CLEAN`.

- `chk-t1-rct-sample-sum` (`contingency`): Summing the eight Table 1 trial sample sizes (`40 + 30 + 121 + 41 + 137 + 366 + 615 + 74`) yields `1424`, matching the Abstract and Results exactly.
- `chk-t2-rr-oseltamivir-vs-soc` (`table_ratio_and_subgroup`): The geometric midpoint of `0.07` and `4.24` is `0.545`, and 2-decimal rounding on the lower bound (`[0.065, 0.075]`) yields a feasible midpoint range `[0.525, 0.564]` overlapping `[0.525, 0.535]`.
- `chk-t2-rr-peramivir-vs-soc` (`table_ratio_and_subgroup`): The geometric midpoint of `0.03` and `4.72` is `0.376`, and 2-decimal rounding on `[0.025, 0.035]` yields `[0.343, 0.407]`, containing `0.40`.
- `chk-t2-rr-oseltamivir-vs-zanamivir` (`table_ratio_and_subgroup`): The geometric midpoint of `0.44` and `1.87` is `0.907`, matching `0.91` within 1 ULP.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining Table 2 mortality risk ratios (`zanamivir vs standard care 0.58 [0.06-5.29]`, `oseltamivir vs peramivir 1.33 [0.11-15.87]`, `peramivir vs zanamivir 0.68 [0.05-9.01]`) and all Table 3 hospitalisation mean differences (`-1.63 [-2.81 to -0.45]`, `-1.73 [-3.33 to -0.13]`, `0.10 [-0.98 to 1.18]`) were screened and are consistent with exact log-scale or linear-scale midpoint symmetry. In Table 2, absolute mortality rates per 1000 patients also reconcile arithmetically to the baseline risks (`30` per 1000 for seasonal and `387` per 1000 for zoonotic influenza) multiplied by each RR and rounded to integers (for example, `30 * 0.53 = 15.9 -> 16`, difference `-14`, bounds `30 * 0.07 - 30 = -27.9 -> -28` and `30 * 4.24 - 30 = 97.2 -> 97`).

## Falsification Checks & Alternative Explanations

This study is a systematic review and network meta-analysis rather than a primary clinical trial, so baseline Carlisle-Stouffer randomisation tests do not apply. The ClinicalTrials.gov identifiers appearing in the XML references (`NCT02735707` and `NCT04381936`) correspond to cited background trials (REMAP-CAP and RECOVERY), not the registration of this review, which is prospectively registered on PROSPERO (`CRD42023456650`).

## Limitations & Scope of Verdict

This audit verified Table 1 sample-size conservation and Table 2 and Table 3 summary effect-size and absolute-risk arithmetic from the published JATS XML. Underlying trial-level event counts in the appendix, Moore-Penrose pseudoinverse network weights, and node-splitting incoherence tests were not recomputed from raw trial tables. Within the audited tables, all checks returned `REPRODUCED_CLEAN`.
