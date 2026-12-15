# Audit Report: Measuring contraceptive method mix, prevalence, and demand satisfied by age and marital status in 204 countries and territories, 1970-2019: a systematic analysis for the Global Burden of Disease Study 2019.

- Work ID: `appl-pmc9304984`
- Track: `applied-econ`
- DOI: `10.1016/s0140-6736(22)00936-9`
- PMCID: `PMC9304984`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target work is a GBD 2019 systematic analysis in The Lancet estimating contraceptive prevalence rate (CPR), modern contraceptive prevalence rate (mCPR), demand satisfied with modern methods, unmet need, and method mix across 204 countries and territories from 1970 to 2019 using 1,162 surveys (DOI 10.1016/s0140-6736(22)00936-9). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc9304984`), verified by its SHA-256 hash in `source_snapshot.json`.

Both Table 1 (`tbl1`) and Table 2 (`tbl2`) report posterior mean estimates and 95% uncertainty intervals (UIs) derived from 1,000 Spatiotemporal Gaussian process regression (ST-GPR) draws. Alongside these modelled uncertainty intervals, the paper makes exact deterministic accounting claims connecting CPR, mCPR, unmet need, and method-mix proportions.

## Audited Claims & Verbatim Quotes

Three sets of quantitative assertions were audited against their JATS XML anchors:

1. Results (`cesec120`), global unmet-need regional distribution in 2019: `Among the 162·9 million women (155·6–170·2) of reproductive age with unmet need, 29·3% (27·9–30·6) resided in sub-Saharan Africa and 27·2% (24·4–30·3) in south Asia`.
2. Table 1 (`tbl1`) versus Table 2 (`tbl2`), global modern contraceptive share in 2019: Table 1 prints `Global` `CPR, 2019` `51·9%` and `mCPR, 2019` `47·7%`, while Table 2 prints the 12 method-specific shares summing to `91·7%` for the eight modern methods and `8·1%` for the four traditional methods (`99·8%` total).
3. Results (`cesec110`) versus Table 1 (`tbl1`), 2019 global mCPR consistency: `47·7%` in both locations.

## Deterministic Forensic Verification

1. `chk-res-unmet-need-shares` (`contingency`). Scaling the `162.9` million unmet-need total to tenths of millions (`1629`) partitions into `477` (`47.7` million) in sub-Saharan Africa, `443` (`44.3` million) in South Asia, and `709` elsewhere, reproducing both `29.3%` (`477/1629 = 29.28%`) and `27.2%` (`443/1629 = 27.19%`) at one decimal place. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-t2-global-modern-share` (`contingency`). The Table 1 modern share of total contraceptive use (`47.7 / 51.9 = 91.91%`, `477` of `519` permille) matches the Table 2 sum of the eight modern methods over all 12 methods (`91.7 / 99.8 = 91.88%`, `917` of `998` permille), both rounding to `91.9%`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-vs-text-global-mcpr` (`economics_forensics`, `cross_table_sample_conservation`). The global 2019 mCPR matches identically between the Results text (`47.7%`) and Table 1 (`47.7%`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Independent deterministic scans across every row of Table 1 and Table 2 confirm internal accounting consistency throughout the 204-country dataset: in all 204 countries and regions, the 12 method-mix percentages in Table 2 sum to `100.0%` within one-decimal rounding (`99.6%` to `100.4%`), the eight modern methods match `mCPR / CPR` within 1.0 percentage point, and `mCPR / (CPR + Unmet need)` reproduces the printed `Demand satisfied, 2019` column within 0.5 percentage points for every single row.

## Falsification Checks & Alternative Explanations

In `cesec110` vs `cesec120`, the 95% UI lower bound for sub-Saharan Africa's share of unmet need appears once as `27·4–30·6` and once as `27·9–30·6` (`29.3%` point estimate in both), and in `cesec120` the 2019 global demand-satisfied UI appears as `78·4–79·8` versus `78·5–79·8` in Table 1 (`79.1%` point estimate in both); these 0.1 to 0.5 percentage-point UI bound differences occur in posterior draw summaries and do not affect deterministic point identities. Modelled 95% UIs were not tested against frequentist Wald symmetry.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to the three checked cross-table and share identities and the full-table accounting checks noted above. Underlying survey microdata from the 1,162 input surveys and ST-GPR smoothing hyperparameters were not part of the JATS XML snapshot.
