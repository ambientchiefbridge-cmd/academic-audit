# Audit Report: Mortality, morbidity, and risk factors in China and its provinces, 1990–2017: a systematic analysis for the Global Burden of Disease Study 2017

- Work ID: `nutr-pmc6891889`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)30427-1`
- PMCID: `PMC6891889`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a 2019 Global Burden of Disease Study (GBD) 2017 systematic analysis in The Lancet evaluating all-cause mortality, cause-specific mortality, years of life lost (YLLs), years lived with disability (YLDs), disability-adjusted life-years (DALYs), and 84 risk factors across 34 province-level units in China from 1990 to 2017. The canonical source anchor is the full-text JATS XML (`pmc_pmc6891889`, PMCID PMC6891889), hashed with SHA-256 in `source_snapshot.json`. Because this is a GATHER-compliant burden-of-disease modelling study rather than a clinical trial, no trial registration applies.

## Audited Claims & Verbatim Quotes

Four sets of claims across Methods (`cesec20`), Results (`cesec110`), and Tables 1–2 (`tbl1`, `tbl2`) were audited against the JATS XML. In Methods, the geographic scope reads `This analysis includes 34 province-level administrative units in China (Xinjiang Production and Construction Corps is excluded). These province-level units consist of 23 provinces, five autonomous regions, four municipalities, and two special administrative regions`. In Results, the Socio-demographic Index (SDI) partition reads `16 provinces with high and high-middle SDI values and good public health intervention programmes, such as Zhejiang, it is noteworthy that the remaining 18 provinces`. For Table 1's 25 leading causes of death, Results states `Age-standardised mortality decreased by more than 50% from 1990 to 2017 for seven among the top 25 causes ... Increases in age-standardised mortality were seen for seven causes`, with the remaining 11 decreasing by less than 50%. Methods also anchors GATHER reporting compliance (`To ensure transparency and replicability, our study follows the Guidelines for Accurate and Transparent Health Estimates Reporting (GATHER)`).

## Deterministic Forensic Verification

1. `chk-provinces-34-admin` (`supplement_conservation`, `denominator_conservation`): The four administrative categories (`23` provinces, `5` autonomous regions, `4` municipalities, `2` special administrative regions) sum to `34` with zero missing. Verdict: `REPRODUCED_CLEAN`.
2. `chk-provinces-34-sdi` (`supplement_conservation`, `denominator_conservation`): The two SDI strata (`16` high/high-middle SDI units and `18` lower-SDI units) sum to `34`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-25-causes-partition` (`supplement_conservation`, `denominator_conservation`): Independent row-by-row enumeration of Table 1 confirms exactly `7` causes with age-standardised mortality decreases exceeding `50%` (COPD `-68.6%`, neonatal disorders `-76.7%`, lower respiratory infections `-78.9%`, self-harm `-61.2%`, cirrhosis `-53.9%`, congenital disorders `-65.8%`, drowning `-65.3%`), `7` causes with increases (ischaemic heart disease `+20.6%`, lung cancer `+28.2%`, colorectal cancer `+8.2%`, falls `+12.8%`, diabetes `+6.1%`, breast cancer `+2.5%`, pancreatic cancer `+47.5%`), and `11` causes with decreases below `50%` (`7 + 7 + 11 = 25`), and confirms that exactly `3` increases exceeded `20%` and had 95% UIs above zero. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Full-text screening across `pmc_pmc6891889` found zero unedited LLM prompt or refusal artifacts. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Row-by-row checks of Table 1 (`25` leading causes) and Table 2 (`22` leading YLD causes) confirm monotonic 2017 rank ordering (`1` to `25` in Table 1; `1` to `22` in Table 2). Apparent differences between coarse integer rate changes and printed percentage changes (for example, `Other malignant neoplasms` deaths per 100 000 moving from `3` to `5` alongside `+33.5%`) reflect rounding of underlying rate estimates to whole integers per 100 000 (for instance `3.4` to `4.54`).

## Falsification Checks & Alternative Explanations

In accordance with GBD 2017 methodology, all 95% uncertainty intervals (`95% UI`) in Tables 1 and 2 and the text are Bayesian/Monte Carlo posterior intervals derived from 1000 draws across demographic and CODEm ensemble models rather than frequentist Wald intervals; therefore, asymmetric UI bounds were not flagged as log-ratio CI errors.

## Limitations & Scope of Verdict

This audit verified internal geographic counts, Table 1 cause-category partitions, Table 1–2 rank monotonicity, and text integrity from the JATS XML. Underlying Chinese Disease Surveillance Point, China Cancer Registry, CODEm ensemble draws, and appendix province tables were not re-estimated.
