# Audit Report: Persistence of somatic symptoms after COVID-19 in the Netherlands: an observational cohort study

- Work ID: `nutr-pmc9352274`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)01214-4`
- PMCID: `PMC9352274`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a prospective population-based observational cohort study from the Dutch Lifelines COVID-19 cohort (`76 422` total participants; `4231` COVID-19-positive participants matched 1:2 to `8462` controls), published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)01214-4`, PMCID `PMC9352274`, OpenAlex `W4290085573`, cited 943 times in the catalog). The canonical source anchor is the JATS XML full text (`pmc_pmc9352274`, SHA-256 `2e1f2f98b1eafa91bffee72e68179bfec4f467175ac419da77c743fa8f286140`). Because this is an observational cohort study, clinical trial registration rules do not apply.

## Audited Claims & Verbatim Quotes

Five claims across Table 1 (`tbl1`), Table 2 (`tbl2`), and Results (`cesec70`) were anchored verbatim: (1) Table 2 `Feeling hot and cold alternately` substantial increase (`"Feeling hot and cold alternately 155 (3·6%) 112 (5·8%) * 70 (1·7%) 63 (2·5%) *"`); (2) Table 2 `Total` substantial increase (`"Total 1275 (29·3%) 790 (40·7%) * 749 (18·1%) 526 (29·6%) *"`); (3) the primary core-symptom chi-square statistic (`"(χ 2 [df 1] 181·1; p<0·0001"`); (4) the primary core-symptom contingency counts (`"381 (21·4%) of 1782 COVID-19-positive participants versus 361 (8·7%) of 4130 controls"`); and (5) Table 1 diagnostic method counts (`"Physician's diagnosis 297 (20·5%) 602 (21·7%) Positive SARS-CoV-2 test 1155 (79·5%) 2177 (78·3%)"`).

## Deterministic Forensic Verification

1. `chk-t2-hot-cold-increase` (`contingency`): In Table 2 column 4 (`COVID-19-positive participants (n=1782)`), `Feeling hot and cold alternately` is printed as `63 (2·5%)*`. Dividing `63` by `1782` yields `3.5354%` (`3.5%` rounded), a `1.0` percentage-point error (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Control percentage `70 / 4130 = 1.695%` (`1.7%`) matches.
2. `chk-t2-total-increase` (`contingency`): In Table 2 column 4 (`Total`), `526 / 1782 = 29.5174%`, which rounds to `29.5%` rather than the printed `29.6%` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Control total `749 / 4130 = 18.136%` (`18.1%`) matches.
3. `chk-primary-core-chi2` (`nhst`): Recomputing `chi2` with `df = 1` at `181.1` gives `p = 2.79e-41 < 0.0001` (`REPRODUCED_CLEAN`).
4. `chk-primary-core-contingency` (`contingency`): `381 / 1782 = 21.38%` (`21.4%`), `361 / 4130 = 8.74%` (`8.7%`), and uncorrected `chi2 = 181.20` (`p = 2.65e-41 < 0.0001`), confirming `REPRODUCED_CLEAN`.
5. `chk-t1-diagnosis-method` (`contingency`): All four Table 1 counts sum to `1452` and `2779` (`4231` total) and reproduce all printed one-decimal percentages (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `Feeling hot and cold alternately`, testing whether `2.5%` or `63` is the typographical error resolves unambiguously in favour of `63` being the true count and `2.5%` being a `1.0` percentage-point typo for `3.5%`. Specifically, if the true count were `45` (`45 / 1782 = 2.53%`), the 2x2 comparison against `70 / 4130` (`1.7%`) would give uncorrected `chi2 = 4.50` (`p = 0.0339`), which fails the paper's multiple-testing threshold (`p < 0.001`) and would not carry the `*` marker. With `63 / 1782` (`3.5%`), uncorrected `chi2 = 19.17` (`p = 1.19e-5 < 0.001`), matching `*p<0·001`. For the `Total` row (`526` of `1782`), `526/1782 = 29.52%` (`29.5%`), whereas `29.6%` would require `527` (`29.57%`) or a denominator of `1777`.

## Falsification Checks & Alternative Explanations

We inspected all Table 2 footnotes (`*`, `†`, `‡`). Reduced denominators (`†n=3988`, `‡n=1704`) are explicitly restricted to `Sneezing`, which was introduced in survey 2 rather than survey 1; all other rows use `4353`, `1942`, `4130`, and `1782`. Every other count-and-percentage cell across Table 1 and Table 2 reproduces within one-decimal rounding. Separately, in the Abstract and Results prose (`"76 422 participants (mean age 53·7 years [SD 12·9], 46 329 [60·8%] were female)"`), `46 329 / 76 422 = 60.62%` (`60.6%` rounded vs printed `60.8%`), which could reflect roughly `223` participants with unrecorded sex (`46 329 / 76 199 = 60.80%`), though missing sex is not mentioned in that sentence.

## Limitations & Scope of Verdict

This audit checked all Table 1 and Table 2 counts, percentages, and chi-square significance markers as well as the primary post-COVID-19 comparison in Results. Individual-level Lifelines questionnaire data and the supplementary appendix were not accessed. As summarized in `what_still_stands`, the primary 12.7% attributable prevalence finding and statistical significance of the core symptoms remain unaffected.
