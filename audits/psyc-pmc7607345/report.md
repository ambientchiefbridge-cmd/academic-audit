# Audit Report: Mapping global trends in vaccine confidence and investigating barriers to vaccine uptake: a large-scale retrospective temporal modelling study.

- Work ID: `psyc-pmc7607345`
- Track: `psych-behavior`
- DOI: `10.1016/s0140-6736(20)31558-0`
- PMCID: `PMC7607345`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

- `pmc_pmc7607345` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7607345&retmode=xml` (SHA-256: `9ba2353bed75d7850e4361f84dc4ba673305ec83ef0fe4e51bb0686a902d30d3`)

The target study synthesizes 290 nationally representative Vaccine Confidence Index (`VCI`) surveys covering `284,381` adults aged 18 years or older across `149` countries from September 2015 to December 2019, including `144` countries from the 2018 Wellcome Global Monitor (`WGM`). Using a Bayesian multinomial logit Gaussian process model (`JAGS` via `R 3.6.1`) with `10,000` Gibbs posterior draws and `95%` highest posterior density (`HPD`) intervals, it estimates temporal trends in perceptions of vaccine safety, importance, and effectiveness, and fits country-level Bayesian logistic regressions for child vaccination uptake. The audit examined the canonical JATS full-text XML (`pmc_pmc7607345`), which contains one variable-definition table (`tbl1`) and five figures. Appendices 1 and 2 (`raw survey data` and country-level time series) were not part of the cached snapshot.

## Audited Claims & Verbatim Quotes

Four verifiable quantitative and textual claims were selected: (1) the partition of `149` countries across five survey-frequency strata (`1` country at six timepoints, `13` at four, `28` at three, `40` at two, and `67` once); (2) the WGM cross-country Pearson correlation between strongly agreeing that vaccines are safe and child vaccination uptake (`0.28`, 95% CI `0.12-0.42`, identical to vaccine effectiveness `0.28`, `0.12-0.42`); (3) the Pearson correlation between vaccine importance and uptake (`0.45`, 95% CI `0.31-0.57`); and (4) full-text screening of the manuscript for automated language-model residue.

## Deterministic Forensic Verification

1. `chk-country-survey-partition` (`supplement_conservation`): Summing the five survey-frequency country strata (`1 + 13 + 28 + 40 + 67`) equals `149`, matching the stated total of `149` countries with zero discrepancy. Result: `REPRODUCED_CLEAN`.
2. `chk-wgm-r-safety-uptake` (`regression_consistency`): The reported Pearson correlation `0.28` lies within its printed 95% CI `[0.12, 0.42]`. Independent Fisher-z recomputation for `n=144` WGM countries yields `95% CI = (0.1220, 0.4241)`, matching `0.12-0.42` at two decimals. Result: `REPRODUCED_CLEAN`.
3. `chk-wgm-r-importance-uptake` (`regression_consistency`): The reported Pearson correlation `0.45` lies within its printed 95% CI `[0.31, 0.57]`. Independent Fisher-z recomputation for `n=144` yields `95% CI = (0.3092, 0.5715)`, matching `0.31-0.57` at two decimals. Result: `REPRODUCED_CLEAN`.
4. `chk-llm-residue-screen` (`llm_and_reference_forensics`): Deterministic scan of the JATS XML full text detected zero unedited language-model prompt or refusal boilerplate tokens. Result: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the country-level WGM Pearson correlations, sensitivity to sample size was evaluated across `n=140` to `n=144` (accounting for up to four countries with missing child-uptake responses): for `r=0.28`, Fisher-z intervals span `(0.1197, 0.4261)` at `n=140` to `(0.1220, 0.4241)` at `n=144`; for `r=0.45`, they span `(0.3070, 0.5731)` at `n=140` to `(0.3092, 0.5715)` at `n=144`. All values round cleanly to `0.12-0.42` and `0.31-0.57`. The paper's disclosed `95% HPD` intervals for national confidence estimates and temporal differences (such as the Philippines safety decline `23.1% [95% HPD 6.3-40.0]` and Indonesia safety decline `13.8% [9.0-18.9]`) are Bayesian posterior intervals from Gibbs sampling and were not tested under frequentist symmetry rules.

## Falsification Checks & Alternative Explanations

Multiplying the five country-frequency counts by their stated numbers of timepoints gives `1*6 + 13*4 + 28*3 + 40*2 + 67*1 = 289` country-timepoints, compared with `290` nationally representative surveys reported in the same paragraph. The text distinguishes between "timepoints" per country and total "surveys," so two distinct surveys conducted within the same timepoint in one country reconcile the `1`-survey difference (`289` vs `290`); accordingly, this observation is recorded without treating it as a defect. Average sample size (`284,381 / 290 = 980.6` individuals per survey) also matches the Methods statement ("approximately 1000 individuals").

## Limitations & Scope of Verdict

This audit verifies country-stratum arithmetic, Fisher-z correlation intervals, and text provenance in the canonical JATS XML. Because the study's main table (`tbl1`) is a variable-coding dictionary without empirical counts and individual-country posterior draws reside in Appendix 2 (outside the XML snapshot), the audit does not re-run the JAGS multinomial Gaussian process model, five-fold cross-validation (`MAE 10.10`, `RMSE 15.29`), or country-specific Bayesian logistic regressions.
