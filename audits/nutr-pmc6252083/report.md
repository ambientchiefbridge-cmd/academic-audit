# Audit Report: Global, regional, and national disability-adjusted life-years (DALYs) for 359 diseases and injuries and healthy life expectancy (HALE) for 195 countries and territories, 1990–2017: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc6252083`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32335-3`
- PMCID: `PMC6252083`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2017 analysis of disability-adjusted life-years (DALYs) across 359 causes and healthy life expectancy (HALE) across 195 countries and territories from 1990 to 2017, published in The Lancet in November 2018 (DOI 10.1016/s0140-6736(18)32335-3). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc6252083`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial registration applies.

The JATS XML contains three main tables (`T1` life expectancy and HALE at birth, `T2` life expectancy and HALE at age 65 years, and `T3` global all-age DALYs and age-standardised DALY rates by sex and cause for 2017 and 2007–17 changes) alongside eight figures. No figure image was digitized.

## Audited Claims & Verbatim Quotes

Four quantitative and text-integrity claims were anchored verbatim in the JATS XML:

1. Country-level 2017 sex gap (`S14`): females had longer life expectancy than males in 180 of 195 countries, and life expectancy did not differ significantly in the remaining 15 countries.
2. Country-level 1990–2017 life-expectancy trend (`S14`): 179 countries gained additional years of life between 1990 and 2017, while 16 did not.
3. Table 3 all-cause DALY sex decomposition (`T3`): 2017 all-age DALYs (in thousands) totaled 1 340 000 for males, 1 160 000 for females, and 2 500 000 for both sexes combined.
4. Manuscript text integrity (`S7`): DALY calculation statement and full-text LLM residue screening.

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-country-sex-gap-195` (`supplement_conservation`, `denominator_conservation`). Summing 180 countries with longer female life expectancy and 15 countries with no significant sex difference yields exactly 195 countries and territories. Verdict: `REPRODUCED_CLEAN`.
2. `chk-country-le-gains-195` (`supplement_conservation`, `denominator_conservation`). Summing 179 countries gaining life years and 16 countries not gaining life years yields exactly 195 countries and territories. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-all-cause-dalys-sex` (`supplement_conservation`, `denominator_conservation`). Male DALYs (1 340 000 thousand) plus female DALYs (1 160 000 thousand) equal exactly 2 500 000 thousand, matching the printed both-sexes total. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue-6252083` (`llm_and_reference_forensics`, `llm_prompt_residue`). Automated text screening detected zero conversational LLM residue patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Off-kernel checks across Table 3 and Results also confirm internal consistency. Level 1 cause DALYs in Table 3 sum to 696 000 (CMNN) + 1 550 000 (NCDs) + 252 000 (injuries) = 2 498 000 thousand, matching the 2 500 000 thousand total within the table footnote's stated three-significant-figure rounding (a 0.08% rounding difference). Printed YLD/YLL shares in Results sum to 100.0% for males (29.4% + 70.6%) and females (39.4% + 60.6%), and Level 1 DALY shares sum to 100.0% (62.0% + 27.9% + 10.1%). Across all Table 3 cause rows, male plus female DALYs match the both-sexes column within three-significant-figure rounding.

## Falsification Checks & Alternative Explanations

In Table 1 and Results, female global life expectancy at birth rose from 68.0 years in 1990 to 75.6 years in 2017 (difference of printed rounded values 7.6 years) whereas the text reports an increase of 7.5 years; this 0.1-year difference is consistent with computing the 1990–2017 difference across unrounded 1000-draw posterior estimates before rounding each figure to one decimal place. Because `95% UI` bounds represent 2.5th and 97.5th posterior percentiles, Wald log-CI checks were not applied.

## Limitations & Scope of Verdict

This audit verifies internal conservation of country counts, Table 3 sex and Level 1 DALY totals, printed percentage decompositions, and manuscript text integrity in the JATS XML. It does not re-run the GBD CODEm, DisMod-MR, or micro-simulation comorbidity pipelines or inspect external online appendices.
