# Audit Report: How women are treated during facility-based childbirth in four countries: a cross-sectional study with labour observations and community-based surveys

- Work ID: `nutr-pmc6853169`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(19)31992-0`
- PMCID: `PMC6853169`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a cross-sectional study of mistreatment during facility-based childbirth in Ghana, Guinea, Myanmar, and Nigeria published in The Lancet in 2019 (DOI 10.1016/s0140-6736(19)31992-0). The canonical source anchor is the full-text JATS XML (`pmc_pmc6853169`, PMCID PMC6853169), hashed with SHA-256 in `source_snapshot.json`. The paper reports 2016 continuous labour observations across Ghana (n=926), Guinea (n=682), and Nigeria (n=408), and 2672 post-partum community surveys across Ghana (n=836), Guinea (n=644), Myanmar (n=631), and Nigeria (n=561). This is an observational cross-sectional study with no clinical trial registration number.

## Audited Claims & Verbatim Quotes

Four sets of quantitative claims from Table 1 (`tbl1`) and Table 6 (`tbl6`) were audited against the JATS XML. In Table 6, under the model for "Any physical or verbal abuse, or stigma or discrimination" for maternal age 20–29 years, the printed estimate reads `1·2 (1·0–2·5)`. In the same column for age 15–19 years, the printed estimate reads `1·9 (1·4–2·6)`. In Table 1, under "Number of babies at most recent birth" in the community-survey columns, the printed rows read `818 (97·9%) 626 (97·2%) 621 (98·4%) 552 (98·4%) 2617 (97·9%)` for singleton, `18 (2·2%) 18 (2·8%) 10 (1·6%) 9 (1·6%) 55 (2·1%)` for twins, and `14 (1·5%) 2 (0·3%) 0 4 (1·0%) 20 (1·0%)` for `Other†`. For comparison, the labour-observation maternal age row `15–19 80 (8·6%) 178 (26·1%) 16 (3·9%) 274 (13·6%)` was also tested.

## Deterministic Forensic Verification

1. `chk-t6-or-age20-29-asymmetry` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): For `OR 1.2 (95% CI 1.0–2.5)`, the geometric midpoint `sqrt(1.0 * 2.5)` is `1.581`. Accounting for 1-decimal rounding (`[0.95, 1.05)` and `[2.45, 2.55)`), the minimum achievable geometric midpoint is `1.526`, which lies outside the rounding interval `[1.15, 1.25)` for `1.2`. Kernel verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-t1-survey-babies-margin` (`contingency`): In the community-survey block of Table 1 (`Number of babies at most recent birth`), the singleton and twin rows sum to `836, 644, 631, 561` and `2672` total. Including the printed `Other†` row (`14, 2, 0, 4`, total `20`) yields row sums of `850, 646, 631, 565` and a grand total of `2692` against the stated `2672` women. Moreover, `14/836 = 1.67%` (printed `1.5%`), `4/561 = 0.71%` (printed `1.0%`), and `20/2672 = 0.75%` (printed `1.0%`). Kernel verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-obs-age-clean` (`contingency`): The labour-observation maternal age distribution across all five age bands sums exactly to `926, 682, 408` and `2016` total, and all checked percentages match to 1 decimal place. Kernel verdict: `REPRODUCED_CLEAN`.
4. `chk-t6-or-age15-19-clean` (`table_ratio_and_subgroup`): For `OR 1.9 (95% CI 1.4–2.6)`, the geometric midpoint `1.908` agrees with `1.9`. Kernel verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under standard multivariable logistic regression in SAS 9.4 (as described in the Methods), Wald 95% confidence intervals are symmetric on the log-odds scale. With an odds ratio near `1.2` and lower bound `1.0`, the symmetric upper bound is approximately `1.44` to `1.50`, matching the adjacent Table 6 entry `1·2 (1·0–1·5)` for non-consented vaginal examination; printing `2·5` is consistent with a single-digit typographical or transcription mismatch (`2·5` versus `1·5`). In Table 1, the community-survey `Other†` cell for Ghana (`14 [1·5%]`) matches the labour-observation Ghana cell (`14 [1·5%]` out of `926`, where `14/926 = 1.51%`), and `4 (1·0%)` and `20 (1·0%)` match `4/408 = 0.98%` and `20/2016 = 0.99%`, suggesting spillover from labour-observation counts or percentages while singleton plus twins already accounted for all `2672` surveyed women.

## Falsification Checks & Alternative Explanations

We checked whether an asymmetric confidence interval method (such as profile likelihood, exact logistic regression, or Firth penalised regression) was disclosed in the Methods (`cesec20`) or Table 6 footnotes; none is reported, and all other 40+ odds ratios across Tables 3 and 6 are log-symmetric (note that `0·2 (0·0–0·8)` in Table 3 reflects rounding of a positive lower bound below `0.05` to one decimal place). For Table 1, we checked footnote `‡`, which specifies `2727 babies` for sex of baby (`2617 + 2*55 = 2727`), confirming that `Number of babies at most recent birth` is a woman-level variable (`2617 + 55 = 2672`) where an extra `Other†` row cannot reconcile with the column denominators.

## Limitations & Scope of Verdict

This audit examined the JATS XML full text and tables; the online appendix (`pp 3–14`) and raw individual-level survey datasets were not fetched. The two confirmed discrepancies are localized to a single confidence-interval upper bound in Table 6 and a single sub-row in Table 1 and do not alter the study's primary prevalence estimates or multivariable conclusions.
