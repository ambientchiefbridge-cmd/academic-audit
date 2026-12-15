# Audit Report: Conventional and genetic evidence on alcohol and vascular disease aetiology: a prospective study of 500 000 men and women in China

- Work ID: `nutr-pmc6497989`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31772-0`
- PMCID: `PMC6497989`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

The target paper reports conventional and Mendelian randomisation analyses of alcohol intake and cardiovascular disease in the prospective China Kadoorie Biobank cohort (`512 715` adults recruited across ten regions of China, `161 498` genotyped for `ALDH2-rs671` and `ADH1B-rs1229984`). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc6497989`, SHA-256 verified in `source_snapshot.json`). As an observational cohort and genetic epidemiology study, it carries no clinical trial registration identifier. Numeric data in Figures 1-5 that are not printed in Table 2 or the main text, as well as the online appendix, were not extracted from images.

## Audited Claims & Verbatim Quotes

Five primary quantitative claims were anchored verbatim from `pmc_pmc6497989`:

1. Baseline alcohol use by sex in the Abstract: `"33% (69 897/210 205) of men reported drinking alcohol in most weeks, mainly as spirits, compared with only 2% (6245/302 510) of women."`
2. Genetic epidemiology relative risk (RR) for ischaemic stroke per `280` g/week predicted male alcohol intake: `"RR per 280 g per week 1·27, 95% CI 1·13-1·43, p=0·0001"`.
3. Genetic epidemiology RR for intracerebral haemorrhage per `280` g/week: `"relative risk [RR] per 280 g per week 1·58, 95% CI 1·36-1·84, p<0·0001"`.
4. Genetic epidemiology RR for acute myocardial infarction per `280` g/week: `"RR per 280 g per week 0·96, 95% CI 0·78-1·18, p=0·69"`.
5. Table 2 genetic effect on systolic blood pressure in men: `"4·3 (3·7 to 4·9)"` mm Hg per `280` g/week mean male alcohol intake.

## Deterministic Forensic Verification

All five kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-baseline-drinking-by-sex` (`contingency`): Male and female denominators (`210 205` and `302 510`) sum exactly to `512 715`, and both weekly-drinker percentages (`69 897 / 210 205 = 33.25%`, printed `33%`; `6245 / 302 510 = 2.06%`, printed `2%`) reproduce at zero decimals.
2. `chk-rr-ischaemic-stroke-men` (`table_ratio_and_subgroup`): The geometric midpoint of `[1.13, 1.43]` is `1.271`, matching the printed RR `1.27`, and the implied Wald `p` value (`0.000068`) rounds to the printed `p=0.0001`.
3. `chk-rr-ich-men` (`table_ratio_and_subgroup`): The geometric midpoint of `[1.36, 1.84]` is `1.582`, matching `1.58`, and the implied Wald `p` value (`~3e-9`) satisfies `p<0.0001`.
4. `chk-rr-ami-men` (`table_ratio_and_subgroup`): The geometric midpoint of `[0.78, 1.18]` is `0.959`, matching `0.96`, and the implied Wald `p` value (`0.699`) agrees with the printed `p=0.69`.
5. `chk-t2-sbp-slope-men` (`regression_consistency`): The printed systolic blood pressure slope (`4.3`) sits at the exact midpoint of its printed 95% CI `[3.7, 4.9]`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Beyond the five anchored checks, we tested all `19` printed RRs and `95%` confidence intervals across Table 2, Results, and sensitivity analyses (`rs671` and `rs1229984` single-variant comparisons) using `verify_log_ratio_ci_midpoint`. Every single RR reproduced its log-scale interval midpoint and `p`-value direction with zero flags. Cohort accounting sums in Results also reconcile exactly: urban (`226 182`) plus rural (`286 533`) equals `512 715`; randomly genotyped (`151 028`) plus incident CVD genotyped (`10 470`) equals `161 498`; lost to follow-up (`4781 / 512 715 = 0.932%`, printed `0.9%`), all-cause deaths (`44 037 / 512 715 = 8.589%`, printed `8.6%`), and genotyped biochemistry subset (`17 874 / 18 256 = 97.91%`, printed `98%`) all match their printed percentages.

## Falsification Checks & Alternative Explanations

Methods specify Cox regression with group-specific variances (`log`-scale inverse-variance weighted meta-analysis across ten study areas) and general linear models for continuous physiological traits, matching the symmetric log-scale RRs and linear slopes checked above. Lancet middle dots (`1·27`, `1·58`) and spaced thousands (`512 715`, `69 897`) were handled natively without misparsing. Precheck found zero retracted citations, zero LLM residue, and zero RNG anomalies.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the printed cohort counts, Table 2 genotypic slopes, and all `19` printed relative risk estimates with confidence bounds and `p` values. Individual-level China Kadoorie Biobank records and unprinted survival regression inputs are restricted and were not re-estimated.
