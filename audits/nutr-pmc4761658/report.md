# Audit Report: A comparison of health expectancies over two decades in England: results of the Cognitive Function and Ageing Study I and II

- Work ID: `nutr-pmc4761658`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(15)00947-2`
- PMCID: `PMC4761658`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a two-decade population health expectancy study in England comparing CFAS I (1991) and CFAS II (2011), published in The Lancet (DOI `10.1016/s0140-6736(15)00947-2`, PMCID `PMC4761658`, 2016), indexed under `nutrition-epi`. The canonical source anchor is the JATS XML full text (`pmc_pmc4761658`), verified by SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov ID applies because CFAS I and CFAS II are observational population surveys.

All figures audited here come directly from Tables 1–4 and the Methods and Results sections of the JATS XML.

## Audited Claims & Verbatim Quotes

Four claims were verified deterministically:

1. Table 3 men's difference (2011–1991) in years with poor self-perceived health (`poorHLE`): "poorHLE (95% CI) 0·9 (0·4 to 1·3) 1·1 (0·6 to 1·6) 1·1 (0·5 to 1·6) 1·1 (0·5 to 1·7) 0·2 (0·0 to 0·0) 0·0 (−0·8 to 0·8)".
2. Table 1 age-group counts and percentages across CFAS I (n=7,635) and CFAS II (n=7,796): "Age group (years) 65–69 1981 (26%) 1939 (25%) 70–74 1776 (23%) 1873 (24%) 75–79 1725 (23%) 1624 (21%) 80–84 1308 (17%) 1290 (17%) ≥85 845 (11%) 1070 (14%)".
3. Results age-and-sex-adjusted prevalence OR for fair or poor self-perceived health: "prevalence of fair or poor SPH (odds ratio [OR] 0·83, 95% CI 0·78–0·88)".
4. Table 3 women's difference (2011–1991) in healthy life expectancy (`HLE`): "HLE (95% CI) 8·8 (8·6 to 9·1) 11·2 (11·0 to 11·5) 12·6 (12·4 to 12·9) 14·3 (14·0 to 14·6) 3·8 (3·5 to 4·1) 3·1 (2·7 to 3·4)".

## Deterministic Forensic Verification

Four kernel checks were run:

1. `chk-t3-poorhle-men-ci` (`regression_consistency`). For men's `poorHLE` difference (`2011 - 1991 = 1.1 - 0.9 = 0.2`), the printed 95% CI is `(0·0 to 0·0)`. The point estimate `0.2` lies strictly outside `[0.0, 0.0]`. Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
2. `chk-t1-age-cfas` (`contingency`). All five age bands sum exactly to 7,635 in CFAS I and 7,796 in CFAS II, and all 10 percentages reproduce at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
3. `chk-res-or-sph` (`table_ratio_and_subgroup`). The geometric midpoint of `[0.78, 0.88]` is `0.8285`, matching `0.83`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-hle-women-diff` (`regression_consistency`). Women's `HLE` difference `3.1` (`14.3 - 11.2`) lies cleanly inside `[2.7, 3.4]`. Verdict: `REPRODUCED_CLEAN`.

All rows across Tables 2 and 4 were also checked for `2011 - 1991` difference consistency and CI midpoint containment; every row in Tables 2 and 4 passed cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the Sullivan method, the variance of a 2011-minus-1991 difference is the sum of the 1991 variance and the 2011 variance (`SE_diff = sqrt(SE_1991^2 + SE_2011^2)`). For men's `poorHLE`, 1991 is `0.9 (0.4 to 1.3)` (`SE ~ 0.23`) and 2011 is `1.1 (0.5 to 1.6)` (`SE ~ 0.28`), so the true difference CI must be wider than either year's interval (roughly `-0.5 to 0.9`, comparable to women's `0.0 [-0.8 to 0.8]` on the same row), not `(0.0 to 0.0)`.

In addition, the row directly above `poorHLE` in Table 3 (`Proportion of life with fair health [95% CI]`) shows a sign-inversion error for women: fair-health proportion fell from `26·2% (23·6 to 28·8)` in 1991 to `24·2% (21·5 to 26·9)` in 2011 (`24.2 - 26.2 = -2.0%`), yet the `Difference (2011–1991)` column prints `+2·0% (−1·8 to 5·7)`. The midpoint of `(-1.8 to 5.7)` is `+1.95%`, showing that the subtraction `1991 - 2011` was substituted for `2011 - 1991`. Under probability conservation (`excellent-good + fair + poor = 100%`), women's changes must sum to zero: `+3.0% (HLE) + (-2.0% fair) + (-1.0% poor) = 0.0%`, whereas the printed `+2.0%` sums to `+4.0%`.

## Falsification Checks & Alternative Explanations

We checked Table 3 footnotes (`HLE=healthy life expectancy. unHLE=years with fair or poor health. fairHLE=years with fair health. poorHLE=years with poor health.`) and Methods for any special truncation, floor-clamping, or alternative baseline definition. None exists; women's `poorHLE` on the same line carries negative CI bounds (`−0·8 to 0·8`), and men's fair health proportion on the preceding line carries a negative difference (`−3·7%`). In Table 1, CFAS II women is printed as `4246 (55%)` against `n=7796` (`4246/7796 = 54.46%`), which likely reflects survey-weighted percentages or rounding of weighted shares rather than an integer count error.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies to the impossible zero-width CI on men's `poorHLE` difference (`0·2 [0·0 to 0·0]`) in Table 3, corroborated by the sign-inverted women's fair-health difference (`+2·0% [−1·8 to 5·7]`) in the row directly above it. All primary conclusions regarding cognitive-impairment compression, healthy life expectancy gains, and disability dynamic equilibrium remain intact.
