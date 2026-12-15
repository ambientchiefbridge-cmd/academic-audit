# Audit Report: Amoxicillin–clavulanate versus azithromycin for respiratory exacerbations in children with bronchiectasis (BEST-2): a multicentre, double-blind, non-inferiority, randomised controlled trial

- Work ID: `clin-pmc7159066`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31723-9`
- PMCID: `PMC7159066`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the BEST-2 multicentre, double-blind, non-inferiority randomised trial published in The Lancet (DOI 10.1016/s0140-6736(18)31723-9, PMCID PMC7159066). The study randomised 179 children aged 1–19 years with non-cystic fibrosis bronchiectasis experiencing a non-severe exacerbation across four hospitals in Australia and New Zealand to oral amoxicillin-clavulanate (n=97) or azithromycin (n=82), prospectively registered with ACTRN12612000010897. The canonical source anchored in `source_snapshot.json` is the NCBI PMC JATS XML full text (`pmc_pmc7159066`).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to the Results section (`sec[@id='cesec90']`). The primary per-protocol comparison states: "In the per-protocol population, the number of children whose exacerbation symptoms had resolved by day 21 was 73 (83·9%) of 87 in the amoxicillin–clavulanate group versus 61 (83·6%) of 73 in the azithromycin group." The intention-to-treat sensitivity analysis states: "exacerbations had resolved by day 21 in 75 (77·3%) of 97 children in the amoxicillin-clavulanate group and 63 (76·8%) of 82 in the azithromycin group". Safety comparisons report `17 (20·7%) of 82` versus `23 (23·7%) of 97` for any drug-attributed symptom (`relative risk 0·9, 95% CI 0·5–1·5`) and nine vomiting withdrawals per arm (`relative risk 1·2, 95% CI 0·5–2·8`).

## Deterministic Forensic Verification

1. `chk-pp-resolution-by-arm` (`contingency`): **REPRODUCED_CLEAN**. Per-protocol counts (`73/87` and `61/73`, total `160`) yield exact percentages `83.91%` (`83.9%`) and `83.56%` (`83.6%`), and the derived risk difference (`-0.35%, 95% CI -11.83 to 11.14`) matches the printed `-0.3% (-11.8 to 11.1)`.
2. `chk-itt-resolution-by-arm` (`contingency`): **REPRODUCED_CLEAN**. Intention-to-treat counts (`75/97` and `63/82`, total `179`) yield `77.32%` (`77.3%`) and `76.83%` (`76.8%`), and the derived risk difference (`-0.49%, 95% CI -12.85 to 11.87`) matches `-0.5% (-12.9 to 11.9)`.
3. `chk-ae-any-rr` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. The printed relative risk `0.9 (0.5–1.5)` has geometric midpoint `0.866` (`0.9`) and matches the crude ratio `(17/82)/(23/97) = 0.874`.
4. `chk-ae-vomiting-rr` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. The printed relative risk `1.2 (0.5–2.8)` has geometric midpoint `1.183` (`1.2`) and matches `(9/82)/(9/97) = 1.183`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All Table 1 baseline percentages and Table 4 adverse-event percentages (`13/97=13.4%`, `9/97=9.3%`, `15/97=15.5%`, `2/97=2.1%`, `23/97=23.7%`, and `9/82=11.0%`, `6/82=7.3%`, `2/82=2.4%`, `3/82=3.7%`, `17/82=20.7%`) match their arm denominators at 1 decimal place. Under rounding bounds, `0.5–1.5` yields a midpoint interval `0.783–0.949` covering `0.85–0.95`, and `0.5–2.8` yields `1.074–1.287` covering `1.15–1.25`.

## Falsification Checks & Alternative Explanations

Discrepancies seen in secondary descriptive text but not counted as errors: (a) in the viral PCR paragraph, `50 (71.4%)`, `8 (11.4%)`, `4 (5.7%)`, and `3 (4.3%)` all use the `70` virus-positive children as denominator, whereas the final two items print `human bocavirus (n=2, 1·3%)` and `human polyomavirus WU (n=1, 0·6%)` (`2/70 = 2.9%`, `1/70 = 1.4%`; `2/147 = 1.36%` and `1/147 = 0.68%` truncated to 1 decimal equal `1.3%` and `0.6%`, indicating a switch to the `147` swabbed-children denominator with truncation); and (b) Table 1 underlying-cause rows sum to `95/97` and `79/82`, leaving `2` and `3` unprinted missing values while percentages still use `97` and `82`.

## Limitations & Scope of Verdict

This audit is limited to the JATS XML main text and Tables 1–4; the online appendix, median-regression duration analyses, and ACTRN12612000010897 registry record were not ingested. All checked primary and adverse-event outcomes reproduce cleanly.
