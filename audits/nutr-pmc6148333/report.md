# Audit Report: Alcohol use and burden for 195 countries and territories, 1990-2016: a systematic analysis for the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc6148333`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31310-2`
- PMCID: `PMC6148333`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2016 alcohol consumption and attributable burden analysis published in *The Lancet* (2018; DOI `10.1016/s0140-6736(18)31310-2`, PMCID `PMC6148333`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6148333`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies to this observational comparative risk assessment.

The JATS XML contains no embedded tables (`tables=0`) and five figures; detailed location-specific estimates reside in external supplementary files (`appendix 1` and `appendix 2`). Methods report extracting `121 029` data points from `694` exposure sources and `3992` relative risk estimates across `592` studies (`28` million individuals and `649 000` registered cases) covering `23` alcohol-related health outcomes across `195` locations.

## Audited Claims & Verbatim Quotes

Four deterministic checks verify the quantitative claims available in the JATS full text.

1. Global current-drinker count conservation (`cesec90`): `"These percentages corresponded to 2·4 billion (95% UI 2·2–2·6) people globally who were current drinkers, with 1·5 billion (1·4–1·6) male current drinkers and 0·9 billion (0·8–1·0) female current drinkers"`.
2. Minimum ischaemic heart disease relative risk for men (`cesec90`): `"For ischaemic heart disease, we found a minimum relative risk of 0·86 (0·80–0·96) for men and 0·82 (0·72–0·95) for women, occurring at 0·83 standard drinks daily for men and 0·92 standard drinks daily for women."`
3. Minimum ischaemic heart disease relative risk for women (`cesec90`): same verbatim sentence (`0·82 [0·72–0·95]`).
4. Full-text screening anchor (`cesec90`): `"In estimating the weighted relative risk curve, we found that consuming zero (95% UI 0·0–0·8) standard drinks daily minimised the overall risk of all health loss"`, paired with the Methods uncertainty definition (`cesec20`): `"When reporting uncertainty intervals, we present the 2·5th and 97·5th percentiles of the draws."`

## Deterministic Forensic Verification

1. `chk-supp-global-drinkers-conservation` (`supplement_conservation`): Scaling billions to units of 100 million (0.1 billion), male current drinkers (`15`) and female current drinkers (`9`) sum exactly to `24` (`2.4 billion` total current drinkers), with zero unexplained gap. Verdict: `REPRODUCED_CLEAN`.
2. `chk-ihd-rr-men` (`table_ratio_and_subgroup`): For ischaemic heart disease in men, the reported minimum relative risk `0.86` falls inside its 95% uncertainty interval (`0.80` to `0.96`). Because Methods specify `1000` Monte Carlo draws with `2.5th` and `97.5th` percentiles on mixed-effects spline curves rather than symmetric Wald intervals, `asymmetric_method_disclosed` is set to true. Verdict: `REPRODUCED_CLEAN`.
3. `chk-ihd-rr-women` (`table_ratio_and_subgroup`): For ischaemic heart disease in women, the reported minimum relative risk `0.82` lies inside its 95% uncertainty interval (`0.72` to `0.95`) and sits close to the geometric midpoint (`0.8270`) under the same disclosed 1000-draw percentile methodology. Verdict: `REPRODUCED_CLEAN`.
4. `chk-llm-residue` (`llm_and_reference_forensics`): Full-text screening of the JATS XML confirmed zero unquoted conversational LLM prompt or refusal boilerplate patterns. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because all reported estimates in this paper are GBD 1000-draw Bayesian/Monte Carlo outputs with `95% UI` bounds rather than raw contingency counts or NHST statistics, deterministic auditing focuses on additive sex-partition conservation (`1.5 + 0.9 = 2.4` billion) and interval containment. At one-decimal rounding (`[1.45, 1.55]` plus `[0.85, 0.95]` billion), the sum spans `2.30` to `2.50` billion, squarely overlapping `[2.35, 2.45]` billion. Applying the global drinker prevalence (`32.5%`) to `2.4` billion yields an implied population of `7.38` billion, consistent with 2016 global population totals.

## Falsification Checks & Alternative Explanations

We checked whether any asymmetry in the male ischaemic heart disease interval (`0.86 [0.80–0.96]`, geometric midpoint `0.8764`) reflects a reporting error rather than non-symmetric Monte Carlo draw percentiles. Methods explicitly state that uncertainty intervals represent the `2.5th` and `97.5th` percentiles of `1000` draws propagated through non-linear mixed-effects spline curves, which do not constrain bounds to be log-symmetric around the point estimate.

We also checked consistency between the Abstract and Results. In the Abstract Findings, the text prints `"zero (95% UI 0·0–0·8) standard drinks per week"`, whereas the Results and Figure 5 state `"zero (95% UI 0·0–0·8) standard drinks daily"`. Because `0` drinks per week equals `0` drinks daily, the headline zero-drink TMREL point estimate is unchanged, though the upper UI bound (`0.8`) carries conflicting time-unit labels (`per week` vs `daily`). Because no deterministic forensic kernel tests prose unit labels, this is recorded as an uncounted observation rather than a finding.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies only to the four deterministic checks run on the JATS XML text. The JATS XML contains no numerical tables, and external `appendix 1` and `appendix 2` files were not part of the canonical source snapshot; country-level, age-specific, and outcome-specific estimates in those appendices were not audited.
