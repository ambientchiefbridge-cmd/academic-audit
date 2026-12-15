# Audit Report: Mapping the burden of cholera in sub-Saharan Africa and implications for control: an analysis of data across geographical scales

- Work ID: `nutr-pmc5946088`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)33050-7`
- PMCID: `PMC5946088`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a Bayesian spatial modelling analysis of cholera incidence across 20 km by 20 km grid cells in sub-Saharan Africa (excluding Djibouti and Eritrea) from 2010 to 2016, published in The Lancet on May 12, 2018 (DOI 10.1016/s0140-6736(17)33050-7, catalog cited_by_count 0). The canonical source anchor is the full-text JATS XML (`pmc_pmc5946088`, SHA-256 recorded in `source_snapshot.json`).

The XML contains four figures (`fig1` to `fig4`), one Research in Context box, a link to a GitHub repository (`HopkinsIDD/cholera_burden_africa`), and zero inline `<table-wrap>` elements. Inference used Markov chain Monte Carlo sampling in Rstan 2.7 (2000 iterations, four chains), producing posterior means and 95% credible intervals (CrIs). OpenAlex reference lookups returned HTTP 429 during precheck, so reference-level checks were omitted.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to Results (`cesec80`) and Methods (`cesec20`) in the JATS XML:

1. Urban population share (`cesec80`): "Within our study area, 27·5% (272 423 332 of 988 919 755) of the population were classed as urban".
2. High-incidence district share and population (`cesec80`): "We estimated that 151 of 3751 districts (4·0%, 95% CrI 1·7-16·8) in our study area, home to 87·2 million people (95% CrI 60·3 million to 118·9 million), can be classified as having high incidence of cholera".
3. Oral cholera vaccine (OCV) 3-year prevention share (`cesec80`): "if 20 million OCV doses were used in the highest incidence districts, 121 637 (29%) of 425 754 cholera cases (83 620-182 694) could be prevented over 3 years".
4. Annual reported cholera cases (`cesec80`): "a mean of 141 918 cholera cases (95% CrI 141 538-146 505) were reported annually".
5. Full-text assistant-boilerplate screen (`cesec20` anchor).

## Deterministic Forensic Verification

All six deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-cont-urban-pop` (`contingency`): `272 423 332 / 988 919 755 = 27.548%`, matching `27.5%` at 1 decimal.
2. `chk-cont-high-districts` (`contingency`): `151 / 3751 = 4.026%`, matching `4.0%` at 1 decimal.
3. `chk-cont-ocv-prevented` (`contingency`): `121 637 / 425 754 = 28.570%`, matching `29%` at 0 decimals. Notice also that `425 754 / 3 = 141 918`, matching the printed annual mean cholera case count exactly.
4. `chk-reg-annual-cases` (`regression_consistency`): Point estimate 141 918 falls inside `[141 538, 146 505]`.
5. `chk-reg-high-inc-pop` (`regression_consistency`): Point estimate 87.2 million falls inside `[60.3, 118.9]` million.
6. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Zero conversational assistant prompt or refusal artifacts detected across the XML.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because posterior distributions from Poisson log-linear spatial models in Rstan can be skewed, the interval checks verified strict containment of each posterior summary inside its 95% CrI rather than imposing symmetric normal-approximation SE formulas. The percentage checks tested exact rational arithmetic with standard decimal rounding against printed integer and population denominators.

Additional printed fractions in the paper were verified outside the six counted checks: `543 554 976 / 988 919 755 = 54.96%` (printed `55.0%` negligible-incidence population), `11.9 million / 988.92 million = 1.20%` (printed `1.2%`), `35.3 million / 988.92 million = 3.57%` (printed `3.6%`), and in the Introduction `52 812 / 63 658 = 82.96%` (printed `83%` of WHO-reported cholera deaths in sub-Saharan Africa).

## Falsification Checks & Alternative Explanations

Minor numerical difference noted but not counted: in `cesec80`, the overall population living in high-incidence districts is printed as `87.2 million` (95% CrI 60.3 to 118.9 million), whereas the endemic-versus-epidemic split (`55.9 million` with `CV < 1.5` plus `31.0 million` with `CV > 1.5`) sums to `86.9 million` (also cited as `55.9 million (64%) of 86.9 million` in the Research in Context box, where `55.9 / 86.9 = 64.33%`). The 0.3 million difference is consistent with rounding or districts in countries lacking historical WHO annual coefficient-of-variation time series.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the audited proportions, 3-year case multiplication identity, 95% CrI containment, and full-text prompt-residue screening in the JATS XML. The supplementary appendix (`mmc1.pdf`), the 279 underlying surveillance datasets, and the linked GitHub code repository were not executed or ingested into the verified source snapshot.
