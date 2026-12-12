# Audit Report: Hemani, Tilling, & Davey Smith (2017), PLOS Genetics (`appl-pmc5711033`)

Verdict: `FINDING_CONFIRMED` (`UNDECLARED_SUBSET_DEPENDENCE`)

## Target Work & Canonical Source Anchors

- Title: Orienting the causal relationship between imprecisely measured traits using GWAS summary data
- Authors: Gibran Hemani (ORCID `0000-0003-0920-1055`, corresponding), Kate Tilling (ORCID `0000-0002-1010-8926`), George Davey Smith (ORCID `0000-0002-1407-8314`)
- Affiliation: University of Bristol (ROR `0524sp257`) and MRC Integrative Epidemiology Unit (ROR `030qtrs05`)
- Handling Editor: Jun Li (PLOS Genetics)
- Timeline: Received `2017-03-21`; Accepted `2017-10-18`; Published `2017-11-17` (turnaround `211` days)
- Identifiers: DOI `10.1371/journal.pgen.1007081`; PMCID `PMC5711033`; PMID `29149188`; OpenAlex `W2770598799`
- Canonical XML SHA-256 (`PMC5711033`): `4b2bebca487573d65e94be772b0e2281e2777c86d6829a354a396699708e3497`
- Post-publication Correction: DOI `10.1371/journal.pgen.1007149` (`PMC5747422`, published `2017-12-29`, SHA-256 `a667bb27b9b0d597cca485d7a91e47335cbcd0d30cb7cca7c64937cf7d09734d`) updated Reference 36 only and made no changes to Section 2.4, Figure 4, or S2 Text.
- Companion Code Repository: `https://github.com/explodecomputer/causal-directions` (`scripts/mr_directionality_analysis.R`, `docs/manuscript.Rmd`, `docs/s2text.Rmd`)
- Primary Open Datasets (CC BY 4.0 from Shakhbazov et al. 2016, `PMC4822256`, DOI `10.1186/s12864-016-2498-4`): `data/shakhbazov_moesm16.csv` (SHA-256 `1fead3465798e2d8f9ec9b2d5ae7380aa9ca2bb7235789c15e101704907914be`, 916 QTL rows, 458 unique probe pairs) and `data/shakhbazov_moesm8.csv` (SHA-256 `688ff5665050318f1a022f252cd60ddc907ccf0fa66e991583759e2180033b81`, 3,321 correlation rows)

Priority scoring linked `appl-pmc5711033` through shared senior author George Davey Smith and University of Bristol affiliation to prior confirmed audits `appl-pmc8159796` (DOI `10.1007/s10654-021-00757-1`, `CONTINGENCY_MARGIN_IMPOSSIBILITY` and `REGRESSION_CI_STAT_IMPOSSIBILITY`) and `appl-pmc8546498` (DOI `10.1136/bmj.n2233`, `REGRESSION_CI_STAT_IMPOSSIBILITY`), as well as same-institution audit `nutr-pmc2020496` (DOI `10.1371/journal.pmed.0040297`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`) and same-journal audit `ml-pmc13012505` (DOI `10.1371/journal.pgen.1012091`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`).

## Audited Claims & Verbatim Quotes

Three quantitative claims in `PMC5711033` diverge from the literal methods and stated parameter specifications when re-executed against the bundled Shakhbazov datasets and S2 Text analytical equations:

1. Reliability quantile interval (`//body/sec[2]/sec[4]/p[1]`):

> The median reliability (R) of the 458 tests was 3.92 (5%-95% quantiles 1.08-37.11).

2. Negative-effect odds ratio and directionality (`//body/sec[2]/sec[4]/p[3]`):

> We also observed that for associations where methylation caused gene expression the causal effect was more likely to be negative than for the associations where gene expression caused methylation (OR = 0.61 (95% CI 0.36-1.03), Fig 6c)

3. Figure 4a benchmark reliability (`//fig[@id='pgen.1007081.g004']/caption/p`):

> A measure of reliability, therefore, is the ratio of the negative and positive volumes of the total space bound by the blue and black surfaces, R = V z >= 0 - V z < 0 . In this case, where rho g , x 2 = 0 . 01 and rho x , y 2 = 0 . 1 , the R = 4.40, which means that 4.40 times as much of the possible measurement error values are in support of the x -> y direction of causality than y -> x .

The remaining empirical summary metrics in Section 2.4 (`//body/sec[2]/sec[4]/p[1]` and `p[2]`) serve as reproduced control anchors: `458` unique CpG-expression associations (`p = 1.3 x 10^-5`), median reliability `R = 3.92`, and correlation `r = 0.45` between absolute MR and observational effect correlations.

## Deterministic Forensic Verification

Running `repro.py` in the offline isolated Python sandbox against `data/shakhbazov_moesm16.csv` and `data/shakhbazov_moesm8.csv` separates exact clean controls from three code-versus-prose divergences:

| Check ID | Target Statistic | Published | Literal Declared Spec | Companion Code Spec | Outcome |
| --- | --- | --- | --- | --- | --- |
| `chk-binom-median-corr-control` | Median `R` across `n = 458` (`276` vs `182`) | `3.92` (`p = 1.3e-5`, `r = 0.45`) | `3.9204` (`p = 1.301e-5`, `r = 0.4539`) | `3.9204` (`n = 420, 862`) | `REPRODUCED_CLEAN` |
| `chk-reliability-quantiles-5-95` | Reliability upper quantile (`5%-95%`) | `37.11` (`1.08-37.11`) | `26.5458` (`1.1944-26.5458`) | `37.1127` (`1.0790-37.1127`) | `UNDECLARED_SUBSET_DEPENDENCE` |
| `chk-negative-effect-or-subset-inversion` | Negative-effect OR (`M->E` vs `E->M`) | `0.61` (`0.36-1.03`) | `1.5923` (`1.055-2.402`, `p = 0.0210`) | `0.6104` (`n = 307`, `p = 0.0561`) | `UNDECLARED_SUBSET_DEPENDENCE` |
| `chk-fig4a-sensitivity-r-double-sqrt` | Fig 4a reliability at `rho^2 = 0.01, 0.1` | `4.40` | `6.3800` | `4.3989` | `UNDECLARED_SUBSET_DEPENDENCE` |
| `chk-or-ci-log-symmetry` | CI symmetry `ln(0.61)` in `n = 307` | `0.61 (0.36-1.03)` | `ln(0.61) = -0.4943` | Exact Fisher CI `0.3622-1.0297` | `REPRODUCED_CLEAN` |

Using exact F-distribution inversion (`betaincinv` matching R `qf(p, 1, n - 1, low=FALSE)`), all `458` deduplicated pairs (`276` Methylation to Expression, `182` Expression to Methylation) yield exact two-sided binomial `p = 1.3009e-05` and median `R = 3.9204`. Under the declared `5%` and `95%` quantiles (`q = 0.05, 0.95`), the interval is `1.1944` to `26.5458`, so the published upper bound `37.11` is inflated by `10.56` reliability units (`+39.8%`).

Across all `458` pairs, negative causal estimates occur in `193/276` (`69.93%`) Methylation to Expression pairs versus `108/182` (`59.34%`) Expression to Methylation pairs (`OR = 1.5923`, 95% CI `1.055-2.402`, exact Fisher `p = 0.0210`). Regression CI consistency confirms `(0.36, 1.03)` is arithmetically log-symmetric around `ln(0.61) = -0.4943` and matches `n = 307` (`[[61, 142], [43, 61]]`).

![Specification and Subsetting Divergence Map](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting `scripts/mr_directionality_analysis.R` identifies the exact code mechanism behind each discrepancy:

1. Quantile label mismatch (lines 896-897): The prose labels the spread `5%-95% quantiles`, whereas R executes `quantile(temp$reliability, c(0.025))` and `c(0.975)` (`2.5%-97.5%`), shifting the upper bound from `26.55` to `37.11`.
2. Undisclosed subsetting plus alphabetical OR inversion (lines 861-866): Calling `shakhtest2 <- fisher.test(table(sign(mr_eff[real_index & dir_p < 0.05]), dir[real_index & dir_p < 0.05]))` excludes `151` of `458` pairs (`33.0%`) whose Steiger direction p-value meets or exceeds `0.05` (leaving `n = 307` and moving two-sided Fisher `p` from `0.0210` to `0.0561`). Within `n = 307`, negative estimates remain higher in Methylation to Expression (`142/203 = 69.95%`) than Expression to Methylation (`61/104 = 58.65%`), giving direct negative OR `1.6383` (95% CI `0.971-2.761`). Because R orders row `-1` before `+1` and `"Expression causes Methylation"` before `"Methylation causes Expression"`, `fisher.test()` returns the reciprocal `0.6104` (95% CI `0.3622-1.0297`). Meanwhile Figure 6c (line 953) plots a third undisclosed cutoff `dir_p < 1 / 458` (`n = 243`).
3. Double square-root bug and formula inversion in Figure 4a (lines 1011-1014): Calling `mr_steiger(get_p_from_r2n(sqrt(0.01), 10001), get_p_from_r2n(sqrt(0.01 * 0.1), 10001), ...)` passes `sqrt(r^2)` into a variance-explained argument before `get_r_from_pn()` applies another `sqrt()`, evaluating `rho_{g,x}^2 = 0.10` (`R = 4.3989`) instead of stated `rho_{g,x}^2 = 0.01` (`R = 6.3800`, `-31.0%`). Both the Figure 4 caption and S2 Text also write `V_{z>=0} / -V_{z<0}` (`0.2273`), the reciprocal of the ratio `-V_{z<0} / V_{z>=0}` (`4.3989`) evaluated in code line 93.

## Falsification Checks & Alternative Explanations

Three alternative explanations were tested against the raw source files and code:

1. Alternative sample sizes from `MOESM8_ESM.csv`: Unlike `mr_directionality_analysis.R` line 793 (hardcoded `n_exp = 420`, `n_out = 862`), `MOESM8_ESM.csv` lists varying `sam_size` values (up to `422`). Re-running `R` quantiles using `n_exp = 422` gives `26.55` for the 95th percentile, leaving the `2.5%-97.5%` mismatch intact.
2. Probe-pair deduplication ties: `MOESM16_ESM.csv` contains 91 probe pairs with multiple SNPs; sorting by `PVALUE_expr` breaks only 3 ties with differing `PVALUE_meth` and matches R `order()` row stability without altering any headline figure.
3. F-distribution degrees of freedom: Replacing `df2 = n - 1` (`qf(p, 1, n - 1)`) with `df2 = n - 2` alters `R` quantiles only in the fourth decimal place and leaves every discrepancy unchanged.

## Limitations & Scope of Verdict

This audit evaluates the published two-sample empirical re-analysis (`n = 458` probe pairs), Figure 4a worked benchmark, and S2 Text analytical equations using open summary CSVs and author R scripts. Simulation outputs stored in precomputed `.RData` archives (`20141114.RData`, `mr_directionality_20160211.RData`, `mr_directionality_20170126.RData`) were not executed under the Python-only sandbox policy. All findings are strictly computational and technical; no assertion is made about author intent, and the core two-sample binomial test (`p = 1.30e-05`) and median reliability (`R = 3.92`) reproduce cleanly.

## License & AI-Assistance Disclosure

All structured verification records, JSON artifacts, Markdown reports, and SVG diagrams in this audit bundle are dedicated under `CC0-1.0`. The reproduction script (`repro.py`) and deterministic verification tooling are licensed under `Apache-2.0`. Bundled CSV extracts (`data/shakhbazov_moesm16.csv` and `data/shakhbazov_moesm8.csv`) originate from CC BY 4.0 supplementary files published by Shakhbazov et al. (2016). Forensic extraction, sandboxed re-execution, and report drafting were assisted by `antigravity-hourly`, with every quoted anchor, hash, and numerical check verified deterministically.
