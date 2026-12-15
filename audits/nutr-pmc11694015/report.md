# Audit Report: National-level and state-level prevalence of overweight and obesity among children, adolescents, and adults in the USA, 1990–2021, and forecasts up to 2050

- Work ID: `nutr-pmc11694015`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(24)01548-4`
- PMCID: `PMC11694015`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the GBD 2021 US Obesity Forecasting Collaborators study in The Lancet, estimating historical overweight and obesity prevalence from 1990 to 2021 across 134 survey sources and projecting trends to 2050 nationally and across all 50 US states and Washington, DC. Canonical anchors are the PubMed Central JATS XML full text (`pmc_pmc11694015`) and the OpenAlex canonical JSON snapshot for reference 111 (`oa_10_1056_nejmoa2208601`), both recorded with SHA-256 digests in `source_snapshot.json`. The JATS file contains five figures and zero XML tables, with detailed state tables located in external appendix 2 and the Global Health Data Exchange.

## Audited Claims & Verbatim Quotes

Four claims from Methods, Results, Discussion, and the reference list were audited:

1. Ensemble submodel partition (`cesec80`): the forecasting ensemble integrated `12` submodels, consisting of `six` annualised rate-of-change models and `six` two-stage MR-BRT spline models.
2. State-count partition for 2050 adult female obesity (`cesec140`): except for Massachusetts and Hawaii, all `48` states (plus Washington, DC) are projected to exceed `50%` obesity prevalence by 2050.
3. Reference 111 (`bib111`): Weghuber et al. (2022) STEP TEENS trial of once-weekly semaglutide in adolescents with obesity, DOI `10.1056/NEJMoa2208601`.
4. Full-text screening (`cesec70`): body text screened for conversational LLM boilerplate.

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-ensemble-submodels` (`supplement_conservation`, mode `denominator_conservation`). Summing the six annualised rate-of-change submodels and six MR-BRT spline submodels yields exactly 12 ensemble submodels (`6 + 6 = 12`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-2050-female-states` (`supplement_conservation`, mode `denominator_conservation`). Summing the 48 US states exceeding 50% projected prevalence and the two named excluded states (Massachusetts and Hawaii) accounts for all 50 US states (`48 + 2 = 50`, with Washington, DC reported separately as the 51st jurisdiction). Verdict: `REPRODUCED_CLEAN`.
3. `chk-cit-weghuber2022` (`citation_forensics`). Canonical OpenAlex metadata for `10.1056/NEJMoa2208601` reproduces the cited author surnames (`Weghuber`, `Barrett`, `Barrientos-Pérez`) and title verbatim. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Automated screening of the full JATS XML body detected zero conversational LLM prompt or refusal patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how both structural partitions and the OpenAlex reference check verify without rounding ambiguity. In addition, printed national population counts were cross-checked manually: the 2021 estimates (`15·1 million` aged 5–14, `21·4 million` aged 15–24, and `172 million` aged ≥25) plus the 2021–2050 forecasted additions (`3·33 million`, `3·41 million`, and `41·4 million`, respectively) yield `43·24 million` children and adolescents (printed `43·1 million`, 95% UI `37·2–47·4`; Discussion prints `6·73 million` combined child-adolescent addition vs `3·33 + 3·41 = 6·74 million`) and `213·4 million` adults (printed `213 million`, `202–221`). These `0·01–0·14 million` differences are consistent with three-significant-figure rounding and non-additive posterior medians across 1000 simulation draws.

## Falsification Checks & Alternative Explanations

Methods (`cesec70` and `cesec80`) specifies that 95% uncertainty intervals were computed from the 2·5th and 97·5th percentiles of 1000 ST-GPR and ensemble posterior draws. Accordingly, Bayesian 95% UIs were not tested under frequentist log-normal symmetry rules. We also checked the enumerated state lists in Results (`cesec100`): 14 named states exceed 45% adult male obesity prevalence in 2021 (`West Virginia` through `Texas` = 14 states), and 13 named states exceed 50% adult female obesity prevalence (`Mississippi` through `Michigan` = 13 states), both matching the printed counts.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to the four verified checks in the JATS XML and the sampled OpenAlex reference. State-level survey inputs, MR-BRT self-report bias corrections, ST-GPR covariance parameters, and external GitHub forecasting scripts were not executed or audited.
