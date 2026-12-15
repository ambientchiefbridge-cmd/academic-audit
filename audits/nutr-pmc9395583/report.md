# Audit Report: The global burden of cancer attributable to risk factors, 2010–19: a systematic analysis for the Global Burden of Disease Study 2019

- Work ID: `nutr-pmc9395583`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01438-6`
- PMCID: `PMC9395583`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the GBD 2019 Cancer Risk Factors Collaborators systematic analysis in The Lancet, estimating global cancer deaths and disability-adjusted life-years (DALYs) attributable to 82 risk-outcome pairs across 23 cancer types and 34 risk factors in 204 countries and territories from 2010 to 2019. Canonical anchors are the PubMed Central JATS XML full text (`pmc_pmc9395583`) and two OpenAlex canonical JSON snapshots for key cited references (`oa_10_1001_jamaoncol_2021_6987` and `oa_10_3322_caac_21440`), recorded with SHA-256 digests in `source_snapshot.json`. The JATS file includes six figures and zero XML tables, as detailed location-level tables reside in the supplementary appendix and the Global Health Data Exchange tools.

## Audited Claims & Verbatim Quotes

Four verifiable claims were extracted from Methods, Results, and the reference list:

1. Socio-demographic Index (SDI) partition (`cesec30` and `cesec90`): Methods defines five SDI quintiles ("with quintiles used to describe low, low-middle, middle, high-middle, and high SDI countries in 2019"), and Results compares high SDI against "non-high SDI countries (low, low-middle, middle, and high-middle SDI countries; appendix pp 213–14, 217–18)".
2. Reference 1 (`bib1`): Kocarnik et al. (2022), GBD 2019 29-cancer-group study in JAMA Oncology, DOI `10.1001/jamaoncol.2021.6987`.
3. Reference 13 (`bib13`): Islami et al. (2018), US modifiable cancer risk-factor study in CA: A Cancer Journal for Clinicians, DOI `10.3322/caac.21440`.
4. Full-text screening (`cesec70`): body text checked for conversational LLM prompt or refusal artifacts.

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-sdi-quintiles` (`supplement_conservation`, mode `denominator_conservation`). The four non-high SDI strata (low, low-middle, middle, and high-middle) plus the one high SDI stratum conserve the total of five SDI quintiles (`4 + 1 = 5`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-cit-kocarnik2022` (`citation_forensics`). Canonical OpenAlex metadata for `10.1001/jamaoncol.2021.6987` matches the cited author surnames (`Kocarnik`, `Compton`, `Dean`) and full article title verbatim. Verdict: `REPRODUCED_CLEAN`.
3. `chk-cit-islami2018` (`citation_forensics`). Canonical OpenAlex metadata for `10.3322/caac.21440` matches the cited author surnames (`Islami`, `Goding Sauer`, `Miller`) and full article title verbatim. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`). Full-text screening of the JATS XML body detected zero conversational LLM residue patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram outlines the deterministic structural and bibliographic checks applied to the GBD 2019 manuscript. In addition to the four kernel checks, printed sex-stratified 2019 totals were cross-checked manually: male risk-attributable cancer deaths (`2·88 million`, 95% UI `2·60–3·18`) plus female deaths (`1·58 million`, `1·36–1·84`) sum to `4·46 million`, within `0·01 million` of the printed combined figure (`4·45 million`, `4·01–4·94`). Similarly, male risk-attributable DALYs (`67·5 million`) plus female DALYs (`37·6 million`) sum to `105·1 million`, matching the printed `105 million` (`95·0–116`) combined total within three-significant-figure rounding and posterior median non-additivity across 1000 simulation draws.

## Falsification Checks & Alternative Explanations

Methods explicitly states that 95% uncertainty intervals were extracted from the 25th and 975th ranked values of 1000 posterior draws (`cesec70`), rather than symmetric normal-theory Wald bounds. Accordingly, asymmetric uncertainty intervals (such as high fasting plasma glucose in females, `3·6% [1·0–7·5]`, or percentage changes in age-standardised metabolic DALY rates, `3·8% [–2·0 to 10·5]`) were not flagged under log-normal ratio symmetry tests. Similarly, differences between GBD 2019 attributable proportions and Global Cancer Observatory figures (`4·9%` vs `4·1%` for alcohol; `4·6%` vs `3·6%` for high BMI) are explicitly explained in Discussion as reflecting mortality versus incidence metrics and differing exposure definitions.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict is limited to the SDI partition, two foundational cited DOIs, and full-text artifact screening. Because the PMC XML contains no tabular arrays and the 240-page supplementary appendix plus GHDx draw-level files were outside the source snapshot, country-level rates, 82 risk-outcome population attributable fractions, and MR-BRT relative-risk curves were not independently recomputed.
