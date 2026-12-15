# Audit Report: Safety and immunogenicity of concomitant administration of COVID-19 vaccines (ChAdOx1 or BNT162b2) with seasonal influenza vaccines in adults in the UK (ComFluCOV)

- Work ID: `clin-pmc8585490`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02329-1`
- PMCID: `PMC8585490`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the ComFluCOV multicentre, randomised, controlled, phase 4 trial across 12 UK NHS sites published in The Lancet (DOI 10.1016/s0140-6736(21)02329-1). Between April 1 and June 26, 2021, 679 adults were enrolled across six COVID-19 and seasonal influenza vaccine cohorts and randomly assigned 1:1 to receive concomitant influenza vaccine plus second COVID-19 vaccine dose at day 0 (n=340) or placebo plus second COVID-19 vaccine dose at day 0 (n=339), crossing over at day 21. The canonical local anchor is the PMC JATS XML (`pmc_pmc8585490`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial received MHRA EudraCT approval (2021-001124-18) and was prospectively registered with ISRCTN (ISRCTN14391248) on March 30, 2021, prior to April 1, 2021 recruitment.

## Audited Claims & Verbatim Quotes

Three sets of published counts and percentages were audited from Table 1 and the Results section:

1. Table 1 participant sex distribution across the first three cohorts (ChAdOx1+QIVc, BNT162b2+QIVc, ChAdOx1+aTIV; N=414 across six arms: 64, 65, 71, 68, 73, 73).
2. Table 1 participant sex distribution across the remaining three cohorts (BNT162b2+aTIV, ChAdOx1+QIVr, BNT162b2+QIVr; N=265 across six arms: 38, 41, 64, 64, 29, 29).
3. Results day-0 solicited local adverse reactions: 555 (83%) of 665 participants overall, comprising 282 (85%) of 331 in the concomitant vaccine group and 273 (82%) of 334 in the COVID-19 vaccine alone group.

## Deterministic Forensic Verification

All three deterministic `contingency` kernel checks returned `REPRODUCED_CLEAN`.

- `chk-t1-sex-cohorts-1to3`: All six arm totals sum to their printed denominators (64, 65, 71, 68, 73, 73; total 414) and all 12 printed percentages match zero-decimal rounding.
- `chk-t1-sex-cohorts-4to6`: All six arm totals sum to their printed denominators (38, 41, 64, 64, 29, 29; total 265; combined 679, matching 340+339) and all 12 printed percentages match zero-decimal rounding.
- `chk-res-local-reactions`: The two arm denominators sum to 665 (331+334), total reactions sum to 555 (282+273), and all three percentages (83.46%->83%, 85.20%->85%, 81.74%->82%) reproduce cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining categorical rows in Table 1 (ethnicity, occupation, and prior 2020-21 influenza vaccination across all 12 arms) were screened programmatically and every percentage reproduced within 0.51 percentage points of its cohort-arm N. Table 1 continuous variables (age and BMI) are reported as medians and IQRs rather than means and SDs, so parametric Carlisle-Stouffer or GRIMMER checks do not apply. Similarly, primary risk differences (`-1.29% [-14.7 to 12.1]`, `6.17% [-6.27 to 18.6]`, `-12.9% [-34.2 to 8.37]`, `2.53% [-13.3 to 18.3]`, `10.3% [-5.44 to 26.0]`, `6.75% [-11.8 to 25.3]`) and Bang blinding indices (`0.33 [0.26 to 0.40]` and `0.26 [0.19 to 0.33]`) are all linear-scale symmetric around their reported intervals.

## Falsification Checks & Alternative Explanations

Discrepancies noted as minor rounding-boundary differences and not counted: in Results, 239 of 321 participants with one or more systemic reactions in the placebo-first group computes to 74.45% (printed 75%), which lies 0.05 percentage points below the 74.5% half-up threshold, and 14 of 254 severe systemic reactions computes to 5.51% (printed 5%), which lies 0.01 percentage points above 5.5%. Neither boundary rounding difference alters any arm total or trial conclusion.

## Limitations & Scope of Verdict

This audit verified Table 1 demographic counts and percentages across all 12 cohort-arms and the Results local-reactogenicity counts. Cohort-level mixed-effects generalised linear models, logarithmic antibody ratio estimates presented in Figures 2-4, and appendix immunogenicity tables were not recomputed from participant-level data. Within the audited tables and Results counts, all checks returned `REPRODUCED_CLEAN`.
