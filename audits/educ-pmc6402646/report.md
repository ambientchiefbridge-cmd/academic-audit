# Audit Report: Boost your brain, while having a break! The effects of long-term cognitively engaging physical activity breaks on children's executive functions and academic achievement

- Work ID: `educ-pmc6402646`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0212482`
- PMCID: `PMC6402646`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6402646` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6402646&retmode=xml` (SHA-256: `4996cc8588c2ed6548cd9bba557eadf13b5a91e9a309d588a95ccc98846511ab`)

Egger, Benzing, Conzelmann, and Schmidt (2019, *PLoS ONE*, received 2018-07-04, accepted 2019-02-03, published 2019-03-06) report a 20-week cluster-randomized school intervention in the Bern region, Switzerland. Twelve classes totaling 142 children aged 7 to 9 years (`M = 7.91`, `SD = 0.40`; 54.9% girls) were assigned across three conditions: combo (`n = 47`, high cognitive engagement and high physical exertion), aerobic (`n = 49`, low cognitive engagement and high physical exertion), and cognition (`n = 46`, high cognitive engagement and low physical exertion). Missing item values (3.9% at pre-test and 5.9% at post-test; Little's MCAR `chi2(20) = 13.93, p = .834`) were imputed using the expectation-maximization algorithm in SPSS 24.0 before running one-way ANOVAs on baseline and manipulation-check measures and pre-test-adjusted ANCOVAs on executive functions (updating, inhibition, shifting) and academic achievement (mathematics, spelling, reading). All extracted claims and tables were verified directly against the canonical PubMed Central JATS XML (`pmc_pmc6402646`).

## Audited Claims & Verbatim Quotes

In the main results section (`sec012`), the paper reports three ANCOVAs for executive functions with numerator degrees of freedom equal to 3:

> "three core EFs between pre- and post-test. The three separate ANCOVAs revealed that updating ( F (3, 138) = 0.16, p = .856, η p 2 = .002) and inhibition ( F (3, 138) = 0.68, p = .507, η p 2 = .010) did not differ significantly between the three groups. However, shifting differed significantly between the groups ( F (3, 138) = 4.68, p = .011, η p 2 = .064)."

In the immediately following paragraph (`sec012`), the paper reports the three academic achievement ANCOVAs with numerator degrees of freedom equal to 2:

> "For academic achievement, only mathematics differed significantly between the three groups ( F (2, 138) = 7.34, p = .001, η p 2 = .096)... No significant differences were found between the three groups in both spelling ( F (2, 138) = 1.26, p = .287, η p 2 = .018) and reading scores ( F (2, 138) = 1.46, p = .236, η p 2 = .021)."

Baseline comparability and gender composition are reported in `sec002` and Table 1 (`pone.0212482.t001`):

> "Altogether, 142 participants ranging from 7 to 9 years ( M = 7.91 years, SD = 0.40; 54.9% girls)... There were no significant differences between the three experimental conditions with respect to age ( F (2, 139) = 1.76, p = .176, η p 2 = .025), gender distribution (χ 2 (2) = 0.24, p = .887, Cramer’s V = .041)"

Table 1 reports male/female counts of `21/26` (combo, `n = 47`), `21/28` (aerobic, `n = 49`), and `22/24` (cognition, `n = 46`).

## Deterministic Forensic Verification

Seven deterministic checks in `proof.json` were executed against `pmc_pmc6402646`:

1. `chk_nhst_ef_updating` (`nhst`, `MINOR_NHST_DRIFT`): Printed `F(3, 138) = 0.16, p = .856` yields an exact analytical `p = 0.92306764` (`abs_p_delta = 0.06706764`). Significance at `alpha = 0.05` does not flip.
2. `chk_nhst_ef_inhibition` (`nhst`, `MINOR_NHST_DRIFT`): Printed `F(3, 138) = 0.68, p = .507` yields an exact analytical `p = 0.56571444` (`abs_p_delta = 0.05871444`). Significance at `alpha = 0.05` does not flip.
3. `chk_nhst_ef_shifting` (`nhst`, `MINOR_NHST_DRIFT`): Printed `F(3, 138) = 4.68, p = .011` yields an exact analytical `p = 0.00381328` (`abs_p_delta = 0.00718672`). Both values fall below `alpha = 0.05`, though `0.0038` crosses `alpha = 0.01`.
4. `chk_nhst_math_ancova` (`nhst`, `REPRODUCED_CLEAN`): Printed `F(2, 138) = 7.34, p = .001` yields `p = 0.00093474` (`abs_p_delta = 0.000065`) and `eta_p^2 = 0.0961` (reported `.096`).
5. `chk_nhst_baseline_age` (`nhst`, `REPRODUCED_CLEAN`): Printed `F(2, 139) = 1.76, p = .176` yields `p = 0.17585696` (`abs_p_delta = 0.000143`), matching summary-level ANOVA from Table 1 (`F = 1.76`).
6. `chk_contingency_gender_t1` (`contingency`, `REPRODUCED_CLEAN`): The 2x3 gender matrix `[[21, 21, 22], [26, 28, 24]]` sums exactly to `[47, 49, 46]` and `N = 142`, gives `78/142 = 54.93%` girls (reported `54.9%`), and produces uncorrected `chi2 = 0.2409, p = 0.886507` (reported `chi2(2) = 0.24, p = .887`).
7. `chk_synthetic_terminal_digits` (`synthetic_data_forensics`, `REPRODUCED_CLEAN`): Across 227 multi-decimal tokens with at least two decimal places parsed from Tables 1 through 3 (`235` total candidate tokens), trailing-digit frequencies (`0`–`9`) show no uniformity anomaly (`chi2 = 7.6696, p = 0.5678`; `G = 8.2532, p = 0.5088`).

Additional verification outside the primary seven checks confirmed that baseline ANOVAs (`PA level`, `SES`, `BMI`, `aerobic fitness`, `gross motor coordination`, `updating pre-test`), manipulation-check ANOVAs (`step counts`, `RCE`, `pleasure`), spelling (`F(2, 138) = 1.26, p = .287`) and reading (`F(2, 138) = 1.46, p = .236`) ANCOVAs, Little's MCAR test, and all 24 pre-minus-post delta values in Tables 2 and 3 match within `0.01` rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the printed degrees of freedom `(3, 138)`, reproducing the reported p-values requires substantially different F-statistics: `F = 0.2573` for `p = .856` (printed `0.16`), `F = 0.7801` for `p = .507` (printed `0.68`), and `F = 3.8524` for `p = .011` (printed `4.68`). Furthermore, the printed F-values at `df1 = 3` imply partial eta-squared values of `0.0035` (updating), `0.0146` (inhibition), and `0.0923` (shifting), deviating from the reported `.002`, `.010`, and `.064`.

In a three-group ANCOVA (`k = 3`) with one pre-test covariate (`c = 1`) and `N = 142`, the between-group numerator degrees of freedom equal `k - 1 = 2`, while the error denominator equals `N - k - c = 138`, matching the `F(2, 138)` notation used for mathematics, spelling, and reading. Recomputing the three executive-function ANCOVAs at `(2, 138)` yields `p = 0.8523` (`eta_p^2 = 0.0023`), `p = 0.5083` (`eta_p^2 = 0.0098`), and `p = 0.0108` (`eta_p^2 = 0.0635`), aligning simultaneously with all three reported p-values and all three reported partial eta-squared estimates within two-decimal F rounding.

## Falsification Checks & Alternative Explanations

Several alternative explanations for the `F(3, 138)` p-value discrepancies were tested and ruled out:

- **One-tailed vs. two-tailed reporting**: F-statistics are inherently upper-tail variance-ratio tests; halving or doubling tail areas does not reproduce `.856`, `.507`, or `.011` from `F(3, 138)`.
- **Multiple-comparison adjustment**: Methods explicitly state that Bonferroni-corrected post-hoc comparisons were applied only pairwise when the overall test proved significant, and multiplying `p(3, 138)` by 3 cannot yield `.856` or `.507` (which would exceed 1).
- **Covariate or group count differences**: Adding a second covariate or a fourth group would change `df2` (`137` for a fourth group with one covariate at `N = 142`, or `137` for two covariates across three groups), whereas `df2 = 138` matches `142 - 3 - 1 = 138` exactly.
- **Unrounded F rounding tolerance**: No F-value within `[0.155, 0.165]`, `[0.675, 0.685]`, or `[4.675, 4.685]` produces `.856`, `.507`, or `.011` under `F(3, 138)`. The pattern is uniquely explained by a numerator degrees-of-freedom reporting error (`df1 = 3` printed instead of `2`) in the executive-function paragraph, leaving the `alpha = 0.05` substantive conclusions unaffected.

## Limitations & Scope of Verdict

This audit covers only the canonical PubMed Central JATS XML (`pmc_pmc6402646`), its embedded summary tables, and reported test statistics. Individual participant microdata, SPSS syntax files, teacher implementation logs, and raw ActiGraph accelerometer files were not available for re-execution, and image-level pixel inspection of Figures 1 and 2 was outside this bundle's scope. Note also that class-level implementation-compliance ANOVAs (`F(2, 7) = 1.61, p = .267` and `F(2, 7) = 2.36, p = .165`) reproduce cleanly at `(2, 7)` and match summary F-values under 10 analyzed classes (`4, 3, 3`), though the Methods section reports 12 randomized classes without explicitly stating how many teachers returned compliance logs. The confirmed finding is limited to the numerical mismatch between the printed `F(3, 138)` degrees of freedom and the reported p-values and partial eta-squared values in the executive-function ANCOVA paragraph.
