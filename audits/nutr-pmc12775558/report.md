# Audit Report: Disease burden attributable to intimate partner violence against females and sexual violence against children in 204 countries and territories, 1990–2023: a systematic analysis for the Global Burden of Disease Study 2023

- Work ID: `nutr-pmc12775558`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)02503-6`
- PMCID: `PMC12775558`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the GBD 2023 systematic analysis estimating the global prevalence and attributable disease burden of intimate partner violence (IPV) against females and sexual violence against children (SVAC) among males and females across 204 countries and territories from 1990 to 2023 (DOI 10.1016/s0140-6736(25)02503-6, 77 citations in catalog metadata). The canonical source anchor is the full-text JATS XML (`pmc_pmc12775558`, SHA-256 recorded in `source_snapshot.json`).

The XML contains five figures (`fig1` to `fig5`), one Research in Context panel (`cetextbox10`), and zero inline `<table-wrap>` elements. Estimates rely on ST-GPR prevalence models and burden-of-proof relative-risk meta-regressions generating 95% uncertainty intervals (95% UIs) that intentionally span negative to positive bounds for weakly supported pairs. OpenAlex reference lookups returned HTTP 429 rate limits and were omitted.

## Audited Claims & Verbatim Quotes

Three verifiable deterministic checks were audited from the Results and full JATS text:

1. Prior versus newly linked health outcomes for IPV and SVAC (`cesec130`): "Beyond the three outcomes previously estimated in GBD studies (HIV/AIDS, major depressive disorder, and interpersonal violence homicide and injuries), we examined five more outcomes with sufficient data for burden-of-proof analyses and found evidence of associations between IPV exposure and all five" and "we examined 14 new health conditions in relation to SVAC and identified 12 associations with exposure to SVAC that were not included in previous iterations of the GBD".
2. Countries exceeding 20.0% age-standardised prevalence out of 204 (`cesec120`): "Prevalence was greater than 20·0% in 77 countries", "with rates exceeding 20·0% in 54 countries", and "with rates exceeding 20·0% in 25 countries".
3. Full-text conversational assistant boilerplate screen (`cesec30` anchor).

## Deterministic Forensic Verification

All three deterministic checks passed cleanly:

1. `chk-outcomes-prior-vs-new` (contingency): Previously estimated plus newly added outcomes sum exactly to `3 + 5 = 8` for IPV and `2 + 12 = 14` for SVAC (total 22 risk-outcome pairs). Verdict: `REPRODUCED_CLEAN`.
2. `chk-countries-gt20pct` (contingency): Country counts exceeding 20.0% age-standardised prevalence (`77` for female IPV, `54` for female SVAC, and `25` for male SVAC) all sit cleanly within the 204 countries and territories. Verdict: `REPRODUCED_CLEAN`.
3. `chk-llm-residue` (llm_and_reference_forensics, `llm_prompt_residue`): Full JATS XML text screening found zero conversational assistant prompt or refusal artifacts. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All audited outcome counts and country-threshold counts satisfy exact integer margin conservation. For the burden-of-proof DALY and death estimates (such as 18.5 million IPV DALYs and 32.2 million SVAC DALYs), the published sub-cause totals (`5.43 + 3.96 + 2.97 + 2.60 = 14.96` million for the top four IPV causes out of 18.5 million; `6.71 + 4.15 + 4.13 = 14.99` million for the top three SVAC causes out of 32.2 million) remain strictly below the stated all-cause totals.

## Falsification Checks & Alternative Explanations

GBD 2023 burden-of-proof 95% UIs incorporate between-study heterogeneity and draw-level uncertainty that legitimately yield asymmetric or zero-crossing intervals (for example, anxiety disorders under IPV with 5.43 million DALYs and 95% UI `-1.25 to 14.6`). These Bayesian uncertainty intervals were properly excluded from frequentist confidence-interval symmetry or significance-consistency tests.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers the three audited deterministic checks on outcome-count totals, 204-country threshold margins, and assistant-residue screening in the main JATS XML text. Supplementary tables (`appendix 2 tables S1–S18`), GHDx datasets, and reference DOIs were not audited.
