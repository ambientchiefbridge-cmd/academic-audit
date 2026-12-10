# Audit Report: Benefits and Pitfalls of Multimedia and Interactive Features in Technology-Enhanced Storybooks: A Meta-Analysis

- Work ID: `educ-pmc4647204`
- Track: `education-policy`
- DOI: `10.3102/0034654314566989`
- PMCID: `PMC4647204`
- Journal: Review of educational research

## Target Work & Canonical Source Anchors

- `pmc_pmc4647204` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4647204&retmode=xml` (SHA-256: `ee5024a30138a01023e8129794063ad31dc934c3a25ce63fe434430fd4fbe5a7`)

Takacs, Swart, and Bus (2015) published a random-effects meta-analysis in *Review of Educational Research* (published December 1, 2015) synthesizing 43 primary studies (42 experimental and 1 quasi-experimental) comprising 57 study contrasts and 2,147 children aged 3 to 10 years (published 1980–2014) across English, Dutch, and Hebrew interventions. Primary outcomes compared technology-enhanced storybooks (multimedia-only, interactive-multimedia, and interactive-only) against traditional story-sharing conditions across story comprehension, expressive and receptive vocabulary, code-related literacy skills, and child engagement or communication. All forensic verification in this bundle is anchored exclusively to the canonical PubMed Central JATS full-text XML (`pmc_pmc4647204`, SHA-256 `ee5024a30138a01023e8129794063ad31dc934c3a25ce63fe434430fd4fbe5a7`), containing three summary tables and 37 reported p-value assertions, with no public raw effect-size spreadsheet or Comprehensive Meta-Analysis (CMA) project file deposited.

## Audited Claims & Verbatim Quotes

We extracted exact verbatim passages from `pmc_pmc4647204` using `tools/desk.py quote` covering the three flagged heterogeneity and moderator chi-square (`Q` / `Qbetween`) tests alongside clean benchmark passages from the Methods, Preliminary Analyses, Table 2, and Table 3:

1. **Comprehension measure-type moderator test** (`Results: Story comprehension`, `.//sec[@id='section12-0034654314566989']`):
   > "Thirteen contrasts assessed story comprehension with story retelling measures, 9 contrasts used story comprehension questions, and 15 were based on a combination of the two."
   > "on retelling, comprehension questions, or a combination of these measures, Q between (1) = 1.60, p = .45. A second moderator analysis comparing disadvantaged with nondisadvantaged children also did"
2. **Subject-design moderator test** (`Results: Preliminary Analyses`, `.//sec[@id='section12-0034654314566989']`):
   > "design. On average, studies with a between-subject design yielded an average effect of 0.33, k = 40, SE = 0.08, 95% CI = [0.17, 0.48], p < .01, which was significantly higher than studies incorporating"
   > "design, g + = -0.02, k = 17, SE = 0.11, 95% CI = [-0.24, 0.21], p = .89), Q between (2) = 6.25, p = .01. A likely explanation for this design effect is the role of interactive features as will be"
3. **Expressive vocabulary heterogeneity test** (`Results: Vocabulary learning`, `.//sec[@id='section12-0034654314566989']`):
   > "With regard to expressive vocabulary, 15 contrasts targeted book-based expressive word knowledge and 3 contrasts were based on a combination of book-based"
   > "average effect size for expressive vocabulary equaled 0.20. This effect was heterogeneous, Q (16) = 28.81, p = .04, so moderator analyses were performed. There was a significant effect for disadvantaged"
4. **Clean primary-table and summary benchmarks** (`Table 2`, `Table 3`, and `Preliminary Analyses`):
   > "between disadvantaged and nondisadvantaged samples ( Q between ) Story comprehension Overall 38 0.17 0.08 [0.01, 0.34] .04 Disadvantaged 13 0.22 0.15 [-0.08, 0.51] .15 Q between (1) = 0.13, p = .72"
   > "only Story comprehension 21 0.39 0.10 [0.20, 0.59] <.01 Expressive vocabulary 12 0.24 0.12 [0.004, 0.47] .046"
   > "multimedia and interactive features. This test revealed a significant contrast, Q between (2) = 12.10, p < .01."
   > "In total, 2,147 children between 3 and 10 years of age were included in the meta-analysis. The average sample size of the primary studies was 38.34 children ( SD = 21.52)."

## Deterministic Forensic Verification

All deterministic checks were executed via the base-branch forensic kernel in `tools/forensics/stat_consistency.py` and `tools/forensics/regression_consistency.py`. First, across all 20 rows of Table 2 and Table 3 and all 13 inline `(g+, SE, 95% CI, p)` tuples in the Results prose, `regression_consistency` confirmed exact algebraic agreement between `g+`, `SE`, and `95% CI` (`g+ ± 1.96 * SE`) within two-decimal rounding, and `nhst` z-tests (`g+ / SE`) matched reported p-values within 2-decimal rounding bounds. Specifically, `check-reg-t2-story-comp-overall` (`g+ = 0.17`, `SE = 0.08`, CI `[0.01, 0.34]`) and `check-reg-t3-mm-expr-vocab` (`g+ = 0.24`, `SE = 0.12`, CI `[0.004, 0.47]`, `p = .046`) returned `REPRODUCED_CLEAN`. Likewise, `check-grimmer-sample-size` confirmed integer consistency for the primary-study sample size summary (`N = 56` independent samples, sum = `2,147`, exact mean = `38.3393`, witness `sum_y2 = 107,775`, exact SD = `21.5156`, `REPRODUCED_CLEAN`), and 17 of the 20 reported `Q` / `Qbetween` chi-square tests—including `check-nhst-qbetween-story-type` (`Qbetween(2) = 12.10, p < .01`, exact `p = 0.00236`)—reproduced cleanly.

However, three `nhst` checks identified verified degrees-of-freedom and p-value discrepancies:
- `check-nhst-qbetween-assessment` (`MINOR_NHST_DRIFT`): For `Qbetween(1) = 1.60, p = .45`, `chi2(df=1, 1.60)` yields exact `p = 0.2059` (`abs_p_delta = 0.2441`), well beyond two-decimal rounding (`±0.005`), without crossing `alpha = 0.05`.
- `check-nhst-qbetween-design` (`MINOR_NHST_DRIFT`): For `Qbetween(2) = 6.25, p = .01`, `chi2(df=2, 6.25)` yields exact `p = 0.0439` (`abs_p_delta = 0.0339`), remaining `< 0.05` while exceeding the `.01` threshold.
- `check-nhst-q-expressive-vocab` (`DF_SAMPLE_SIZE_MISMATCH`): For `Q(16) = 28.81, p = .04`, the stated contrast count is `k = 18` (`15` book-based plus `3` combined; Table 2 `k = 18`), requiring `expected_df = 17` (`implied_undeclared_df_delta = 1.0`). At `df = 16`, `chi2(16, 28.81)` yields `p = 0.0252` (`abs_p_delta = 0.0148`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In all three flagged cases, replacing the printed parenthetical degrees of freedom with the degrees of freedom implied by the stated subgroup or contrast structure reproduces the published p-values to two decimal places:
1. For comprehension assessment type, three groups (`k = 13` retelling, `k = 9` comprehension questions, `k = 15` combined; `37` coded contrasts) require `df = 3 - 1 = 2`. Under `df = 2`, `chi2(2, 1.60) = 0.4493`, which rounds to the reported `.45`.
2. For subject design, two groups (`k = 40` between-subject vs. `k = 17` within-subject; `57` contrasts) require `df = 2 - 1 = 1`. Under `df = 1`, `chi2(1, 6.25) = 0.0124`, which rounds to the reported `.01`.
3. For expressive vocabulary heterogeneity, `k = 18` contrasts require `df = 18 - 1 = 17`. Under `df = 17`, `chi2(17, 28.81) = 0.0363`, which rounds to the reported `.04`.

Thus, the numeric `Q` statistics and `p` values in all three sentences correspond to the true model degrees of freedom (`df = 2`, `df = 1`, and `df = 17`), whereas the parenthetical df labels printed in the prose (`(1)`, `(2)`, and `(16)`) are off by 1. No significance decision at `alpha = 0.05` changes under either the printed or counterfactual degrees of freedom.

## Falsification Checks & Alternative Explanations

We tested benign alternative explanations across the Methods and Results sections (`methods_quote`, `model_adjustment_checked`, `tailedness_verified`, and `exclusions_searched`):
- **One-tailed vs. two-tailed tests**: Chi-square `Q` and `Qbetween` heterogeneity tests are strictly upper-tail tests (`stats.chi2.sf`), so two-tailed halving cannot explain `0.2059` vs. `.45`, `0.0439` vs. `.01`, or `0.0252` vs. `.04`.
- **Multiple-testing adjustments or mixed-effects F-tests**: The Methods section specifies standard random-effects `Q`-statistics in Comprehensive Meta-Analysis Version 2.0 with no Bonferroni or Holm p-value adjustment, and a `t`/`F` distribution with finite denominator df would yield larger, not smaller, p-values for `Qbetween(2) = 6.25` (`p = .044` vs. `.01`) and `Q(16) = 28.81` (`p = .025` vs. `.04`).
- **Undeclared contrast exclusions**: Where the authors excluded a contrast from a subgroup analysis, they stated it explicitly (e.g., excluding 1 uncoded contrast from the 38 story comprehension contrasts before the 37-contrast assessment test, and excluding 1 uncoded vocabulary contrast before separating receptive and expressive vocabulary). No exclusion is stated for expressive vocabulary (`k = 18` in both prose and Table 2), nor could an exclusion alter the group count `G` for `Qbetween` (`G = 3` assessment categories; `G = 2` design categories).

## Limitations & Scope of Verdict

This audit verified internal algebraic and distributional consistency across the published JATS XML text, Tables 1–3, sample-size summaries, and all 20 reported `Q` and `Qbetween` tests. Because raw primary-study means, standard deviations, within-subject pre-post correlations, and CMA variance weights were not deposited alongside the article, independent re-computation of individual study Hedges' `g` values in Table 1 or pooled random-effects `g+` estimates in Tables 2 and 3 from primary data was outside the scope of this record. The confirmed verdict reflects three localized degrees-of-freedom reporting mismatches in secondary heterogeneity and moderator tests (`Qbetween(1) = 1.60`, `Qbetween(2) = 6.25`, and `Q(16) = 28.81`) that do not alter the paper's substantive findings or `< 0.05` significance conclusions.
