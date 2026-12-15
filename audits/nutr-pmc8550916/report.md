# Audit Report: Non-pharmaceutical interventions, vaccination, and the SARS-CoV-2 delta variant in England: a mathematical modelling study

- Work ID: `nutr-pmc8550916`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)02276-5`
- PMCID: `PMC8550916`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the mathematical modelling study of non-pharmaceutical interventions, vaccination roll-out, and the SARS-CoV-2 delta variant in England published in The Lancet (DOI `10.1016/s0140-6736(21)02276-5`, PMCID `PMC8550916`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc8550916`), whose SHA-256 digest is recorded in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a Bayesian evidence-synthesis transmission modelling study rather than a clinical trial.

The JATS XML contains one parameter-assumption table (`tbl1`) and three figure captions. No figure bitmap was digitized, and no raw patient-level count contingency table or frequentist NHST p-value appears in the manuscript. Reported posterior estimates are presented as medians with 95% Bayesian credible intervals (`95% CrI`).

## Audited Claims & Verbatim Quotes

Two document-level integrity and transparency claims were anchored verbatim in the canonical JATS XML:

1. Methods description of the stochastic multi-strain compartmental model: `"Governance and Integrity Team (ICREC reference 21IC6945). Epidemiological model and fitting We extended a previously described stochastic SARS-CoV-2 transmission model to include vaccination and to capture multiple variants. 22"`.
2. Declaration of interests statement and public funding disclosure: `"and Gavi, the Vaccine Alliance, through Imperial College London for work outside this study. All other authors declare no competing interests."`

## Deterministic Forensic Verification

Two deterministic forensic checks were executed against the canonical JATS XML:

1. `chk-llm-residue-clean` (`llm_and_reference_forensics`, `llm_prompt_residue`). Full-text screening across all seven assistant prompt/refusal boilerplate patterns returned zero hits (`0` total hits, `0` unquoted hits). Verdict: `REPRODUCED_CLEAN`.
2. `chk-coi-funders-clean` (`funding_coi`, `intra_xml_industry_funder_omission`). Cross-checking the competing-interests section (`"All other authors declare no competing interests."`) against JATS `<funding-group>` elements and full-text disclosures confirmed zero undisclosed industry FundRef parent omissions. Individual author disclosures for Pfizer teaching payments and Gates Foundation/Gavi salary support are explicitly printed in the Declaration of interests, while study funding is attributed to NIHR, UK MRC, Wellcome Trust, and UK FCDO. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because the paper is a Bayesian compartmental transmission modelling study, its quantitative outputs—such as the `76% (95% CrI 69-83)` transmission advantage of delta over alpha, peak daily hospital admissions of `3900 (95% CrI 1500-5700)` for June 21 versus `1400 (95% CrI 700-1700)` for July 19, and cumulative deaths ranging from `13 400 (95% CrI 8300-22 700)` to `40 600 (95% CrI 33 000-49 500)`—are posterior quantiles from particle MCMC and forward simulations rather than closed-form ratios or frequentist count tables. As a sensitivity check on internal numerical consistency, the reported threefold reduction from `3900` to `1400` peak daily admissions corresponds to an exact ratio of `2.79` (rounds to `3`), and Table 1's vaccine effectiveness assumptions monotonically order pessimistic <= central <= optimistic across every vaccine-dose-endpoint stratum.

## Falsification Checks & Alternative Explanations

Bayesian credible intervals. Frequentist log-midpoint symmetry checks were deliberately not applied to the `95% CrI` intervals (`76% [69-83]`, `3900 [1500-5700]`, `1400 [700-1700]`) because Bayesian posterior medians and equal-tailed quantiles need not satisfy frequentist log-normal symmetry.

Code repository reference. The Data sharing section notes that model code and input data are hosted on GitHub (`mrc-ide/sarscov2-roadmap-england`), and inspection of the submission commit (`853ae6544450a6af40d105e6e8a2ae8112eb7796`) shows matching roadmap change-point dates (`2021-03-08`, `2021-05-17`, `2021-06-21`, `2021-07-19`) and projection horizon (`2022-06-01`). However, direct raw-file fetching via `raw.githubusercontent.com` was unavailable in the CI verification environment, so no external repository source was pinned in `source_snapshot.json`.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers only the JATS XML full-text LLM-residue check and the intra-XML funding and competing-interest consistency check. Re-execution of the stochastic `spimalot`/`sircovid` R simulation pipeline, online appendix sensitivity figures (pp 3-76), and NHS/PHE surveillance input datasets were outside the JATS XML audit scope and were not verified.
