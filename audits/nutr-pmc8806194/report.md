# Audit Report: Pandemic preparedness and COVID-19: an exploratory analysis of infection and fatality rates, and contextual factors associated with preparedness in 177 countries, from Jan 1, 2020, to Sept 30, 2021

- Work ID: `nutr-pmc8806194`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00172-6`
- PMCID: `PMC8806194`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the COVID-19 National Preparedness Collaborators study in *The Lancet* (DOI `10.1016/s0140-6736(22)00172-6`, PMCID `PMC8806194`), analysing IHME-modelled cumulative SARS-CoV-2 infections and infection-fatality ratios (IFRs) across 177 countries and territories and 181 subnational locations from Jan 1, 2020, to Sept 30, 2021. The canonical source anchors are the full-text JATS XML (`pmc_pmc8806194`, SHA-256 `f8b850f06d321d4b35c0aa214a3c1701a374f0059b8701f1c3afb30a73d51fdd`) and canonical OpenAlex snapshots for two foundational Global Health Security (GHS) Index references (`oa_bib4_ravi` and `oa_bib5_razavi`), all recorded in `source_snapshot.json`.

The JATS XML contains two tables (Tables 1 and 2) and four figures. Table 1 catalogues stage 1 and stage 2 covariates, and Table 2 reports Shapley R-squared decompositions and counterfactual reductions with 100-draw 95% uncertainty intervals (UIs). No figure image was digitized.

## Audited Claims & Verbatim Quotes

Three audited claims were extracted verbatim from the reference list (`bib4` and `bib5`) and the Methods section (`cesec20`):

1. Reference 4 (`bib4`): `4 Ravi SJ Warmbrod KL Mullen L The value proposition of the Global Health Security Index BMJ Glob Health 5 2020 e003648 10.1136/bmjgh-2020-003648 PMC7545501 33033053`.
2. Reference 5 (`bib5`): `5 Razavi A Erondu N Okereke E The Global Health Security Index: what value does it add? BMJ Glob Health 5 2020 e002477 10.1136/bmjgh-2020-002477 PMC7213809 32349994`.
3. Methods compliance and text anchor (`cesec20`): `with the Guidelines for Accurate and Transparent Health Estimates Reporting (GATHER) recommendations ( appendix p 5 ). 26 Code used to produce this analysis is available online.`

## Deterministic Forensic Verification

1. `chk-ref-bib4-ravi` (`citation_forensics`): DOI `10.1136/bmjgh-2020-003648` resolves in OpenAlex to Ravi et al. (2020) with matching author surnames (`Ravi`, `Warmbrod`, `Mullen`) and title. Verdict: `REPRODUCED_CLEAN`.
2. `chk-ref-bib5-razavi` (`citation_forensics`): DOI `10.1136/bmjgh-2020-002477` resolves in OpenAlex to Razavi et al. (2020) with matching author surnames (`Razavi`, `Erondu`, `Okereke`) and title. Verdict: `REPRODUCED_CLEAN`.
3. `chk-llm-residue-screen` (`llm_and_reference_forensics`, `llm_prompt_residue`): Full-text screening of the JATS XML detected zero unquoted LLM prompt or refusal boilerplate patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We additionally verified the arithmetic summaries printed in Methods and Table 2. The stage 2 Bonferroni significance threshold for `n=28` covariates at `alpha=0.05` (`0.05 / 28 = 0.001786`) matches the printed `0.0018`. In Table 2, the percentage of cross-country variation in IFR explained by each factor (`46.7 + 3.1 + 1.7 + 0.7 + 1.1 + 0.3 + 0.3 + 0.2 + 1.6 + 44.4`) sums to `100.1%`, and the corresponding infection variation decomposition (`2.1 + 4.2 + 1.8 + 5.4 + 2.1 + 7.4 + 16.5 + 60.6`) also sums to `100.1%`, both consistent with one-decimal rounding. Note that Table 2's intervals are 2.5th-to-97.5th percentiles across 100 posterior and imputation draws (`95% UI`) rather than symmetric Wald confidence intervals.

## Falsification Checks & Alternative Explanations

Comparing the Abstract against Results (`cesec110`) and Table 2 (`tbl2`) revealed one minor formatting difference not counted as a statistical error: the Abstract prints the lower 95% UI bound for age-structure variation in IFR as `18·4` (`46·7% [18·4–67·6]`), whereas Results and Table 2 print `18·1` (`46·7% [18·1–67·6]`). Similarly, Table 2 prints smoking prevalence's upper UI bound as `3` (`0·3% [0·1–3]`) without a trailing `.0`. Neither discrepancy alters any point estimate, significance claim, or conclusion.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers OpenAlex verification of the two focal GHS Index references, the manuscript text integrity screen, and arithmetic verification of the printed Table 2 totals and Bonferroni threshold. Raw IHME input draws, survey microdata, and the external GitHub analysis scripts were not executed as part of this bundle.
