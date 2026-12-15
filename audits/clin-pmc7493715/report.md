# Audit Report: Mifepristone and misoprostol versus misoprostol alone for the management of missed miscarriage (MifeMiso)

- Work ID: `clin-pmc7493715`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31788-8`
- PMCID: `PMC7493715`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the MifeMiso multicentre, double-blind, placebo-controlled, randomised trial conducted at 28 UK hospitals and published in The Lancet (DOI 10.1016/s0140-6736(20)31788-8). Between Oct 3, 2017, and July 22, 2019, 711 women with missed miscarriage were randomly assigned 1:1 to oral mifepristone 200 mg plus misoprostol 800 mcg (n=357) or oral placebo plus misoprostol 800 mcg (n=354). The canonical local anchor is the PMC JATS XML (`pmc_pmc7493715`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial was registered with ISRCTN (ISRCTN17405024), and the published primary outcome matches the registered endpoint (failure to spontaneously pass the gestational sac within 7 days).

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to verbatim excerpts from Table 1 and Table 2:

1. Table 2 primary outcome: 59/348 (17%) in the mifepristone plus misoprostol group versus 82/348 (24%) in the placebo plus misoprostol group, with adjusted RR 0.73 (95% CI 0.54 to 0.99; p=0.043).
2. Table 2 key secondary outcome: surgical intervention up to discharge in 62/355 (17%) versus 87/353 (25%), with adjusted RR 0.71 (95% CI 0.53 to 0.95; p=0.021).
3. Table 1 continuous baseline variables across n=357 and n=354: maternal age 32.8 (SD 5.6) vs 32.7 (5.7) years, BMI 25.8 (5.6) vs 26.5 (5.5) kg/m2, gestational age 70.5 (13.1) vs 70.7 (13.8) days, and pain score 1.0 (1.8) vs 1.2 (2.0).

## Deterministic Forensic Verification

All five kernel checks returned `REPRODUCED_CLEAN`.

- `chk-t2-primary-outcome`: The proportions 59/348 (16.95%) and 82/348 (23.56%) match the printed 17% and 24% at 0 decimals, and denominators sum to the 696 participants reported in the Abstract.
- `chk-t2-secondary-surgery`: The proportions 62/355 (17.46%) and 87/353 (24.65%) match the printed 17% and 25% at 0 decimals.
- `chk-t2-rr-primary`: The geometric midpoint of 0.54 and 0.99 is 0.731 (printed 0.73), asymmetry z=0.0103, and the implied Wald p=0.0418 is consistent with the printed p=0.043.
- `chk-t2-rr-surgery`: The geometric midpoint of 0.53 and 0.95 is 0.710 (printed 0.71), asymmetry z=0.0040, and the implied Wald p=0.0214 is consistent with the printed p=0.021.
- `chk-t1-baseline-carlisle`: Correlation-adjusted Carlisle-Stouffer testing across the four continuous baseline characteristics yields independent Z=0.2060 (p=0.8368) and correlation-adjusted Z=0.1303 (p=0.8964), with Fisher combined p=0.3300.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All remaining Table 2 secondary risk ratios (1.23 [0.68-2.21], 0.56 [0.39-0.81], 0.71 [0.47-1.08], 0.77 [0.55-1.09], 0.73 [0.29-1.82], 1.25 [0.33-4.74], 1.03 [0.94-1.14]) and the mean difference in bleeding duration (-0.3 [-2.5 to 1.8]) were also screened and lie within 1 ULP of exact log-scale or linear-scale midpoints. For the Carlisle-Stouffer baseline check, Table 1 explicitly discloses minimisation on maternal age, BMI, parity, gestational age, bleeding score, and centre; despite minimisation on dichotomised strata, continuous means exhibit natural sampling variability (for example, BMI p=0.093 and pain score p=0.162).

## Falsification Checks & Alternative Explanations

In Table 1 ethnicity (`White 296, Black 10, Asian 38, Other 12` = 356 vs `n=357`; `280+17+42+15` = 354), one participant in the mifepristone arm is missing ethnicity, consistent with the footnote stating "Missing data are <1% unless otherwise presented." In Table 2, all secondary-outcome percentages (`23/355=6%`, `39/355=11%`, `68/353=19%`, `34/356=10%`, `48/354=14%`, `50/357=14%`, `65/354=18%`, `8/351=2%`, `11/351=3%`, `5/351=1%`, `4/351=1%`, `237/308=77%`, `230/302=76%`) also reproduce under zero-decimal rounding.

## Limitations & Scope of Verdict

This audit covers Table 1 and Table 2 summary statistics, primary and key secondary outcome proportions, log-scale CI symmetry, and baseline balance in the published JATS XML. Subgroup analyses presented in Figure 2, centre-clustered regression standard errors, and appendix tables were not recomputed from participant-level data. Within the audited tables, all checks returned `REPRODUCED_CLEAN`.
