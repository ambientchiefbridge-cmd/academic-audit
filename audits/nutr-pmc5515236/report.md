# Audit Report: Global, regional, and national levels and trends in maternal mortality between 1990 and 2015, with scenario-based projections to 2030: a systematic analysis by the UN Maternal Mortality Estimation Inter-Agency Group

- Work ID: `nutr-pmc5515236`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(15)00838-7`
- PMCID: `PMC5515236`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2016 UN MMEIG maternal mortality systematic analysis published in *The Lancet* (DOI `10.1016/s0140-6736(15)00838-7`), evaluated under the nutrition-epi track. The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc5515236`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study applies a Bayesian hierarchical time-series model (BMat) via JAGS 3.3.0 MCMC to 183 countries from 1990 to 2015 and constructs two 2030 projection scenarios. Because the paper uses disclosed Bayesian posterior medians and 80% uncertainty intervals (`80% UI`), no MCMC interval is tested as a frequentist log-ratio confidence interval.

## Audited Claims & Verbatim Quotes

Two quantitative claims were audited through deterministic checks, and additional cross-table discrepancies were documented. In Table 4 (`Overview of data inputs used in the maternal mortality model`), the four source categories list `# records` as `2025`, `224`, `178`, and `181` (printed `All: 2608 records`) and `# country-years` as `2025`, `364`, `206`, and `1038` (printed `All: 3634`, echoed in Methods as `3634 country-years`). In Results, 2015 maternal deaths in Sub-Saharan Africa are reported as `201,000` (`66.3%`) of `303,000` global maternal deaths.

## Deterministic Forensic Verification

Two deterministic contingency checks were executed by the repository verification kernel.

1. `chk-t4-country-years-sum` (contingency): Summing the four `# records` entries (`2025 + 224 + 178 + 181`) gives `2,608`, matching the printed `2608`. Summing the four `# country-years` entries (`2025 + 364 + 206 + 1038`) gives `3,633`, which contradicts the printed `3634` total in both Table 4 and Methods. Verdict: contingency margin impossibility.
2. `chk-r-ssa-share-2015` (contingency): Dividing Sub-Saharan Africa's 2015 point estimate (`201,000`) by global maternal deaths (`303,000`) gives `66.3366%`, reproducing the printed `66.3%` at 1 decimal. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification mechanism diagram](diagrams/mechanism.svg)

In Table 4, the 1-country-year discrepancy (`3,633` vs `3,634`) arises from an exact integer sum mismatch across the four mutually exclusive rows (`A. VR`, `B. Specialized studies`, `C. Other sources - reporting on maternal mortality`, and `D. Other sources - reporting on pregnancy-related mortality`). A separate, more pronounced display error appears in Table 6 (`Overview of projections of MMR and maternal deaths for 2030`), where the 11 regional data rows are permuted relative to the region names: `Sub-Saharan Africa` (which had `201,000` maternal deaths and MMR `546` in 2015) is printed with Scenario 1 MMR `43` and `3,900` deaths in 2030, whereas `Eastern Asia` (which had a `5.0%` annual rate of reduction from 1990 to 2015) is printed with MMR `359` and `162,000` deaths (`72%` of global 2030 deaths), and `Developed regions` (`2015` MMR `12`) is printed as `21` while `Caribbean` is printed as `8`.

## Falsification Checks & Alternative Explanations

Table 4 has no footnote explaining rounding, deduplication, or overlap between country-year categories, and the `3634` figure is repeated verbatim in Methods (`resulting in a database with 2608 records that refer to 3634 country-years of information in total`). In addition to Table 4 and Table 6, two uncounted text discrepancies were observed: (a) Results states `"there are 10 countries with an MMR of 5 or less"` before listing 12 countries in parentheses (Austria, Belarus, Czech Republic, Finland, Greece, Iceland, Italy, Kuwait, Norway, Poland, Spain, and Sweden); and (b) Results states a Scenario 1 global MMR of `161` and regional range `8 to 357` whereas Table 6 prints `162` and `8` to `359`. Note that `ARR 1.8 (0.0 to 3.1)` in Results is a linear-scale Bayesian annual rate of reduction and was properly excluded from multiplicative ratio checks.

## Limitations & Scope of Verdict

The confirmed verdict rests deterministically on the Table 4 country-year sum discrepancy (`3,633` vs `3,634`), supplemented by the documented Table 6 regional label misalignment and Results prose discrepancies. The underlying 1990–2015 BMat estimates and web appendix country tables were not re-estimated from raw JAGS code.
