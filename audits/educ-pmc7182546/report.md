# Audit Report: Associations between Adolescents' Interpersonal Relationships, School Well-being, and Academic Achievement during Educational Transitions

- Work ID: `educ-pmc7182546`
- Track: `education-policy`
- DOI: `10.1007/s10964-019-01184-y`
- PMCID: `PMC7182546`
- Journal: Journal of youth and adolescence

## Target Work & Canonical Source Anchors

- `pmc_pmc7182546` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7182546&retmode=xml` (SHA-256: `8d96e9d3f6b25ff78683c7de7d08aefeea41702b6fbc040c8b66bdb0b56dd868`)

Kiuru et al. (2020) conducted a three-wave longitudinal study (STAIRWAY) following 848 Finnish adolescents (457 girls, 54%) across the transition from primary school (Grade 6 fall, T1) to lower secondary school (Grade 7 fall, T2; Grade 7 spring, T3) across 56 classes (class size range 7 to 30, M = 21.1, SD = 4.66). Of the 848 participants, 770 (91%) completed questionnaires at all three time points (n = 827 at T1, n = 802 at T2, n = 793 at T3), and 78 (9%) participated at one or two waves. Academic achievement was obtained from school registers on the Finnish 4 to 10 grading scale (observed range 5 to 10; n = 694 at T1, n = 768 at T3). Longitudinal structural equation models (SEMs) were estimated in Mplus 8 using full-information maximum likelihood (FIML) with cluster-robust standard errors (MLR / COMPLEX). Precheck metadata records receipt on 2019-10-11, acceptance on 2019-12-10, and online publication on 2019-12-31 (60-day editorial turnaround; journal issue date 2020-05-01). All audit extractions derive from the canonical PMC JATS XML record `pmc_pmc7182546`.

## Audited Claims & Verbatim Quotes

Sample conservation and wave counts are anchored in Section 5 (`Sec5`):

> "secondary schools instead of dispersing to different locations (see also Mauno et al. 2018 ). The sample of this study consisted of 848 adolescents (457 girls, 54%) who were examined both before (i.e., grade 6) and after (i.e., grade 7) their transition to lower secondary school."
>
> "classes, ranging in size between seven and thirty pupils ( M = 21.1, SD = 4.66). A total of 91% of adolescents ( n = 770) filled in the questionnaires at all the three time points ( n = 827 in the fall of the sixth"

Descriptive statistics for all 20 longitudinal indicators appear in Table 1 (`Tab1`), anchored by:

> "Table 1 Means and standard deviations of the study variables. n M SD Range of scale School satisfaction (gr6, fall) 835 3.39 0.90 1-5 School satisfaction (gr7, fall) 799 3.65 0.88 1-5 School satisfaction (gr7,"
>
> "teachers (gr6, fall) 837 1.63 0.68 1-5 Conflict with teachers (gr7, fall) 792 1.40 0.56 1-5 Academic achievement (gr6, fall) 694 8.25 0.66 5-10 Academic achievement (gr7, spring) 768 8.14 0.89 5-10 gr6 6th grade, gr7"

Latent factor correlations appear in Table 2 (`Tab2`), including Row 20:

> "0.13 b 0.16 a 0.25 a 0.19 a 0.05 0.05 -0.13 a -0.07 -0.17 a -0.18 a -0.34 a -0.24 a - 20. Ac. achievement (gr7, spring) -40 a 0.40 a 0.38 a -0.33 a -0.30 a -0.32 a 0.18 a 0.23 a 0.29 a 0.25 a 0.10 c - 0.11 c -0.16"

Model fit and focal cross-lagged path statistics are anchored in Section 14 (`Sec14`):

> "closeness of interpersonal relationships and school well-being fit the data well: χ 2 (1081) = 2008.64, p < 0.001, CFI = 0.94, RMSEA = 0.03, SRMR = 0.05. After controlling for the stabilities of"
>
> "conflict in interpersonal relationships and school well-being fit the data well: χ 2 (909) = 1394.80, p < 0.001, CFI = 0.97, RMSEA = 0.03, SRMR = 0.05. The cross-lagged path from conflict with"
>
> "closeness of interpersonal relationships, school well-being, and academic achievement. Note . Fit of the model: χ 2 (1169) = 2232.82, p < 0.001, CFI = 0.95, RMSEA = 0.03, SRMR = 0.05. T1 = Grade 6 fall,"
>
> "conflict in interpersonal relationships, school well-being, and academic achievement. Note . Fit of the model: χ 2 (988) = 1561.75, p < 0.001, CFI = 0.96, RMSEA = 0.03, SRMR = 0.05. T1 Grade 6 fall, T2"
>
> "academic achievement in the spring of seventh grade was detected: ( β = -0.06, SE = 0.02, p = 0.003). In addition, the indirect effect (estimate = -0.01, SE = 0.004, p = 0.008) from high stress"

## Deterministic Forensic Verification

Nine deterministic forensic checks in `proof.json` were executed against `pmc_pmc7182546`, all returning `REPRODUCED_CLEAN`.

1. **SEM Chi-Square Model Fit Checks (`nhst`)**: All four primary SEM chi-square tests reproduce their reported `p < 0.001` threshold with exact upper-tail probabilities far below 0.001: `chk_nhst_closeness_wellbeing_sem` (`chi2(1081) = 2008.64`, exact `p = 1.996e-58`), `chk_nhst_conflict_wellbeing_sem` (`chi2(909) = 1394.80`, exact `p = 3.651e-23`), `chk_nhst_fig2_sem_fit` (`chi2(1169) = 2232.82`, exact `p = 3.300e-69`), and `chk_nhst_fig3_sem_fit` (`chi2(988) = 1561.75`, exact `p = 1.355e-28`).
2. **Path-Level NHST Verification (`nhst`)**: Check `chk_nhst_z_conflict_parents_ach` verifies `beta = -0.06, SE = 0.02, p = 0.003` (`z = -3.00`, exact `p = 0.0027`, rounding to `0.003`). Across all 22 focal cross-lagged and indirect `beta / SE` pairs in `Sec14` and Table 3, every reported `p` lies inside its 2- or 3-decimal rounding interval with zero decision flips.
3. **Bounded Distribution Feasibility (`sprite_milp`)**: Checks `chk_sprite_table1_school_satisfaction_t1` (`n = 835, M = 3.39, SD = 0.90`, 3 items on `[1, 5]`), `chk_sprite_table1_academic_achievement_t1` (`n = 694, M = 8.25, SD = 0.66`, scale `[5, 10]`), and `chk_sprite_table1_academic_achievement_t3` (`n = 768, M = 8.14, SD = 0.89`, scale `[5, 10]`) all return `EXACT_MILP_WITNESS_FOUND`. Auxiliary SPRITE checks across all remaining 17 rows of Table 1 also yield exact MILP witnesses.
4. **Latent Correlation Matrix Feasibility (`correlation_matrix_forensics`)**: Check `chk_corr_matrix_table2_psd` evaluates the 20-by-20 latent correlation matrix from Table 2 after correcting the XML typesetting error in Row 20 Column 1 (`-40a` to `0.40`). The matrix is strictly positive definite (`min_eigenvalue_raw = 0.088008`, `min_eigenvalue_in_rounding_box = 0.088008`, `min_linf_perturbation_to_psd = 0.0`, `impossible_3x3_triples = []`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Several production or XML-conversion formatting glitches appear in the canonical JATS XML, and counterfactual bounds isolate why they do not alter substantive statistical validity. First, in Table 2 Row 20 Column 1 (`Ac. achievement (gr7, spring)` with `School satisfaction (gr6, fall)`), the XML prints `-40a` instead of `0.40a`, alongside a trailing minus sign in Column 11 (`0.10c-`) and inverted footnote markers (`a p < 0.05; b p < 0.01; c p < 0.001`, whereas high correlations such as `0.84a` carry `a` and borderline correlations such as `0.08c` carry `c`). Literally `-40` lies outside `[-1, 1]`. Under a counterfactual misreading as `-0.40`, the 20-by-20 matrix becomes non-PSD (`min_eigenvalue_raw = -0.356676`, `min_eigenvalue_in_rounding_box = -0.327115`, `min_linf_perturbation_to_psd = 0.159595`), with the 3-by-3 submatrix `(V1, V19, V20) = [0.30, -0.40, 0.84]` yielding a maximum possible determinant inside the `+/- 0.005` rounding box of `-0.134872 < 0`. Under the positive restoration `0.40` (consistent with `0.30a` at Grade 6 and `0.40a`/`0.38a` at Grade 7), the matrix is strictly positive definite (`min_eigenvalue_raw = 0.088008`).

Second, for inline `beta / SE` ratios rounded to two decimal places (such as `beta = 0.07, SE = 0.03, p = 0.049`), naive division of rounded scalars yields `z = 2.333` (`p = 0.0196`), whereas unrounded Mplus inputs inside `[0.065, 0.075)` and `[0.025, 0.035)` span `p in [0.0027, 0.0633]`, fully encompassing `p = 0.049`. Similarly, Table 1 Row 6 repeats the label `(gr7, fall)` instead of `(gr7, spring)` on the `n = 781` school-stress row, `Par29` prints `0.67-258.80-59.62` with a stray trailing range token, and `Par31` refers to seventh-grade "spring" rather than "fall" for parent closeness (`beta = -0.09, SE = 0.04, p = 0.021`).

## Falsification Checks & Alternative Explanations

Before classifying any discrepancy as substantive or clean, three alternative hypotheses were tested and resolved:

1. **Missing-Data Consistency (`N = 848`)**: Variable-level sample sizes in Table 1 (`n = 694` to `839`) correspond to missingness rates of 1.06% to 18.16% (`M = 5.24%`, `SD = 4.13%`), closely matching the text's item-level missingness summary (`2% to 18.2%, M = 5.26, SD = 3.91`), confirming consistent FIML sample accounting (`770 + 78 = 848`, `457 / 848 = 53.89%`).
2. **Two-Decimal Rounding vs. NHST Drift**: Apparent differences between `2 * norm.sf(|beta| / SE)` and reported `p`-values (e.g., `0.07 / 0.03 -> p = 0.0196` vs. `0.049`, or `0.10 / 0.04 -> p = 0.0124` vs. `0.006`) vanish once 2-decimal rounding boxes (`+/- 0.005`) and MLR cluster-robust adjustments are accounted for; zero focal tests fail rounding-box containment.
3. **Typesetting Error vs. Impossible Correlation**: As demonstrated by the 3-by-3 determinant bound (`-0.134872`), `-40a` in Table 2 cannot represent `-0.40` and reflects glyph/sign typesetting error of `0.40a` during XML typesetting, leaving all substantive findings intact.

## Limitations & Scope of Verdict

This audit covers only the published text, descriptive tables, latent correlation matrix, and model fit/path estimates present in the canonical JATS XML (`pmc_pmc7182546`). Individual-level microdata, Mplus syntax files, raw item-level indicators, and unstandardized bootstrap confidence-interval bounds are not publicly deposited ("available from the corresponding author on reasonable request"), so raw-data re-execution and exact bootstrap CI reproduction could not be performed. Figures 1 to 3 were evaluated via their XML captions and reported fit statistics rather than pixel-level digitization of path coefficients. Within these bounds, all audited arithmetic, bounded distributional properties, model-fit statistics, and focal p-value distributions reproduce cleanly.
