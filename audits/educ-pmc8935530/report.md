# Audit Report: Pathways to Student Motivation: A Meta-Analysis of Antecedents of Autonomous and Controlled Motivations

- Work ID: `educ-pmc8935530`
- Track: `education-policy`
- DOI: `10.3102/00346543211042426`
- PMCID: `PMC8935530`
- Journal: Review of educational research

## Target Work & Canonical Source Anchors

- `pmc_pmc8935530` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8935530&retmode=xml` (SHA-256: `63242d74cfd872e857af04bd17302ab8b84ff41d5089c0701cc6674d6a92b870`)

Bureau, Howard, Chong, and Guay (2022) conducted a random-effects meta-analysis with robust variance estimation (`robumeta` in R) testing Self-Determination Theory pathways linking teacher and parental autonomy support to basic psychological need satisfaction (autonomy, competence, relatedness) and five academic motivation types (amotivation, external regulation, introjected regulation, identified regulation, and intrinsic motivation). The published study reports 144 samples (`79,079` participants across `1,718` correlation coefficients; sample sizes `26` to `4,566`, mean `543`, mean age `16.55` years, `45.46%` male), followed by relative weight analysis (RWA) and weighted-covariance generalized least squares meta-analytic structural equation modeling (W-COV GLS MASEM) across three specifications (Model 1 pairwise deletion with all variables, harmonic mean `N = 9,079`; Model 2 multiple imputation without parent autonomy support, total `N = 76,477`; Model 3 pairwise deletion without parent autonomy support, harmonic mean `N = 13,812`). The article lists a publication date of February 1, 2022 (`2021-09-11` online first in PubMed/PMC metadata) and links supplementary files on OSF (`https://osf.io/pje9t/?view_only=b8028e21a5f3450383e368f3668b9245`).

## Audited Claims & Verbatim Quotes

All claims and numeric tables audited below were extracted directly from the canonical JATS XML (`pmc_pmc8935530`):

- Method sample count (`section5`):
  > "The final database consisted of 144 samples (98 published, 47 unpublished), including a total of 1,718 correlation coefficients from 79,079 participants"
- Meta-analytic procedure (`section5`):
  > "Meta-analytic calculations were conducted using the “robumeta” package within the R software ( Fisher & Tipton, 2015 ), and random-effects models"
- Relative weight analysis procedure (`section5`):
  > "Relative weight analysis (RWA) was conducted with the R software package ( Tonidandel & LeBreton, 2015 ). Using meta-analytic associations"
- Table 1 autonomy rows (`table1-00346543211042426`):
  > "Autonomy Amotivation 29 13,439 -.34 -.44 -.23 .05 .10 97.81 External 46 18,842 -.04 -.12 .04 .04 .09 97.17"
  > "Introjected 42 17,920 .23 .17 .29 .03 .04 94.86 Identified 42 18,395 .48 .41 .56 .04 .04 94.50 Intrinsic 52 23,759 .57 .50 .63 .03 .04 94.88"
- Table 1 relatedness rows (`table1-00346543211042426`):
  > "Relatedness Amotivation 29 13,885 -.30 -.38 -.23 .04 .04 95.04 External 45 20,175 .01 -.05 .07 .03 .06 96.29"
  > "Introjected 45 20,175 .21 .15 .26 .03 .04 94.37 Identified 44 20,338 .44 .39 .49 .02 .02 91.73 Intrinsic 56 27,209 .44 .39 .48 .02 .03 93.15"
- Table 2 need intercorrelations (`table2-00346543211042426`):
  > "Table 2 Correlations between basic psychological needs Autonomy Competence Relatedness Autonomy — 58 55 Competence .768 — 56 Relatedness .648 .638"
- Table 3 relative weight analysis (`table3-00346543211042426`):
  > "Amotivation .15 30.34 46.90 22.77 External .004 62.43 14.27 23.30 Introjected .06 35.16 35.58 29.27 Identified .30 29.96 44.38 25.66 Intrinsic .38 39.30 42.33 18.38 Average (weighted by R2) 34.49 43.21 22.31"
- Table 4 Model 2 (`table4-00346543211042426`):
  > "2 MI—No parent AS Autonomy .38 .62 — Competence .20 .45 — Relatedness .25 .50 — Amotivation .16 -.18 (-.14)"

## Deterministic Forensic Verification

Seven deterministic checks in `proof.json` pass against `pmc_pmc8935530`:

1. `table2_needs_psd` (`correlation_matrix_forensics`, `mode="psd_feasibility"`): The 3x3 correlation matrix among Autonomy, Competence, and Relatedness (`r_AC = .768`, `r_AR = .648`, `r_CR = .638`, `decimals = 3`) has eigenvalues `[0.231783, 0.397117, 2.371101]`. Its minimum eigenvalue is positive without rounding perturbation, confirming positive definiteness.
2. `table3_amotivation_ols` (`correlation_matrix_forensics`, `mode="ols_reconstruction"`): Combining Table 2 with Table 1 correlations for amotivation (`[-.34, -.38, -.30]`, `n = 13,439`) yields a positive-definite 4x4 matrix (`min_eig = 0.2305`) and OLS `R^2 = 0.1529`, matching Table 3 (`R^2 = .15`) within rounding.
3. `table3_external_ols` (`correlation_matrix_forensics`, `mode="ols_reconstruction"`): Combining Table 2 with Table 1 correlations for external regulation (`[-.04, -.01, .01]`, `n = 18,842`) yields a positive-definite 4x4 matrix (`min_eig = 0.2311`) and OLS `R^2 = 0.0042`, matching Table 3 (`R^2 = .004`).
4. `table3_introjected_ols` (`correlation_matrix_forensics`, `mode="ols_reconstruction"`): Combining Table 2 with Table 1 correlations for introjected regulation (`[.23, .23, .21]`, `n = 17,920`) yields a positive-definite 4x4 matrix (`min_eig = 0.2318`) and OLS `R^2 = 0.0633`, matching Table 3 (`R^2 = .06`).
5. `table3_identified_ols` (`correlation_matrix_forensics`, `mode="ols_reconstruction"`): Combining Table 2 with Table 1 correlations for identified regulation (`[.48, .53, .44]`, `n = 18,395`) yields a positive-definite 4x4 matrix (`min_eig = 0.2288`) and OLS `R^2 = 0.3041`, matching Table 3 (`R^2 = .30`).
6. `table3_intrinsic_ols` (`correlation_matrix_forensics`, `mode="ols_reconstruction"`): Combining Table 2 with Table 1 correlations for intrinsic motivation (`[.57, .58, .44]`, `n = 23,759`) yields a positive-definite 4x4 matrix (`min_eig = 0.2317`) and OLS `R^2 = 0.3751`, matching Table 3 (`R^2 = .38`).
7. `table1_autonomy_intrinsic_ci` (`regression_consistency`): For Autonomy with intrinsic motivation (`rho = .57`, `SE = .03`, `k = 52`, `df = 51`), the point estimate sits inside its reported 95% confidence interval `[.50, .63]` and matches the symmetric t-interval `[0.5098, 0.6302]` within `0.01`.

Independent Python verification outside the kernel also confirmed that Johnson's relative weight percentages (`RW %`) and `R^2`-weighted averages (`[34.49, 43.21, 22.31]`) in Table 3 reproduce Table 1 and Table 2 inputs to within `0.01%`, that all 25 rows of Table 1 contain their point estimates within their reported 95% confidence intervals, and that Table 4 single-predictor need equations (`R^2 = beta^2` in Models 2 and 3) and all 20 indirect path products match the reported values within two-decimal rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In meta-analytic relative weight and structural modeling, the shared predictor correlation matrix (`Table 2`) and predictor-outcome correlations (`Table 1`) tightly constrain feasible explained variance (`R^2`), relative weights, and indirect paths. Across Table 3, every reported `R^2` (`0.15`, `0.004`, `0.06`, `0.30`, `0.38`) and every relative weight percentage sits inside the rounding-box bounds implied by two-decimal `Table 1` and three-decimal `Table 2` inputs.

Counterfactual testing resolves a minor narrative discrepancy observed in the Results prose. In `section10`, the text summarizes relatedness correlations as `-.38, -.02, .23, .53, and .58`, almost duplicating the preceding competence sentence (`-.38, -.01, .23, .53, and .58`) rather than quoting Table 1 (`-.30, .01, .21, .44, and .44`). Substituting the prose values (`[.57, .58, .58]`) for intrinsic motivation into the OLS reconstruction shifts `R^2` from `0.3751` (`.38` in Table 3) to `0.4235` (`.42`). Because Table 3 reports `.38` and exact relative weights (`39.30%`, `42.33%`, `18.38%`) derived from `[.57, .58, .44]`, the downstream statistical analyses used the accurate Table 1 matrix rather than the prose transcription slip. Similarly, the prose sentence describing teacher autonomy support indirect effects on amotivation omits a minus sign on the upper bound (`-.10 to .14`), whereas Table 4 lists `-.10`, `-.14`, and `-.12` across Models 1–3, and the Methods parenthetical lists `144 samples (98 published, 47 unpublished)` (`98 + 47 = 145`), a one-unit descriptive discrepancy not carried into the tables.

## Falsification Checks & Alternative Explanations

Before finalizing clean reproduction for every tabular check, we tested whether pairwise-deletion sample-size variation across `Table 1` (`k = 6` to `69`, `N = 4,810` to `40,789`) or RVE degrees-of-freedom adjustments could distort the matrix or interval reconstructions:

- Pairwise missingness and rounding tolerance: Because `Table 2` (`k = 55` to `58`) and `Table 1` (`k = 29` to `69`) pool overlapping rather than identical study subsets, pairwise correlation matrices can in principle become non-positive definite. All five 4x4 matrices and the 3x3 need matrix remained strictly positive definite (`min_eig >= 0.2288`), ruling out pairwise-deletion matrix infeasibility.
- Confidence interval width and Fisher-z symmetry: Across all 25 rows of Table 1, half-widths divided by `SE` range from `1.83` to `2.75`, with the widest ratio (`2.75`) occurring on parental autonomy support with amotivation (`k = 6`), consistent with small-sample `t`-distribution RVE intervals rather than standard normal intervals.
- Narrative slips vs. computational pipeline: Verifying Table 3's exact `R^2` and `RW (%)` figures against Table 1 and Table 2 rules out the hypothesis that the relatedness prose typo (`-.38, -.02, .23, .53, .58`) propagated into the RWA or MASEM pipelines.

## Limitations & Scope of Verdict

This audit verified the published JATS XML full text (`pmc_pmc8935530`), covering the meta-analytic correlation matrices, 95% confidence intervals, relative weight `R^2` and percentage decompositions, and MASEM single-predictor and indirect-effect identities across Tables 1–4. Three layers were outside the scope of local offline execution: (1) primary study effect sizes, coding sheets, and R scripts hosted externally on OSF (`https://osf.io/pje9t/?view_only=b8028e21a5f3450383e368f3668b9245`) were not downloaded or re-executed; (2) full 10x10 W-COV GLS pooled correlation matrices for MASEM Models 1–3 (including intercorrelations among the five motivation outcomes and teacher–parent autonomy support) are not printed in the article text, preventing direct OLS/SEM matrix inversion of Models 1–3 beyond internal structural identities; and (3) raster figures (`Figure 1`–`Figure 3`) and online supplemental moderator tables (`Tables S1`–`S5`) were not available in the canonical JATS XML bundle. Within the published article's tables, all audited statistical and matrix checks reproduced cleanly without mathematical error.
