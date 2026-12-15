# Audit Report: Global, regional, and national estimates and trends in stillbirths from 2000 to 2019: a systematic assessment

- Work ID: `psyc-pmc8417352`
- Track: `psych-behavior`
- DOI: `10.1016/s0140-6736(21)01112-0`
- PMCID: `PMC8417352`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target work is the UN Inter-agency Group for Child Mortality Estimation (UN IGME) systematic assessment of stillbirths across 195 countries from 2000 to 2019 by Hug and colleagues in The Lancet (DOI `10.1016/s0140-6736(21)01112-0`, PMCID `PMC8417352`, 408 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc8417352`), hashed in `source_snapshot.json`.

All numerical figures cited here are printed in the XML unless explicitly marked as derived. The dataset covers 2833 country-year stillbirth datapoints across 195 countries, analysed with a Bayesian hierarchical temporal sparse regression model reporting posterior medians and 90% uncertainty intervals (UIs). The XML contains one summary table (`tbl1`) and six figures. No figure images were read; all checks rely on printed prose and XML table cells.

## Audited Claims & Verbatim Quotes

Four deterministic count-conservation and share claims were audited:

1. Data-quality exclusion proportion (`cesec20`): `"Due to data quality concerns, 1302 (46·0%) of 2833 datapoints on stillbirths were excluded from the model"`.
2. Table 1 2019 stillbirth counts and global shares by World Bank 2020 income group (`tbl1`): Low income `532` thousand (`27·1%`), Lower-middle income `1111` thousand (`56·5%`), Upper-middle income `285` thousand (`14·5%`), and High income `38` thousand (`1·9%`) against the Global total of `1966` thousand (`100·0%`).
3. Table 1 2019 subregional stillbirth counts and shares (`tbl1`): Eastern and southern Africa `390` thousand (`19·8%`) and West and central Africa `466` thousand (`23·7%`) within Sub-Saharan Africa (`856` thousand), alongside Eastern Europe and central Asia `30` thousand (`1·5%`) and Western Europe `14` thousand (`0·7%`) within Europe and central Asia (`44` thousand).
4. Country-level 2000–2019 reduction partition (`abstract` and `Findings`): `"114 countries had an estimated decrease in stillbirth rate since 2000, with four countries having a decrease of at least 50·0%, 28 having a decrease of 25·0–49·9%, 50 having a decrease of 10·0–24·9%, and 32 having a decrease of less than 10·0%. For the remaining 81 countries, we found no decrease in stillbirth rate since 2000."`

## Deterministic Forensic Verification

Four `contingency` checks were run through the repository's forensic verification kernel:

1. `chk-data-exclusions` (`contingency`): Verified `[[1302, 1531]]` against total `2833` datapoints. The excluded share `1302/2833 = 45.96%` rounds to the printed `46.0%` at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-income-stillbirths-2019` (`contingency`): Verified `[[532, 1111, 285, 38]]` against the Global 2019 count of `1966` thousand. The four income groups sum exactly to `1966` (`100%`), and their unrounded shares (`27.06%`, `56.51%`, `14.50%`, `1.93%`) reproduce the printed `27.1%`, `56.5%`, `14.5%`, and `1.9%`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-subregion-counts-2019` (`contingency`): Verified `[[390, 466], [30, 14]]` against regional subtotals `856` and `44`, and against the Global denominator `1966`. Both subregional sums conserve their parent regions (`390 + 466 = 856`; `30 + 14 = 44`), and all four global shares (`19.84% -> 19.8%`, `23.70% -> 23.7%`, `1.53% -> 1.5%`, `0.71% -> 0.7%`) match at one decimal place. Verdict: `REPRODUCED_CLEAN`.
4. `chk-country-trend-partition` (`contingency`): Verified `[[4, 28, 50, 32, 81]]` against `195` modelled countries. The four reduction bands sum to `114`, and `114 + 81 = 195`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces each printed aggregate—datapoint exclusions, World Bank income totals, regional sub-aggregates, and country-level trend categories—through its deterministic conservation equation. For the seven top-level UNICEF regions in Table 1, the printed 2019 stillbirth counts sum to `856 + 105 + 651 + 213 + 83 + 13 + 44 = 1965` thousand against the Global `1966` thousand (`0.05%` rounding difference from summing integer-rounded thousands), and their printed global shares sum to `43.6 + 5.3 + 33.1 + 10.8 + 4.2 + 0.7 + 2.3 = 100.0%`. Similarly, 2000 income-group counts sum exactly to `2880` (`516 + 1759 + 554 + 51`), and 2010 counts sum to `2356` vs `2357` (one-thousand rounding difference).

## Falsification Checks & Alternative Explanations

Two methodological checks ruled out false-positive flags. First, all intervals in Table 1 and Results are explicitly disclosed 90% Bayesian uncertainty intervals estimated on the logarithmic scale (`The resulting UIs are not necessarily symmetrical around the point estimates, as stillbirth rates were estimated on the logarithmic scale`), so log-midpoint symmetry tests do not apply. Second, small differences between percentage decreases implied by printed 1-decimal rates (such as North America `3.3` to `3.0` yielding `9.1%` vs printed `9.8%`) are consistent with computation from unrounded posterior medians prior to table rounding.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers only the four audited count-conservation and share checks on the printed XML aggregates. The underlying UN IGME Bayesian hierarchical spline model, country-level input datasets, and appendix tables were not re-executed from raw country-year observations.
