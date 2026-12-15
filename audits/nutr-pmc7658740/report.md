# Audit Report: Height and body-mass index trajectories of school-aged children and adolescents from 1985 to 2019 in 200 countries and territories: a pooled analysis of 2181 population-based studies with 65 million participants

- Work ID: `nutr-pmc7658740`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31859-6`
- PMCID: `PMC7658740`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the NCD-RisC pooled analysis in The Lancet estimating mean height and mean BMI trajectories across ages 5–19 years from 1985 to 2019 in 200 countries and territories. The canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc7658740`), recorded with its SHA-256 digest in `source_snapshot.json`. The JATS file contains five figures and zero XML tables; all audited values are printed in Summary and Results prose. No values were read from figure images, and the external R code repository and 300-page supplementary appendix were not part of the snapshot.

## Audited Claims & Verbatim Quotes

Three verifiable claims from Results (`cesec70`), Summary (`ceab10`), and Methods (`cesec50`) were audited:

1. Data-source sampling breakdown (`cesec70`): of 2181 pooled population-based measurement surveys and studies, `1289 (59·1%)` were national, `360 (16·5%)` covered one or more subnational regions, and `532 (24·4%)` were community-level.
2. Participant age-cohort sum (`cesec70` and Summary Findings): Results specifies `50 million` participants aged 5–19 years and `15 million` aged 20–30 years (used for birth-cohort height estimation), matching `65 million` total participants in Summary Findings.
3. Full-text screening (`cesec50`): body text screened for conversational LLM prompt or refusal artifacts.

## Deterministic Forensic Verification

All three deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-sources-partition` (`contingency`). Summing the three sampling strata (`1289 + 360 + 532`) equals `2181` exactly. Exact one-decimal percentages are `1289/2181 = 59.101%` (`59.1%`), `360/2181 = 16.506%` (`16.5%`), and `532/2181 = 24.392%` (`24.4%`), summing to `100.0%` and matching every printed percentage. Verdict: `REPRODUCED_CLEAN`.
2. `chk-participants-conservation` (`supplement_conservation`, mode `denominator_conservation`). Summing `50` million participants aged 5–19 years and `15` million aged 20–30 years reproduces the `65` million participant total stated in the title and Summary Findings (`50 + 15 = 65`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Automated screening of the JATS body text found zero conversational LLM prompt or refusal boilerplate patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces how the data-source partition and age-cohort participant totals map directly to exact conservation checks. At denominator 2181, one-decimal rounding precision leaves a half-ULP margin of `0.05` percentage points, corresponding to roughly `1.09` studies (`0.0005 * 2181`). Every stratum reproduces without ambiguity (`59.101%`, `16.506%`, and `24.392%`), and 2181 is the unique integer denominator consistent with all three one-decimal percentages simultaneously.

## Falsification Checks & Alternative Explanations

We checked whether any quoted uncertainty bounds could be misread as frequentist confidence intervals. Methods (`cesec50`) and Results (`cesec70`) explicitly specify a Bayesian hierarchical model reporting 95% credible intervals (`95% CrI`, e.g., Netherlands 19-year-old male height `183·8 cm, 95% CrI 181·5–186·2`). Because these are continuous Bayesian anthropometric estimates rather than frequentist ratio confidence intervals or integer scores, neither log-ratio symmetry checks nor integer GRIM/GRIMMER tests were applied. We also checked country coverage counts in `cesec70`: `193` of `200` countries had at least one source (`98.7%` of global population) and `177` had at least two sources (`98.0%`), leaving seven countries with zero sources (`200 - 193 = 7`) and 16 with exactly one source (`193 - 177 = 16`).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers only the three verified checks in the published JATS XML. Because country-level tables and survey lists appear in the external appendix (pp 49–300) and online datasets rather than the XML body, individual country height and BMI trajectories and Bayesian hierarchical model weights were not independently recomputed.
