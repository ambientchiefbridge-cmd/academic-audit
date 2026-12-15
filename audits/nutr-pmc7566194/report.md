# Audit Report: Global burden of 87 risk factors in 204 countries and territories, 1990–2019: a systematic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc7566194`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30752-2`
- PMCID: `PMC7566194`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the Global Burden of Diseases, Injuries, and Risk Factors Study (GBD) 2019 comparative risk assessment across 87 risk factors and 204 countries and territories from 1990 to 2019 (DOI `10.1016/s0140-6736(20)30752-2`, PMCID `PMC7566194`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc7566194`), whose SHA-256 hash is recorded in `source_snapshot.json`. The analysis synthesizes 30,652 data sources across 560 risk-outcome pairs and reports Bayesian posterior mean estimates with 95% uncertainty intervals (UIs).

## Audited Claims & Verbatim Quotes

Three headline and methodological counts were extracted for deterministic verification:

1. Risk-outcome estimation partition in Methods (`.//sec[@id='cesec20']`): `147` non-linear spline risk-outcome pairs, `218` log-linear pairs, `126` dichotomous or polytomous pairs, `37` pairs with 100% population attributable fraction by definition, and `32` pairs using other approaches, against `560` total pairs in Abstract (`.//abstract`).
2. Leading 2019 global attributable deaths in Abstract (`.//abstract`): `"high systolic blood pressure, which accounted for 10·8 million (95% uncertainty interval [UI] 9·51-12·1) deaths"`.
3. Leading 2019 global attributable DALYs in Abstract (`.//abstract`): `"child and maternal malnutrition ... accounted for 295 million (253-350) DALYs"`.

In addition, all 67 quantitative rows of Table 1 (global age-standardised summary exposure values [SEVs] in 1990, 2010, and 2019 and annualised rates of change [ARCs] for 1990-2019 and 2010-2019) were checked programmatically against `ln(SEV_end / SEV_start) / years * 100`.

## Deterministic Forensic Verification

Three deterministic kernel checks were executed:

1. `chk-pairs-conservation` (`supplement_conservation`, `mode=denominator_conservation`): `147 + 218 + 126 + 37 + 32 = 560`, exactly conserving the 560 included risk-outcome pairs (`REPRODUCED_CLEAN`).
2. `chk-sbp-deaths-2019` (`regression_consistency`): `10.8 million` falls inside `[9.51, 12.1]` (`REPRODUCED_CLEAN`), and aligns with sex-specific high-SBP deaths in Results (`5.25` million female plus `5.60` million male equals `10.85` million).
3. `chk-malnutrition-dalys-2019` (`regression_consistency`): `295 million` falls inside `[253, 350]` (`REPRODUCED_CLEAN`).

Across Table 1, all 67 numeric rows reproduce `ln(SEV_2019 / SEV_1990) / 29 * 100` and `ln(SEV_2019 / SEV_2010) / 9 * 100` within 0.05 percentage points of 2-decimal input rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Perturbing any of the five estimation-method risk-outcome pair counts breaks the `560` conservation identity. For the GBD 95% UIs, bounds are derived from 1,000 posterior simulation draws (25th and 975th ordered draws) rather than Wald normal intervals, so asymmetry around point estimates (such as `295 [253 to 350]`) reflects posterior skewness rather than arithmetic error.

## Falsification Checks & Alternative Explanations

We checked whether any of the 67 Table 1 ARC values diverged from logarithmic growth rates or whether any point estimate fell outside its printed 95% UI across the paper; none fell outside its bounds.

Discrepancies seen but not counted: in the Results section (`.//sec[@id='cesec150']`), male attributable deaths for the top five Level 2 risks are listed as tobacco `6.56 million (21.4%)`, high SBP `5.60 million (18.2%)`, dietary risks `4.47 million (14.6%)`, air pollution `3.75 million (12.2%)`, and high FPG `"3·14 million [2·70-4·34] deaths, or 11·1% [8·9-14·1] of all male deaths in 2019"`. The first four pairs imply a total male death count near `30.68 million` (`6.56/0.214 = 30.65M`, `5.60/0.182 = 30.77M`, `4.47/0.146 = 30.62M`, `3.75/0.122 = 30.74M`), and `2.70/30.68 = 8.8%` and `4.34/30.68 = 14.1%` match the UI bounds `[8.9-14.1]`. However, `3.14/30.68 = 10.2%`, whereas `3.41/30.68 = 11.11%`, suggesting `3.14` may be a digit transposition of `3.41`. Because total male deaths are not explicitly printed in the paper and `3.14` lies inside `[2.70, 4.34]`, this observation is not counted as a deterministic kernel failure.

## Limitations & Scope of Verdict

This audit checks internal conservation and interval containment in the JATS full text and Table 1. Raw GBD input sources (30,652 data sources) and appendix tables were not re-executed.
