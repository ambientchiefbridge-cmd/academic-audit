# Audit Report: The burden of disease in Russia from 1980 to 2016: a systematic analysis for the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc6172188`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31485-5`
- PMCID: `PMC6172188`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a Global Burden of Disease Study 2016 (GBD 2016) analysis evaluating all-cause mortality, life expectancy, years of life lost (YLLs), years lived with disability (YLDs), disability-adjusted life-years (DALYs), and risk-factor attributions in Russia and seven comparator countries from 1980 to 2016, published in The Lancet on September 29, 2018 (DOI 10.1016/s0140-6736(18)31485-5, catalog cited_by_count 0). The canonical source anchor is the full-text JATS XML (`pmc_pmc6172188`, SHA-256 recorded in `source_snapshot.json`).

The XML includes five figures (`fig1` to `fig5`), one Research in Context box, and zero inline `<table-wrap>` elements. Age-standardised rates use GBD world population standards and each point estimate carries a 95% uncertainty interval (95% UI). Precheck reference lookups returned HTTP 429 from OpenAlex, so external reference checks were omitted.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to Results (`cesec40`) and Methods (`cesec20`) in the JATS XML:

1. All-cause mortality decline 1980–2016 (`cesec40`): "the all-cause mortality rate in Russia in 2016 decreased by 16·6% (9·4–33·8) relative to 1980 levels (appendix)."
2. Child mortality decline 2000–2016 (`cesec40`): "Most of the observed decreases in mortality in children younger than 5 years occurred between 2000 and 2016, when mortality decreased by 57·5% (53·5–61·1; appendix)."
3. Male life expectancy in 2016 (`cesec40`): "In 2016, male life expectancy at birth in Russia was 65·4 (60·8–70·7) years".
4. Behavioural risk attribution in males aged 15–49 (`cesec40`): "Behavioural risk factors were particularly relevant to the mortality of adults aged 15–49 years and were associated with 59·2% (95% UI 55·3–62·6) of deaths in males".
5. Alcohol attribution in males aged 15–49 (`cesec40`): "For males in this age group, alcohol use as a risk factor was responsible for 34·4% (29·5–38·6) of deaths in 2016".
6. Full-text assistant-boilerplate screen (`cesec20` anchor).

## Deterministic Forensic Verification

All six deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-reg-allcause-mort-decline` (`regression_consistency`): Point estimate 16.6% sits inside `[9.4%, 33.8%]`.
2. `chk-reg-child-mort-decline` (`regression_consistency`): Point estimate 57.5% sits inside `[53.5%, 61.1%]`.
3. `chk-reg-male-le-2016` (`regression_consistency`): Point estimate 65.4 years sits inside `[60.8, 70.7]`.
4. `chk-reg-behav-risk-15-49-male` (`regression_consistency`): Point estimate 59.2% sits inside `[55.3%, 62.6%]`.
5. `chk-reg-alcohol-15-49-male` (`regression_consistency`): Point estimate 34.4% sits inside `[29.5%, 38.6%]`.
6. `chk-llm-residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Zero conversational assistant prompt or refusal artifacts detected across the XML.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because GBD 2016 uncertainty intervals are empirical quantiles across posterior draws rather than parametric Wald intervals, each quantitative check verified strict interval containment rather than imposing symmetric normal SE bounds. Secondary estimates reported in `cesec40`—such as 1994 combined life expectancy (`63.7` years, 95% UI `62.5–64.9`), 2016 female life expectancy (`76.2` years, `71.4–80.7`), and 2016 female behavioural and alcohol mortality attributions (`46.8%` [`44.5–49.5`] and `20.1%` [`17.1–23.4`])—likewise sit centrally inside their printed 95% UIs.

## Falsification Checks & Alternative Explanations

Discrepancy seen in prose but not counted as a kernel failure: in `cesec40`, the paper states that "DALYs in Russia subsequently decreased from the peak rate of 53 140·5 (95% UI 48 656·8–58 111·1) DALYs per 100 000 people in 1994 to 43 056 (34 476·2–53 258·6) DALYs per 100 000 people in 2016, representing an annualised decline of 3·1% (1·1–4·9; appendix)." Over the 22-year span from 1994 to 2016, a change from `53 140.5` to `43 056` is an `18.98%` cumulative decline, corresponding to a compound annualized rate of `-0.95%` per year (`(43 056 / 53 140.5)^(1/22) - 1`), whereas a `-3.1%` annual rate over 22 years would reach `26 574`. A `~3%` annualized decline matches a shorter post-2005 recovery window (the immediately following sentence reports a `26.3%` all-cause mortality decline from 2005 to 2016). Because the `3.1%` figure cites the supplementary appendix (`mmc1.pdf`), which is outside the verified snapshot, this discrepancy is noted uncounted. Additionally, `76.2 - 65.4 = 10.8` years differs by `0.1` year from the printed `10.9` years sex gap due to unrounded draw differences.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict is limited to the audited 95% UI containment checks and prompt-residue screening in the JATS main text. The supplementary appendix (`mmc1.pdf`), age-group AROC series in Figure 1, and underlying GHDx vital registration tables were not part of the verified snapshot.
