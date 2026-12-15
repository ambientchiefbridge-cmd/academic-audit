# Audit Report: Fatal police violence by race and state in the USA, 1980–2019: a network meta-regression

- Work ID: `nutr-pmc8485022`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01609-3`
- PMCID: `PMC8485022`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a network meta-regression and spatiotemporal modelling study published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)01609-3`, PMCID `PMC8485022`). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc8485022`), recorded with its SHA-256 digest in `source_snapshot.json`. No clinical trial registration applies because this is an observational vital-registration and open-source database synthesis across all 50 US states and Washington, DC from 1980 to 2019.

Using `The Counted` (2015-2016) as the reference dataset, the authors applied network meta-regression to quantify under-reporting in the US National Vital Statistics System (NVSS), `Fatal Encounters`, and `Mapping Police Violence`, and fitted Poisson regression with spatiotemporal Gaussian process regression to produce corrected estimates with 95% uncertainty intervals (UIs). All values reported here are taken directly from the JATS full text unless labelled as derived.

## Audited Claims & Verbatim Quotes

Three deterministic proportion checks were run on the NVSS misclassification counts and percentages reported in the Results (`cesec100`).

1. All-race 1980-2018 misclassification: `the NVSS did not report 17 100 deaths (95% UI 16 600-17 600) out of 30 800 deaths (30 300-31 300) that we estimated, accounting for 55·5% (54·8-56·2)`.
2. Single-year 2018 misclassification: `there were 642 deaths (596-690) missing out of 1240 total estimated deaths (1190-1290) in our analysis, which is a misclassification of 51·8% (50·0-53·7)`.
3. Non-Hispanic other races 1980-2018 misclassification: `281 deaths (226-346) out of an estimated 861 (806-925) for non-Hispanic other races, which is 32·6% (28·1-37·4) misclassified`.

## Deterministic Forensic Verification

1. `chk-nvss-misclass-overall` (`contingency`). Dividing `17 100` unreported deaths by `30 800` estimated deaths yields `55.519%` (derived), reproducing the printed `55.5%` at one decimal place (`17 100 + 13 700 = 30 800`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-nvss-misclass-2018` (`contingency`). Dividing `642` unreported deaths in 2018 by `1240` estimated deaths yields `51.774%` (derived), reproducing the printed `51.8%` at one decimal place (`642 + 598 = 1240`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-nvss-misclass-other-races` (`contingency`). Dividing `281` unreported deaths among non-Hispanic other races by `861` estimated deaths yields `32.636%` (derived), reproducing the printed `32.6%` at one decimal place (`281 + 580 = 861`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All three checks verify direct percentage-from-count consistency at one decimal place. Across the four racial and ethnic strata for 1980-2018, the printed three-significant-digit subgroup counts also sum consistently to the overall 1980-2018 estimates: missing NVSS deaths (`5670 + 8540 + 281 + 2580 = 17 071`, rounding to `17 100`) and total estimated deaths (`9540 + 15 200 + 861 + 5170 = 30 771`, rounding to `30 800`). Similarly, for 1980-2019 overall, male (`30 600`) and female (`1420`) deaths sum to `32 020` (printed `32 000`), and in 2019, male (`1140`) and female (`53`) deaths sum to `1193` (printed `1190`).

## Falsification Checks & Alternative Explanations

Subgroup misclassification percentages for non-Hispanic Black (`5670 / 9540 = 59.43%` vs printed `59.5%`), non-Hispanic White (`8540 / 15 200 = 56.18%` vs printed `56.1%`), Hispanic (`2580 / 5170 = 49.90%` vs printed `50.0%`), and non-Hispanic Indigenous (`63 / 289 = 21.80%` vs printed `21.6%`) differ by `0.07` to `0.20` percentage points when recomputed from the printed three-significant-digit rounded counts rather than unrounded posterior draws, which is expected when both numerator and denominator are independently rounded to three significant figures.

One minor text discrepancy was seen and not counted: for the percentage increase in the overall age-standardised mortality rate from the 1980s (`0.25`) to the 2010s (`0.34`), the Abstract reports `38.4% (32.4-45.1)`, whereas the Results (`cesec100`) report `38.4% (33.4-45.1)`, differing by one digit (`32.4` vs `33.4`) in the 95% UI lower bound. Because the underlying posterior draws are not printed in the JATS XML, this lower-bound discrepancy cannot be resolved from the main text alone.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the three printed NVSS misclassification percentage checks in `proof.json`. It does not re-run the external network meta-regression or spatiotemporal Gaussian process regression models, verify the state-level estimates shown only in Figures 1-5, or audit the online appendix.
