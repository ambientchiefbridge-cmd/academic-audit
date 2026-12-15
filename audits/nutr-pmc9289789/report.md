# Audit Report: Population-level risks of alcohol consumption by amount, geography, age, sex, and year: a systematic analysis for the Global Burden of Disease Study 2020

- Work ID: `nutr-pmc9289789`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00847-9`
- PMCID: `PMC9289789`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Global Burden of Disease (GBD) Study 2020 systematic analysis of population-level alcohol consumption risks across 204 countries and territories, published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)00847-9`, cited 734 times). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc9289789`), hashed with SHA-256 in `source_snapshot.json`. No ClinicalTrials.gov trial identifier is present because the study is an observational and meta-regression modelling analysis rather than an interventional clinical trial. The Crossref record notes a linked erratum (`10.1016/s0140-6736(22)01389-7`). The JATS XML contains two main tables (Table 1 spanning 226 geographic locations across three age groups by sex, and Table 2 comparing GBD 2016 and GBD 2020 estimates of the theoretical minimum risk exposure level and non-drinker equivalence) and four figure captions.

## Audited Claims & Verbatim Quotes

Three deterministic claims were anchored directly to verbatim strings in the JATS XML:

1. Country-level trend partition in Results (`.//sec[@id='cesec80']`): "Between 1990 and 2019, 14 countries had significant increases in the prevalence of harmful alcohol consumption, 55 countries had significant decreases, and in 135 countries the prevalence did not change significantly ( table 1 )."
2. Health outcome coverage in Methods (`.//sec[@id='cesec20']`): "relative risk curves were based on only 22 of 24 health outcomes since no relative risk curves could be computed for alcohol use disorder or alcoholic cardiomyopathy".
3. Meta-regression tool and full-text baseline (`.//sec[@id='cesec20']`): "outcomes were estimated through use of a Bayesian meta-regression tool, DisMod ODE."

In addition, Global Table 1 excess-consumption counts (in thousands) were inspected against the Results headline total of 1.34 billion individuals consuming above the non-drinker equivalence in 2020.

## Deterministic Forensic Verification

Three kernel checks were executed against the SHA-256-verified XML:

1. `chk-country-trend-conservation` (`supplement_conservation`, mode `denominator_conservation`). The subgroup counts `[14, 55, 135]` sum to `204`, matching the 204 countries and territories analysed in GBD 2020 and listed in Table 1 alongside Global and 21 GBD regions (`1 + 21 + 204 = 226` location blocks). Unexplained gap: `0`. Verdict: `REPRODUCED_CLEAN`.
2. `chk-outcome-count-conservation` (`supplement_conservation`, mode `denominator_conservation`). Out of `24` alcohol-associated health outcomes, `22` were included in the primary weighted relative risk curves and `2` declared exclusions (alcohol use disorder and alcoholic cardiomyopathy) were modelled separately in sensitivity scenarios A, B, and C. Unexplained gap: `0`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Full-text screening detected `0` conversational LLM prompt or refusal boilerplate patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the deterministic conservation and text-screening checks. For the Table 1 Global population consuming above the non-drinker equivalence in 2020, the six age-by-sex point estimates (in thousands) are `195 000`, `98 600`, and `18 400` for females (`312 000` thousand) and `595 000`, `363 000`, and `69 900` for males (`1 027 900` thousand). Their sum is `1 339 900` thousand (`1.3399` billion), which rounds at three significant figures to the printed `1.34` billion. Using those rounded age-by-sex counts gives a `15–39` years share of `58.96%` (`790 000 / 1 339 900`) versus `59.1%` printed from unrounded posterior draws, and a male share among ages `15–39` of `75.32%` (`595 000 / 790 000`) versus `75.5%` printed. These small differences are consistent with three-significant-figure table rounding of posterior draw means.

## Falsification Checks & Alternative Explanations

In Table 1, 17 zero-inflated cells in Sudan, Somalia, and Mauritania display a positive posterior mean alongside a `95% UI` upper bound of `0` or below the mean (for example, Somalia aged 40–64 years: `1.96 [0 to 0.00100]` thousand). In Bayesian draw-based GBD estimation, when more than `97.5%` of posterior draws equal zero while a small upper tail is positive, the posterior mean can exceed the `97.5th` percentile quantile. Accordingly, Bayesian `95%` uncertainty intervals were not subjected to frequentist log-normal symmetry tests. Alternative explanations for the Table 1 location count (`226`) were checked directly against the XML hierarchy and matched `1` Global aggregate, `21` GBD regions, and `204` countries and territories.

## Limitations & Scope of Verdict

This audit verifies internal count conservation, Global Table 1 summary consistency under three-significant-figure rounding, and full-text integrity within the cached JATS XML. It does not re-execute the DisMod ODE Bayesian meta-regressions, inspect the two linked PDF supplementary appendices, or audit individual GBD input data sources. Automated Crossref reference checking returned HTTP 429 during precheck, so reference-level metadata beyond the target DOI and erratum notice were not audited.
