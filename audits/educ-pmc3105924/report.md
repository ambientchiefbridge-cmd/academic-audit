# Audit Report: Increased course structure improves performance in introductory biology

- Work ID: `educ-pmc3105924`
- Track: `education-policy`
- DOI: `10.1187/cbe.10-08-0105`
- PMCID: `PMC3105924`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3105924` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3105924&retmode=xml` (SHA-256: `2b84b7ba980eecf02ea4133198f3c42185721945c3901aabce689f7d5520bd1e`)

Freeman, Haak, and Wenderoth (2011) evaluated whether adding daily and weekly active-learning exercises and frequent formative assessments reduced failure rates (defined as a final course grade below `1.5` on a `4.0` scale) across six quarters of Biology 180 at the University of Washington taught by a single instructor (`Spring 2002` and `Spring 2003` low structure; `Spring 2005` and `Autumn 2005` moderate structure; `Autumn 2007` and `Autumn 2009` high structure). Initial 10-day enrollments listed in Table 2 totaled `331`, `345`, two sections of `173` (`346` total), two sections of `173` (`346` total), `342`, and `699` students (`2,409` enrollments), while Table 7 reports `2,309` graded students and Table 6 reports `2,357` students with a Predicted Grade. The canonical PubMed Central JATS XML records a received date of `2010-08-26`, an accepted date of `2011-02-25`, a publication year of `2011`, and handling editor Diane Ebert-May. No linked code repositories, ClinicalTrials.gov registrations, or raw student-level supplementary datasets accompany the canonical record.

## Audited Claims & Verbatim Quotes

All claims were anchored directly against the canonical JATS XML (`pmc_pmc3105924`) via `tools/desk.py quote`:

- Failure definition (Methods, `.//body`): "failure as a final course grade of <1.5. Except when noted, the analyses reported here include only those students who received a grade—meaning that students who dropped the course before the final exam were not included."
- Table 7 failure rates (`.//table-wrap[@id='T7']`): "structure High structure Spring 2002 Spring 2003 Spring 2005 Autumn 2005 Autumn 2007 Autumn 2009 Percentage of students < 1.5 18.2 15.8 10.9 11.7 7.4 6.3 n 324 333 330 333 336 653"
- Table 4a regression sample sizes (`.//table-wrap[@id='T4']`): "1.5 cutoff predicted by regression 206.4 206.6 210.1 211.1 215.8 204.0 213.0 n 323 335 174 156 333 336 653"
- Table 7 omnibus test (`.//body`): "students who took the final and received a grade, and were above and below the 1.5 threshold, confirms significant differences across quarters (Table 7 ; χ 2 = 44.7, df = 5; p ≪ 0.001)."
- Predicted Grade ANOVA (`.//body`): "An ANOVA indicates significant heterogeneity in Predicted Grades across quarters (Table 6 ; F = 13.2, df = 5, 2351, p ≪ 0.001)."
- Weighted Bloom's Index vs. PES regression (`.//body`): "exam) is -0.72, and a regression analysis shows that variation in the Weighted Bloom's Index explains 51% of the variation in the PES (Figure 2 ; F = 16.7, df = 1,16, p < 0.001)."
- GLM analysis of deviance (`.//table-wrap[@id='T4']` and `.//table-wrap[@id='T5']`): `Exam points + quarter` (`df = 5`, `Deviance = 3.473`, `p = 0.6274`) and `Predicted grade + quarter` (`df = 5`, `Deviance = 8.184`, `p = 0.1464`).
- Multi-model inference LRT (`.//table-wrap[@id='T8']`): `Structure + predicted` (`df = 5`, `AIC = 1610.27`, `ω = 0.47`, `logLikelihood = -800.14`, `LRT p = 0.027`) vs. `Predicted` (`df = 3`, `AIC = 1613.5`, `ΔAIC = 3.22`, `ω = 0.09`, `logLikelihood = -803.75`, `LRT p = 0.098`).

## Deterministic Forensic Verification

Seven deterministic checks were executed against the canonical XML in `proof.json`:

1. `chk_table7_contingency` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): For Table 7's six quarters (`n = [324, 333, 330, 333, 336, 653]`), five percentages match exact integer counts (`59/324 = 18.21%`, `36/330 = 10.91%`, `39/333 = 11.71%`, `25/336 = 7.44%`, `41/653 = 6.28%`), whereas Spring 2003 reports `15.8%` with `n = 333`. No whole-number count out of `333` rounds to `15.8%` (`52/333 = 15.62%`; `53/333 = 15.92%`).
2. `chk_table7_chi2_nhst` (`nhst` -> `REPRODUCED_CLEAN`): For `χ2 = 44.7, df = 5`, the exact p-value is `1.66e-8` (`< 0.001`).
3. `chk_table6_anova_nhst` (`nhst` -> `REPRODUCED_CLEAN`): Table 6 subgroup sizes (`327 + 338 + 334 + 328 + 339 + 691`) sum exactly to `N = 2,357` (`df2 = 2,357 - 6 = 2,351`), and `F(5, 2351) = 13.2` gives `p = 9.9e-13`. Summary-level ANOVA recalculation from Table 6 means and standard deviations yields `F = 13.33`, inside the `±0.005` rounding interval `[12.27, 14.48]`.
4. `chk_fig2_regression` (`regression_consistency` -> `REPRODUCED_CLEAN`): With `n = 18` exams (`df_resid = 16`) and `F = 16.7`, implied `R2 = 16.7 / 32.7 = 0.5107` (`r = -0.715`, `p = 0.00086`), matching `r = -0.72`, `51%` variance explained, and `p < 0.001`.
5. `chk_table4b_deviance` and `chk_table5_deviance` (`nhst` -> `REPRODUCED_CLEAN`): Both GLM deviance differences (`3.473`, `p = 0.6275` vs. `0.6274`; `8.184`, `p = 0.1464` exact) and interaction checks (`0.892`, `p = 0.9708`; `1.047`, `p = 0.9587`) reproduce cleanly.
6. `chk_table8_lrt_best` (`nhst` -> `REPRODUCED_CLEAN`): Comparing `Structure + predicted` (`logLik = -800.14, df = 5`) against `Predicted` (`logLik = -803.75, df = 3`) gives `2 * ΔLL = 7.22`, `df = 2`, `p = 0.02705` (reported `0.027`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 7, achieving `15.8%` with `n = 333` requires `52.45 <= k <= 52.78` failing students, which is impossible for discrete student counts. Comparing Table 7 against Table 4a reveals two unexplained cross-table sample-size shifts in the early quarters: `Spring 2002` is `323` in Table 4a versus `324` in Table 7, and `Spring 2003` is `335` in Table 4a versus `333` in Table 7, while all four subsequent quarters (`330`, `333`, `336`, `653`) match identically. Dividing `53` failing students by Table 4a's Spring 2003 denominator (`53 / 335`) equals `15.8209%`, which rounds to `15.8%`. Under either `52` or `53` failing students out of `333` (or `335`), the six-quarter Pearson `χ2` remains `44.11` to `44.96` (`p < 2.2e-8`), so the substantive trend across quarters is unchanged.

Two secondary discrepancies outside the kernel schemas also emerged during verification. First, in Table 8, true Akaike weights computed from `ΔAIC = [0, 3.22, 3.40, 293, 302.02]` are `[0.723, 0.145, 0.132, 0.000, 0.000]`, whereas Table 8 reports `ω = [0.47, 0.09, 0.43, 0, 0.01]`. That distortion occurs because row 3 (`Structure × predicted`, `AIC = 1613.68`) matches using the adjacent difference `1613.68 - 1613.50 = 0.18` rather than `ΔAIC = 3.40` inside `exp(-Δ / 2)` (`[1, 0.1999, 0.9139] / 2.1138 = [0.473, 0.095, 0.432]`), and `Null` (`ΔAIC = 302.02`) receives `0.01` despite `exp(-151.01) ~ 2.6e-66`. Second, the high-structure GLMM p-value is printed as `p = 0.00004` in Results text and `p = 0.0004` in the Figure 3 caption.

## Falsification Checks & Alternative Explanations

Before confirming the Table 7 discrepancy, three benign explanations were tested and ruled out:
1. Rounding rules: Both half-up and half-even rounding map `52/333` to `15.6%` and `53/333` to `15.9%`; neither enters `[15.75%, 15.85%)`.
2. Fractional or weighted student counts: Methods specifies that failure rate analyses count students who took the final exam and received a grade below `1.5` after excluding drops and academic-integrity removals. Table 7 contains no footnote indicating weighted, imputed, or fractional counts.
3. Table 4a vs. Table 7 sample definition: Both Table 4a and Table 7 analyze final-grade recipients (`n = 330, 333, 336, 653` match identically across 2005–2009), yet Spring 2003 differs (`335` vs. `333`) with no explanatory footnote, and `53/335 = 15.82%` matches Table 7's `15.8%`.

## Limitations & Scope of Verdict

This audit inspected only the published JATS XML (`pmc_pmc3105924`). Student-level grade, exam, SAT-verbal, and UW GPA records were not publicly deposited, so raw GLMM estimates in Figure 3 (`n = 2,267`, `p = 0.00004` vs. `0.0004`), Table 4b's residual degrees of freedom (`2,303`, implying `N = 2,305` vs. Table 4a's `2,310`), and Table 8's underlying model log-likelihoods could not be re-fitted from microdata. The confirmed verdict applies strictly to the localized percentage-denominator contradiction in Table 7 (`15.8%` at `n = 333`) and does not overturn the study's statistical inference that course failure rates fell across the higher-structure Biology 180 cohorts.
