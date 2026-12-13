# Audit Report: Parenting, Peer Relationships, Academic Self-efficacy, and Academic Achievement: Direct and Mediating Effects

- Work ID: `educ-pmc5736920`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2017.02120`
- PMCID: `PMC5736920`
- Journal: Frontiers in Psychology (2017)

## Target Work & Canonical Source Anchors

- `pmc_pmc5736920` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5736920&retmode=xml` (SHA-256: `6b111f764b251c1340751f575c3d2c4347a21b1bcb3955feb32dd886edbee2d4`)

This audit evaluates Llorca, Cristina Richaud, and Malonda (2017), a three-wave longitudinal study of Spanish adolescents from 11 secondary schools in Valencia, Spain. Of 500 adolescents initially evaluated, 417 participants (192 boys, 225 girls; Wave 1 mean age 14.70 years, SD = 0.68) completed all three survey waves. The paper estimates six separate recursive path-analysis models in AMOS 17.0 (Models 1, 3, and 5 for maternal parenting; Models 2, 4, and 6 for paternal parenting) linking Wave 1 authoritative and permissive parenting styles (`X1`, `X2`), Wave 2 peer relationships (`M1`: peer attachment, victimization, or aggression), Wave 3 academic self-efficacy (`M2`), and Wave 3 teacher-rated academic performance (`Y`), with three omitted paths to `Y` (`df = 3`).

## Audited Claims & Verbatim Quotes

- **Complete longitudinal sample (`N = 417`)** (`xpath: .//sec[@id='s3']`):
  > "Spanish adolescents were evaluated in a three-wave longitudinal study in Valencia, Spain. However, 400 and 17 adolescents fully completed all three surveys. The final sample consisted of 192 boys and 225 girls."
- **Headline conclusion on maternal permissiveness** (`xpath: .//abstract`):
  > "The mother's permissive style is an important positive predictor of aggressive behavior and a negative predictor of attachment to their peers."
- **Table 1 Pearson correlations (`N = 417`)** (`xpath: .//table-wrap[@id='T1']`):
  > "1. Authoritative Mother W1 - 0.65 ** 0.07 -0.03 0.25 ** -0.06 -0.09 0.28 ** -0.05"
  > "3. Permissive Mother W1 - 0.60 ** 0.06 -0.01 0.05 0.02 0.12 *"
- **Table 3 Model 1, Model 3, Model 4, and Model 5 path coefficients** (`xpath: .//table-wrap[@id='T3']`):
  > "Authoritative Mother W1 0.21 *** 0.19 *** Permissive Mother W1 -0.14 ** -0.09 Peer attachment W2 0.26 *** Academic self-efficacy W3 0.21 ***"
  > "Victimization W2 Authoritative Mother W1 -0.03 0.24 *** Permissive Mother W1 0.10 -0.12 ** Victimization W2 -0.02 Academic self-efficacy W3 0.21 ***"
  > "Aggressiveness W2 Authoritative Mother W1 -0.04 0.23 *** Permissive Mother W1 0.21 *** -0.07 Aggressiveness W2 -0.32 *** Academic self-efficacy W3 0.21 ***"
  > "Authoritative Father W1 -0.14 ** 0.22 *** Permissive Father W1 0.05 0.00 Victimization W2 -0.02 Academic self-efficacy W3"
- **Table 4 standardized indirect effects and 90% bootstrap CIs** (`xpath: .//table-wrap[@id='T4']`):
  > "Permissive mother—academic performance/aggression/academic self-efficacy -0.004 -0.001 0.002"

## Deterministic Forensic Verification

Because each path model in Figure 1 is recursive with observed variables only and mutually uncorrelated structural disturbances (`M1` regressed on `X1, X2`; `M2` regressed on `X1, X2, M1`; `Y` regressed on `M2`), the joint maximum-likelihood objective factors into independent conditional blocks whose ML path coefficients equal closed-form OLS regressions (`beta = R_XX^-1 r_Xy`) to machine precision (`max |OLS - ML| < 1e-12`). All 10 checks executed by `tools/verify_audit.py` are summarized below:

1. **`c1_table1_psd_clean`** (`correlation_matrix_forensics`, `REPRODUCED_CLEAN`): The 9x9 correlation matrix in Table 1 has minimum eigenvalue `0.2779` and is positive semi-definite.
2. **`c2_model1_mother_peer_attachment_ols`** (`correlation_matrix_forensics`, `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`): Reconstructing `Peer Attachment W2 ~ Authoritative Mother W1 + Permissive Mother W1` from Table 1 (`r12 = 0.07`, `r_Xy = [0.25, 0.06]`) gives exact slopes `[0.2470, 0.0427]` (feasible rounding-box intervals `[0.2415, 0.2525]` and `[0.0361, 0.0493]`). Table 3 reports `0.21***` and `-0.14**`. Both coefficients fall outside the feasible rounding box, and Permissive Mother W1 reverses sign from `+0.0427` (`p = 0.371`) to `-0.14**` (`p < 0.01`).
3. **`c3_model5_mother_aggression_ols`** (`correlation_matrix_forensics`, `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`): Reconstructing `Aggressiveness W2 ~ Authoritative Mother W1 + Permissive Mother W1` (`r_Xy = [-0.09, 0.05]`) gives exact slopes `[-0.0940, 0.0566]` (feasible intervals `[-0.0997, -0.0883]` and `[0.0507, 0.0625]`). Table 3 reports `-0.04` and `0.21***`, inflating the permissive-mother path from `+0.0566` (`p = 0.248`) to `+0.21***` (`p < 0.001`).
4. **`c4_model3_mother_self_efficacy_ols`** (`correlation_matrix_forensics`, `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`): Reconstructing `Academic Self-efficacy W3 ~ Authoritative Mother W1 + Permissive Mother W1 + Victimization W2` gives exact slopes `[0.2780, 0.0002, -0.0333]` (feasible intervals `[0.2721, 0.2839]`, `[-0.0068, 0.0071]`, `[-0.0401, -0.0265]`). Table 3 reports `[0.24***, -0.12**, -0.02]`.
5. **`c5_model4_father_victimization_ols`** (`correlation_matrix_forensics`, `CORRELATION_MATRIX_OR_OLS_IMPOSSIBILITY`): Reconstructing `Victimization W2 ~ Authoritative Father W1 + Permissive Father W1` (`r12 = 0.03`, `r_Xy = [-0.14, -0.05]`) gives `[-0.1386, -0.0458]` (feasible Permissive Father interval `[-0.0517, -0.0400]`), whereas Table 3 reports `[-0.14**, +0.05]`, reversing the sign of Permissive Father W1.
6. **`c6_table4_indirect_ci_containment`** (`regression_consistency`, `REGRESSION_CI_STAT_IMPOSSIBILITY`): Table 4 reports the indirect effect for Permissive Mother via Aggression and Academic Self-efficacy as `-0.004` with 90% CI `[-0.001, 0.002]`. The point estimate `-0.004` falls strictly below the lower confidence bound `-0.001`.
7. **`c7_model2_father_peer_attachment_ols_clean`** (`correlation_matrix_forensics`, `REPRODUCED_CLEAN`): Table 1 yields `[0.1814, -0.0454]`, matching Table 3 Model 2 (`0.19***`, `-0.04`).
8. **`c8_model6_father_self_efficacy_ols_clean`** (`correlation_matrix_forensics`, `REPRODUCED_CLEAN`): Table 1 yields `[0.1792, 0.0213, -0.3342]`, matching Table 3 Model 6 (`0.18***`, `0.02`, `-0.33***`).
9. **`c9_table2_model1_chi2_nhst_clean`** (`nhst`, `REPRODUCED_CLEAN`): `chi2(3) = 6.35` gives `p = 0.0958`, matching reported `p = 0.10`.
10. **`c10_table2_model5_rmsea_clean`** (`clinical_psych_algebra`, `REPRODUCED_CLEAN`): `chi2 = 8.81, df = 3, N = 417` gives `RMSEA = 0.0682`, matching reported `0.07`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Optimization across the entire `[-0.005, +0.005]` rounding hypercube of Table 1 demonstrates that rounding error cannot bridge any of the flagged maternal discrepancies. For `Permissive Mother W1 -> Peer Attachment W2` to reach `-0.14` given `r(Auth Mother, Peer Attachment) = 0.25` and `r(Perm Mother, Peer Attachment) = 0.06`, the correlation between Authoritative Mother and Permissive Mother would have had to be approximately `+0.60` rather than `+0.07` (which would simultaneously shift `Authoritative Mother -> Peer Attachment` to `+0.334` rather than `0.21`). Consistent with this structural divergence, exact ML model chi-square values computed directly from Table 1 are `12.46` (`p = 0.006`), `12.53` (`p = 0.006`), and `14.97` (`p = 0.002`) for Models 1, 3, and 5—exceeding Table 2's reported `6.35`, `6.44`, and `8.81` by `~6.1` points in every maternal model—whereas paternal Models 2, 4, and 6 match within `<= 0.73` chi-square units (`7.27`, `7.49`, `9.41` vs. `6.78`, `7.07`, `8.682`). In Table 4, replacing the lower CI bound `-0.001` with `-0.010` (matching the paternal row `-0.004 [-0.010, 0.001]`) illustrates how a single shifted digit or misplaced negative boundary produces the containment impossibility.

## Falsification Checks & Alternative Explanations

- **Pairwise missingness or attrition**: Excluded by Methods, which state that exactly `417` adolescents fully completed all three survey waves. Moreover, Models 2 and 6 (father models) reproduce Table 1's correlations within `0.009` across all paths, establishing that Table 1 and Table 3 derive from the same `N = 417` complete-case matrix in paternal analyses.
- **Undisclosed covariates or latent factors**: Excluded by Table 2's degrees of freedom (`df = 3` across all six models), which corresponds exclusively to 5 observed variables (`15` unique moments) minus `12` free parameters (2 exogenous variances, 1 exogenous covariance, 3 disturbance variances, 6 structural paths).
- **Reverse coding of Permissive Mother W1**: A sign flip on Permissive Mother W1 would invert `+0.0427` to `-0.0427` in Model 1 (still short of `-0.14` by `0.097`) and `+0.0566` to `-0.0566` in Model 5 (wrong sign relative to `+0.21`), failing to reconcile either model.
- **Multi-item scale bounds**: Although Table 1 CRPBI means (`1.61`–`2.22` on a 1–3 scale) would fail single-item SPRITE bounds (`k = 1`), the CRPBI subscales contain multiple items (`k >= 5`), making those means and SDs arithmetically feasible and therefore not flagged.

## Limitations & Scope of Verdict

This audit relies exclusively on the published JATS XML full text (`PMC5736920`), as no raw survey microdata or AMOS model syntax files were deposited alongside the article. Consequently, the audit cannot determine whether the maternal-model discrepancies in Table 3 and the confidence-interval boundary in Table 4 arose from reporting an earlier subset, variable mislabeling during model specification, or typographical errors during manuscript preparation. The verified findings establish only that the published path coefficients for Models 1, 3, 4, and 5 are mathematically incompatible with the published Table 1 correlation matrix, and that Table 4 contains a point estimate outside its reported 90% confidence interval.
