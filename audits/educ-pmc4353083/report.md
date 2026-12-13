# Audit Report: Relations between intuitive biological thinking and biological misconceptions in biology majors and nonmajors

- Work ID: `educ-pmc4353083`
- Track: `education-policy`
- DOI: `10.1187/cbe.14-06-0094`
- PMCID: `PMC4353083`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4353083` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4353083&retmode=xml` (SHA-256: `c58d829a8500dd0acc5e5fdf10eef0053238203c34da70479ac36ef249cd4a14`)

Coley and Tanner (2015) assessed 137 first-year undergraduates at Northeastern University: 69 incoming biology, biochemistry, or behavioral neuroscience majors with AP Biology credit (score 4 or 5) and 68 nonmajors in introductory psychology with AP credit outside biology. Each student completed one of two six-item assessment forms drawn from 12 biological misconception statements (four hypothesized as teleological, four as essentialist, and four as anthropocentric; two per construal on each form), rated agreement on a 1-4 scale with option 5 ("don't know"), and wrote explanations coded by six blind raters (4/6 majority threshold). The JATS record documents receipt on 2014-06-15, acceptance on 2014-10-08 (115 days), and publication on 2015-03-02.

## Audited Claims & Verbatim Quotes

We anchored and verified all numerical claims across the Results text, Tables 3-4, and Figure 1:

> "One group, which we will refer to as 'biology majors' (n = 69)... The 'nonmajors' group (n = 68)..."

> "All together, 93% of biology majors agreed with at least one misconception statement, as did 98% of nonmajors."

> "Students rarely selected the 'don't know' option on the agreement scale (M = 0.28 times out of six opportunities). Not surprisingly, such responses were more frequent for nonmajors (M = 0.43) than for biology majors (M = 0.14, t(135) = 2.79, p = 0.006)."

> "the number of students agreeing with zero, one, or two statements did not vary by major for teleological misconceptions (chi2(2,137) = 0.68, p = 0.711)."

> "average agreement ratings were highest for teleological statements, intermediate for anthropocentric statements, and lowest for essentialist statements, F(2,268) = 69.26, p < 0.001... mean agreement was higher among nonmajors (M = 2.60) than among biology majors (M = 2.21, F(1,134) = 23.63, p < 0.001)"

> "ANOVA revealed that essentialist construals were more common than anthropocentric construals, which in turn were more common than teleological construals (F(2,270) = 3.63, p = 0.028). However, this pattern differed for biology majors versus nonmajors, as indicated by a significant interaction between construal and major (F(2,264) = 3.72, p = 0.025)."

## Deterministic Forensic Verification

Fifteen deterministic checks were executed against the canonical JATS XML:

1. **GRIM prevalence check on nonmajors (`ARITHMETIC_IMPOSSIBILITY`)**: Using `n = 68`, `reported_mean = 0.98`, `decimals = 2`, `items_per_score = 1`, no integer numerator `k` in `[0, 68]` produces `0.98` under standard rounding (`66/68 = 97.06%` rounds to `97%`; `67/68 = 98.53%` rounds to `99%`). For biology majors (`n = 69`), `93%` reproduces cleanly (`64/69 = 92.75%`).
2. **Subgroup weighted-mean conservation (`REPRODUCED_CLEAN`)**: For "don't know" frequencies, `(69 * 0.14 + 68 * 0.43) / 137 = 0.2839`, matching the reported pooled `M = 0.28` (`10/69 = 0.1449`, `29/68 = 0.4265`, `39/137 = 0.2847`).
3. **NHST consistency across all 15 reported tests (`REPRODUCED_CLEAN` on p-values)**: Every reported `t`, `F`, and `chi2` test matches its analytical p-value within `0.001` (`t(135) = 2.79 -> p = 0.00603`; `t(135) = 2.12 -> p = 0.03584`; `chi2(2) = 0.68 -> p = 0.71177`; `chi2(2) = 10.60 -> p = 0.00499`; `chi2(2) = 13.07 -> p = 0.00145`; `F(2,268) = 69.26 -> p < 0.001`; `F(1,134) = 23.63 -> p < 0.001`; `F(2,270) = 3.63 -> p = 0.02782`; `F(2,264) = 3.72 -> p = 0.02551`; plus six item-level chi-squares `p = 0.003` to `0.074`).
4. **Evidential fragility (`REPRODUCED_CLEAN`)**: Simonsohn p-curve over all 13 significant focal tests (`p < 0.05`) shows strong right-skew (`p_right_skew = 0.0`, `p_left_skew = 0.9996`, `p_inadequate_33 = 0.9167`).
5. **Editorial timeline and LLM residue (`REPRODUCED_CLEAN`)**: The 115-day review interval and clean JATS text show no procedural or boilerplate anomalies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the nonmajor overall misconception rate (`98%`), the adjacent feasible counts at `n = 68` are `66/68` (`97%`) and `67/68` (`99%`). Reproducing `98%` under standard rounding requires either an undeclared reduction to `n = 66` (`65/66 = 98.48%`) or floor truncation of `67/68 = 98.53%`.

Separately, the written-explanation construal ANOVA exhibits a structural degrees-of-freedom divergence. Methods specify a `2 (major) x 3 (construal) x 2 (form)` mixed ANOVA, and the preceding chi-square confirms `N = 136` (`69` majors, `67` nonmajors) in the written-explanation sample (`chi2(1, 136) < 1.00, p > 0.420`). In a `2 x 3 x 2` mixed model on `N = 136` (`4` between-subject cells), both the `construal` main effect and the `construal x major` interaction share error `df2 = 2 * (136 - 4) = 264`. While the interaction matches (`F(2, 264) = 3.72, p = 0.025`), the main effect reports `F(2, 270) = 3.63, p = 0.028` (`+6` error df). Under `2 x 3 x 2`, `df2 = 270` implies `N = 139`, exceeding the 137 enrolled students. Replacing `df2 = 270` with `264` at `F = 3.63` yields `p = 0.02787`, leaving the significance decision unchanged.

## Falsification Checks & Alternative Explanations

We tested benign explanations before finalizing either observation:
- **Alternative denominator for `98%`**: Could `1` nonmajor have been excluded (`n = 67`), matching the `N = 136` subsets in Essentialist and Anthropocentric chi-squares? Even at `n = 67`, `65/67 = 97.01%` (`97%`) and `66/67 = 98.51%` (`99%`) still cannot round to `98%`. Moreover, `chi2(2, 137) = 0.68` proves all 68 nonmajors had valid agreement data on teleological items (`61` agreed with one or two teleological items), ruling out `n <= 66` without undeclared exclusion.
- **Systematic truncation vs. standard rounding**: We checked all 12 other integer percentages reported in the Results prose (`93%`, `43%`, `23%`, `67%`, `39%`, `31%`, `9%`, `51%`, `28%`, `58%`, `88%`, `68%`). Ratios such as `64/69 = 92.75% -> 93%`, `46/69 = 66.67% -> 67%`, `26/67 = 38.81% -> 39%`, `6/69 = 8.70% -> 9%`, `35/69 = 50.72% -> 51%`, and `119/136 = 87.50% -> 88%` round upward from `.50`, establishing standard rounding rather than truncation across the manuscript.
- **Benign source for `df2 = 270`**: On `N = 136`, a one-way repeated-measures ANOVA (`construal` alone, omitting `major` and `form`) yields `df2 = 2 * (136 - 1) = 270`, whereas the stated `2 x 3 x 2` mixed ANOVA yields `df2 = 264`. Thus `F(2, 270)` reflects either an undeclared single-factor model for the main effect or a typographical `270`/`264` discrepancy, not a decision-altering error.

## Limitations & Scope of Verdict

This audit relies on the published JATS XML text, tables, and embedded figures; participant-level microdata and the raw predictor correlation matrix for Table 4 were not archived with the article. All 15 reported NHST p-values and Table 4 overall `r^2` significance stars reproduce accurately; only the nonmajor `98%` prevalence percentage fails deterministic GRIM arithmetic feasibility, alongside the secondary non-decision-flipping `df2` divergence (`270` vs. `264`) in the construal ANOVA. These observations describe published numerical and model-specification inconsistencies without inferring authorial cause.
