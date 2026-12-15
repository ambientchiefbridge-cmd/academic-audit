# Audit Report: Nations within a nation: variations in epidemiological transition across the states of India, 1990-2016 in the Global Burden of Disease Study

- Work ID: `nutr-pmc5720596`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)32804-0`
- PMCID: `PMC5720596`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2017 India State-Level Disease Burden Initiative systematic analysis published in *The Lancet* (DOI `10.1016/s0140-6736(17)32804-0`), evaluated under the nutrition-epi track. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc5720596`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study disaggregates GBD 2016 mortality, YLL, YLD, DALY, and risk-factor estimates across 31 geographical units in India from 1990 to 2016 and groups states into four epidemiological transition level (ETL) strata. All tabular uncertainty intervals in Tables 1, 2, and 3 are Bayesian `95% UI` bounds and were not subjected to frequentist log-ratio symmetry tests.

## Audited Claims & Verbatim Quotes

Five partition conservation checks were anchored to Table 1 and Table 2. In Table 1, the column headers list the percentage of total deaths in each of four mutually exclusive age bands (`0-14 years`, `15-39 years`, `40-69 years`, and `>=70 years`) for each ETL group. For the Higher-middle ETL group (`ratios 0·31-0·40`), the header reads `"All ages 0-14 years (6·9% of total deaths) 15-39 years (11·5% of total deaths) 40-69 years (51·7% of total deaths) ≥70 years (40·0% of total deaths)"`. The comparator headers for the Low, Lower-middle, and High ETL groups report `14·2%`, `11·8%`, `38·6%`, `35·4%`; `10·5%`, `12·0%`, `39·6%`, `37·9%`; and `4·1%`, `9·1%`, `41·0%`, `45·8%`. In Table 2, the all-India all-ages shares for the three top-level GBD cause categories read `27·5%` (CMNNDs), `61·8%` (NCDs), and `10·7%` (Injuries). Separately, in Results (`cesec90`), the text states `"A significant inverse relationship existed between the epidemiological transition ratio and the SDI of the states, with a correlation coefficient of −5·82 in 1990 and −1·81 in 2016."`

## Deterministic Forensic Verification

Five deterministic `supplement_conservation` checks (expressed in tenths of a percent against `1000` per mille = `100.0%`) were executed by the verification kernel.

1. `chk-t1-higher-mid-age-shares` (supplement conservation): The Higher-middle ETL age-group shares (`69 + 115 + 517 + 400`) sum to `1101` tenths of a percent (`110.1%`), exceeding `1000` (`100.0%`) by `101` tenths (`+10.1` percentage points). Verdict: supplement conservation anomaly.
2. `chk-t1-low-etl-age-shares` (supplement conservation): Low ETL age-group shares (`142 + 118 + 386 + 354`) sum to `1000` (`100.0%`). Verdict: clean.
3. `chk-t1-lower-mid-etl-age-shares` (supplement conservation): Lower-middle ETL age-group shares (`105 + 120 + 396 + 379`) sum to `1000` (`100.0%`). Verdict: clean.
4. `chk-t1-high-etl-age-shares` (supplement conservation): High ETL age-group shares (`41 + 91 + 410 + 458`) sum to `1000` (`100.0%`). Verdict: clean.
5. `chk-t2-india-all-ages-causes` (supplement conservation): All-India top-level cause shares (`275 + 618 + 107`) sum to `1000` (`100.0%`). Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Because every disease category's `All ages` death share equals the death-weighted average of its four age-group shares, the true weights can be tested against all 24 disease rows in Table 1. For the Low, Lower-middle, and High ETL groups, the printed weights reconstruct every `All ages` figure with maximum absolute errors of `0.06`, `0.05`, and `0.07` percentage points, respectively. For the Higher-middle ETL group, applying the printed weights (`0.069, 0.115, 0.517, 0.400`) yields `75.73%` for NCDs (printed `67.9%`, error `7.83` points) and `38.05%` for cardiovascular diseases (printed `34.1%`, error `3.95` points). Substituting `41.6%` (`100.0 - 6.9 - 11.5 - 40.0 = 41.6%`) reduces the maximum error across all 24 rows from `7.83` to `0.07` percentage points (`67.93%` for NCDs, `34.08%` for cardiovascular diseases, `20.94%` for CMNNDs, `11.18%` for injuries). This proves the `51.7%` cell is a 10-percentage-point print error for `41.6%` (or `41.7%` unrounded).

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes (`Data are % (95% uncertainty interval). ETL=epidemiological transition level. NA=not applicable. *Epidemiological transition ratios for ETL group.`) and all 20 data columns of Table 1 and all 5 data columns of Table 2: every column's disease shares internally sum to `100.0%` (`99.9%` to `100.1%`), confirming no overlapping age bands or missing-data exclusions exist. Separately, the Results sentence reporting `"a correlation coefficient of −5·82 in 1990 and −1·81 in 2016"` is mathematically impossible for a Pearson correlation (`|r| <= 1`); Discussion later refers to `"the slope of this association"` (and states it `"reduced by about half"` when `-1.81 / -5.82 = 0.31`, a `69%` reduction), indicating that unstandardized regression slopes were mislabeled as correlation coefficients in Results.

## Limitations & Scope of Verdict

The confirmed verdict rests deterministically on the Table 1 Higher-middle ETL age-group share sum (`110.1%` vs `100.0%`), reinforced by the uncounted Results correlation-versus-slope mislabeling. The underlying state-level GBD 2016 models, appendix tables, and figure values were not re-estimated.
