# Audit Report: Safety and immunogenicity of heterologous versus homologous prime-boost schedules with an adenoviral vectored and mRNA COVID-19 vaccine (Com-COV): a single-blind, randomised, non-inferiority trial

- Work ID: `clin-pmc8346248`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01694-9`
- PMCID: `PMC8346248`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Com-COV single-blind, randomised, non-inferiority trial comparing heterologous and homologous 28-day prime-boost schedules of ChAdOx1 nCoV-19 and BNT162b2 vaccines, published in The Lancet in 2021 (`10.1016/s0140-6736(21)01694-9`, `PMC8346248`, OpenAlex `W3189762432`, cited 501 times in the catalog snapshot). The canonical source anchor in `source_snapshot.json` is the Europe PMC / NCBI JATS full-text XML (`pmc_pmc8346248`), verified by SHA-256 hash.

The trial is registered under `ISRCTN69254139` with no ClinicalTrials.gov `NCT` identifier. The JATS file includes three tables (Table 1 baseline characteristics for the general cohort `n=363` and immunology cohort `n=100`; Table 2 per-protocol and modified intention-to-treat immune responses at 28 days post-boost; Table 3 weekly post-prime immune responses) and four figure entries. No figure images were read.

## Audited Claims & Verbatim Quotes

Four quantitative claims across Tables 1, 2, and 3 were anchored to exact XML elements:

1. Table 1 general cohort baseline sex distribution (`tbl1`): `Participants, n 90 90 93 90 ... Sex Female 38 (42%) 40 (44%) 49 (53%) 41 (46%) Male 52 (58%) 50 (56%) 44 (47%) 49 (54%)`.
2. Table 3 day-14 anti-spike IgG seropositivity (`tbl3`): `≥50·3 ELU/mL 14 (67%, 43-85) 16 (84%, 60-97) 0·28`.
3. Table 2 modified intention-to-treat ChAd/BNT anti-spike IgG geometric mean ratio (`tbl2`): `9·3 (95% CI 7·7 to 11·4)`.
4. Table 2 modified intention-to-treat BNT/ChAd anti-spike IgG geometric mean ratio (`tbl2`): `0·51 (95% CI 0·44 to 0·60)`.

## Deterministic Forensic Verification

All four deterministic checks returned clean results:

1. `chk-t1-sex-general-cohort` (`contingency`): Across the four arms (`90`, `90`, `93`, `90`; total `363`), female and male counts sum exactly to each arm size, and female percentages (`42.22%`, `44.44%`, `52.69%`, `45.56%`) round to the printed `42%`, `44%`, `53%`, and `46%`. Verdict: clean.
2. `chk-t3-day14-seropositivity-p` (`contingency`): For day-14 ChAd-primed seropositivity (`14/21 = 66.67%` vs `16/19 = 84.21%`), percentages match `67%` and `84%`, and two-sided Fisher's exact test produces `p = 0.2812`, matching the printed `0.28`. Verdict: clean.
3. `chk-t2-gmr-chad-bnt` (`table_ratio_and_subgroup`): For ChAd/BNT vs ChAd/ChAd anti-spike IgG GMR `9.3 (7.7 to 11.4)`, the geometric midpoint is `9.369`, and its bound-rounding interval (`9.318` to `9.420`) overlaps `9.25` to `9.35`. Verdict: clean.
4. `chk-t2-gmr-bnt-chad` (`table_ratio_and_subgroup`): For BNT/ChAd vs BNT/BNT anti-spike IgG GMR `0.51 (0.44 to 0.60)`, the geometric midpoint is `0.5138`, inside `0.505` to `0.515`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four checks depend strictly on printed counts, denominators, percentages, and two-sided 95% confidence bounds. Supplemental manual checks across the remaining rows of Table 1 (`Immunology cohort` `n=25, 24, 26, 25`), Table 2 mITT geometric mean ratios (`6.4 [5.2-7.8]`, `8.5 [6.5-11.0]`, `0.67 [0.51-0.88]`, `3.9 [2.9-5.3]`, `1.2 [0.87-1.7]`), and Table 3 Fisher exact p-values (`Day 28 >=24 SFC` `p=0.88`, `Day 42 >=24 SFC` `p=0.24` and `p>0.99`) all matched within rounding precision.

## Falsification Checks & Alternative Explanations

In Table 2, the per-protocol primary analysis reports one-sided 97.5% confidence intervals (`9.2 [97.5% CI 7.5 to inf]` and `0.51 [97.5% CI 0.43 to inf]`), which are explicitly disclosed in the table footnote (`one-sided 97.5% CIs in per-protocol analyses`) for the non-inferiority comparison against the `0.63` margin; log-scale symmetry checks were therefore restricted to the two-sided 95% CIs in the mITT rows. In Table 1, median age rows (`57.6 [50.1-69.1]`) represent median and range rather than confidence intervals.

## Limitations & Scope of Verdict

This audit is restricted to the published JATS XML tables and Methods text. Individual serology measurements, the online appendix, and the four figure bitmaps were not inspected, and the automated reference-retraction lookup returned HTTP 429 during precheck. Within this scope, all checked values reproduce cleanly.
