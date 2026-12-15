# Audit Report: Global, regional, and subregional classification of abortions by safety, 2010-14: estimates from a Bayesian hierarchical model

- Work ID: `nutr-pmc5711001`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)31794-4`
- PMCID: `PMC5711001`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2017 World Health Organization and Guttmacher Institute study published in *The Lancet* (DOI `10.1016/s0140-6736(17)31794-4`), evaluated under the nutrition-epi track. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc5711001`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study applies a Bayesian hierarchical regression model fitted via Markov chain Monte Carlo in JAGS 4.2 to 150 empirical data points from 61 countries to classify annual abortions across 182 UN DESA countries and regions during 2010-14 into three safety categories: safe, less safe, and least safe. Because the study reports Bayesian posterior medians and 90% uncertainty intervals (`90% UI`) rather than frequentist log-ratio confidence intervals, no `90% UI` is evaluated under symmetric log-ratio assumptions. Note that the JATS XML includes the note `"This online publication has been corrected. The corrected version first appeared at thelancet.com on October 9, 2017"`; all checks in this audit evaluate the exact figures present in the canonical PMC XML.

## Audited Claims & Verbatim Quotes

Three quantitative claims were audited through deterministic checks anchored to Table 1, Table 2, and Methods. First, in Table 1 (`Distribution of the annual number of safe, less-safe, and least-safe abortions by UN DESA, Population Division region for the period 2010-14`), the row for Africa reads `"Africa 6 860 000 2 010 000 24·4% (18·6-33·6) 2 280 000 27·6 (21·2-37·0) 3 950 000 48·0 (36·5-52·9) 6 230 000 75·6 (66·4-81·4)"`. Second, the Caribbean subregion row in Table 1 reads `"Caribbean 519 000 132 000 25·4% (6·7-47·6) 258 000 49·6 (23·8-64·9) 129 000 24·9 (15·1-40·8) 387 000 74·6 (52·4-93·3)"`. Third, Methods state `"We analysed data from 182 countries and regions listed by the UN Department of Economic and Social Affairs (UN DESA), Population Division"`, while Table 2 lists World Bank income-level sample counts `"Low-income countries (n=31)"`, `"Lower-middle-income countries (n=51)"`, `"Upper-middle-income countries (n=52)"`, and `"High-income countries (n=48)"`.

## Deterministic Forensic Verification

Three deterministic checks were executed by the repository verification kernel.

1. `chk-t1-africa-total-mismatch` (contingency): Summing Africa's three printed safety categories (`2 010 000 + 2 280 000 + 3 950 000`) yields `8 240 000`, which also equals Safe plus Unsafe (`2 010 000 + 6 230 000 = 8 240 000`) and the sum of Africa's five subregional totals (`2 650 000 + 1 020 000 + 1 920 000 + 2 140 000 + 510 000 = 8 240 000`). The printed total of `6 860 000` is `1 380 000` (`16.75%`) lower than `8 240 000`. Furthermore, dividing the category counts by `6 860 000` would produce `29.30%`, `33.24%`, and `57.58%`, whereas dividing by `8 240 000` produces `24.39%`, `27.67%`, and `47.94%`, matching the printed `24.4%`, `27.6%`, and `48.0%`. Verdict: contingency margin impossibility.
2. `chk-t1-caribbean-clean` (contingency): For the Caribbean subregion, `132 000 + 258 000 + 129 000 = 519 000`, matching the printed total exactly, and `132 000 / 519 000 = 25.43%` and `129 000 / 519 000 = 24.86%` match the printed `25.4%` and `24.9%`. Verdict: clean.
3. `chk-t2-income-countries-182` (supplement conservation): The four World Bank income-level country counts in Table 2 (`31 + 51 + 52 + 48`) sum to `182`, matching the `182` countries stated in Methods. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

Across the 23 regional and subregional rows in Table 1, every row except Africa satisfies `Safe + Less-safe + Least-safe = Total` within the table's stated rounding step (to the nearest `100 000` above `10 million`, `10 000` above `1 million`, `1000` above `100 000`, and `100` above `10 000`). For Africa, replacing the printed `6 860 000` cell with `8 240 000` (consistent with the `8.2 million` annual abortions in Africa for 2010-14 reported in the underlying incidence study cited as reference 11) resolves four simultaneous discrepancies: the horizontal category sum (`2 010 000 + 2 280 000 + 3 950 000 = 8 240 000`), the Safe plus Unsafe sum (`2 010 000 + 6 230 000 = 8 240 000`), the vertical sum of Africa's five subregions (`8 240 000`), and the denominator of all four printed Africa proportions (`24.4%`, `27.6%`, `48.0%`, and `75.6%`).

## Falsification Checks & Alternative Explanations

We checked the Table 1 footnote (`*Data are median`), which explains small sub-1% differences when summing medians across subregions (for example, Asia's four subregions sum to `35 510 000` against Asia's printed `34 500 000`, and Asia's printed safe proportion is `62.1%` against `21 000 000 / 34 500 000 = 60.87%`, so Asia was not flagged). However, posterior median aggregation cannot explain a `1 380 000` (`20.1%`) gap between Africa's printed total (`6 860 000`) and both the exact sum of its own category counts (`8 240 000`) and the exact denominator of all four printed percentages (`8 240 000`). A separate minor count difference was observed in Table 2, where the three legal-status categories sum to `62 + 62 + 57 = 181` countries (one fewer than the `182` countries in the income-level grouping), which was not flagged because one territory may lack UN DESA legal classification.

## Limitations & Scope of Verdict

The confirmed verdict rests solely on the deterministic Table 1 arithmetic and percentage-denominator mismatch in the Africa row (`6 860 000` vs `8 240 000`). The underlying Bayesian hierarchical MCMC model in JAGS, country-level appendix estimates, and subregional case fatality rate calculations were not re-estimated.
