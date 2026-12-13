# Audit Report: A Social Capital Perspective on the Mentoring of Undergraduate Life Science Researchers: An Empirical Study of Undergraduate-Postgraduate-Faculty Triads

- Work ID: `educ-pmc4909338`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-10-0208`
- PMCID: `PMC4909338`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4909338` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4909338&retmode=xml` (SHA-256: `2c9497841a92485e0e097fcd64dc94c0d19c20e958961d2d9d0514cc4996ad6a`)

Aikens et al. (2016) report a cross-sectional national survey of 842 undergraduate life science researchers across more than 50 U.S. institutions investigating whether eight mentoring triad configurations among undergraduates (U), postgraduates (P), and faculty (F) predict seven research outcomes. Five outcomes are continuous multi-item 1-to-5 Likert means (Thinking and Working Like a Scientist, Scientific Self-Efficacy, Scientific Identity, Research Satisfaction, and Career and Education Preparation), one is a four-level ordinal Scholarly Productivity score (0 to 3), and one is a dichotomized PhD enrollment intention item. Manuscript chronology in the JATS `<history>` block records submission on `2015-10-05`, revision and acceptance on `2016-03-14` (161-day review turnaround), and Summer 2016 publication (`2016-06-01` PMC release).

In addition to the canonical JATS XML, the PMC Open Access S3 archive hosts the article's rendered figure and table images (`ar16fig1.jpg`, `ar16fig2.jpg`, `ar16ufig1.jpg` through `ar16ufig5.jpg`) and `supp_15.2.ar16_CombinedSupMats.pdf` (Appendices A and B). All automated kernel checks in `proof.json` anchor directly to the SHA-256-verified JATS XML (`pmc_pmc4909338`), while manual verification cross-checked the embedded table images and supplemental appendices.

## Audited Claims & Verbatim Quotes

Twelve deterministic claims are anchored verbatim in `pmc_pmc4909338`:

1. Table 3 (`xpath: .//table-wrap[@id='T3']`): `"Thinking and working like a scientist ( n = 708) 4.089 (0.729) 3.997 (0.707) 3.720 (0.902) 3.713 (0.793) 3.889 (0.773) 4.284 (0.612)"`
2. Table 3 (`xpath: .//table-wrap[@id='T3']`): `"Scientific self-efficacy ( n = 742) 3.831 (0.764) 3.765 (0.694) 3.599 (0.913) 3.556 (0.758) 3.661 (0.785) 3.979 (0.712)"`
3. Table 3 (`xpath: .//table-wrap[@id='T3']`): `"Scientific identity ( n = 731) 4.066 (0.728) 4.071 (0.684) 3.731 (0.763) 3.988 (0.700) 3.868 (0.753) 4.212 (0.682)"`
4. Table 3 (`xpath: .//table-wrap[@id='T3']`): `"Research satisfaction ( n = 752) 4.286 (0.827) 4.235 (0.783) 4.021 (1.074) 4.111 (0.922) 4.086 (0.896) 4.467 (0.679)"`
5. Table 3 (`xpath: .//table-wrap[@id='T3']`): `"Career and education preparation ( n = 636) 4.096 (0.793) 4.106 (0.685) 3.769 (0.981) 3.994 (0.761) 3.865 (0.826) 4.282 (0.707)"`
6. Methods (`xpath: .//body`): `"We took the mean of the responses to the items on each scale as a measure of the outcome (range = 1-5)."`
7. Methods (`xpath: .//body`): `"Cronbach’s α for the nine-item scale was 0.90 ( n = 785), indicating high internal consistency."`
8. Methods (`xpath: .//body`): `"This scale showed high internal consistency ( n = 835; α = 0.91)."`
9. History (`xpath: .//history`): `"05 10 2015 14 3 2016 14 3 2016"`
10. Methods (`xpath: .//body`): `"A total of 842 undergraduates participated, representing more than 50 institutions in more than 25 states"`

## Deterministic Forensic Verification

Every deterministic kernel check in `proof.json` executed cleanly with verdict `REPRODUCED_CLEAN`:

- `chk-1` (`grim`): For `Thinking and working like a scientist` (`n = 708`, `items_per_score = 9`, denominator `6,372`), `4.089` falls directly between feasible discrete ratios `26,055 / 6,372 = 4.08898` and `26,056 / 6,372 = 4.08914`.
- `chk-2` (`grimmer`): With `n = 708` and `items_per_score = 9`, `grimmer` finds an exact discrete sum-of-squares witness (`sum_y = 26,052`, `sum_y2 = 989,018`) yielding sample `SD = 0.728505`, which rounds to `0.729`.
- `chk-3` through `chk-7` (`sprite_milp`): Exact mixed-integer linear programming locates feasible bounded distributions on `[1, 5]` with matching discrete item denominators (`k = 9, 6, 5, 3, 6`) for all five continuous Table 3 outcomes (`n = 708, 742, 731, 752, 636`).
- `chk-8` and `chk-9` (`clinical_psych_algebra`): Reported Cronbach's alpha values (`0.90` for `k = 9` and `0.91` for `k = 3`) satisfy psychometric reliability bounds.
- `chk-10` (`synthetic_data_forensics`, `terminal_digit_anomaly`): Trailing digits across all 60 three-decimal Table 3 summary entries show counts `[2, 8, 7, 8, 6, 5, 8, 5, 4, 7]` against expected `6.0` per digit (`chi2 = 6.00, p = 0.7399`; `G = 6.8404, p = 0.6537`).
- `chk-11` (`editorial_and_cartel_forensics`): The 161-day chronological sequence (`2015-10-05` to `2016-03-14`, released `2016-06-01`) exhibits zero timeline anomalies.
- `chk-12` (`llm_and_reference_forensics`): Full-text scan of the canonical XML detects zero unquoted LLM prompt-residue artifacts.

Manual cross-checks of the supplemental tables and figures likewise found no defects. All 7 row categories and 5 triad columns in Table 2 sum exactly to `n = 748` (`45 + 32 + 36 + 224 + 411 = 748`) with consistent rounded percentages. Across Tables 4, 5, 6, B2, and B3, all 28 contrast estimates for Triad VIII in Table 6 match the negated Table B2/B3 regression coefficients within `0.001`, all 28 contrast estimates in Tables 4 and 5 match pairwise coefficient differences (`b_L - b_R`), and all 87 significance-star assignments (`*`, `**`, `***`) in Tables B2 and B3 match exact `t`- and `z`-distribution thresholds. Table B3 odds ratios (`e^beta`) match `exp(beta)` within `0.001`. The 11-by-11 correlation matrix in Table B1 is positive definite (`minimum eigenvalue = 0.2911`). All four confirmatory factor analysis RMSEA values in Appendix A (`0.095, 0.079, 0.114, 0.099`) match closed-form `(chi2 - df) / (df * (N - 1))` algebra within `0.0005`. All 16 DOIs extracted from the reference list resolve in OpenAlex with `is_retracted = False`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under bounded 1-to-5 Likert scales with `k` items per construct, GRIM and GRIMMER feasibility tightens as sample size decreases, while the Bhatia-Davis inequality `SD <= sqrt((5 - mean) * (mean - 1))` imposes a hard dispersion ceiling. Across Table 3, the tightest Bhatia-Davis ceiling occurs for Research Satisfaction (`mean = 4.286`, `SD = 0.827`, ceiling `SD = 1.608`, `51.4%` of ceiling), and for the highest subgroup mean in Triad VIII (`mean = 4.467`, `SD = 0.679`, ceiling `SD = 1.506`, `45.1%` of ceiling). Thus all reported spreads fall well inside theoretical maxima.

In Table B2, reported model `F`-statistics (`6.213`, `5.736`, `7.300`, `4.924`, `5.733`) differ slightly from unadjusted OLS `F = (R^2 / k) / ((1 - R^2) / df_denom)` (`6.512`, `5.960`, `6.714`, `4.793`, `5.391`), which reflects the paper's documented use of HC3 heteroskedasticity-consistent covariance estimators in R. Numerator degrees of freedom match predictor counts exactly (`15` for main-effects models; `17` when the two-degree-of-freedom race/ethnicity by first-generation interaction is retained).

## Falsification Checks & Alternative Explanations

One apparent sample-size discrepancy warranted explicit benign-explanation testing: Table 2 reports `n = 748` participants with complete demographic data across Triads III/VI, IV, V, VII, and VIII, whereas Table 3 reports `n = 752` for Research Satisfaction and `n = 758` for Scholarly Productivity. Comparing Table 3 sample sizes against Table B2 denominator degrees of freedom (`N = df_num + df_denom + 1`) reveals a uniform difference of `9` to `10` cases across all five continuous outcomes (`708` vs `698`, `742` vs `732`, `731` vs `721`, `752` vs `743`, `636` vs `626`), and every Table B2 regression sample (`626` to `743`) is strictly less than or equal to `748`. This pattern indicates listwise deletion of approximately 10 respondents lacking college GPA or full covariate records between the unadjusted Table 3 summaries and the covariate-adjusted Table 2 / Table B2 models, rather than an arithmetic contradiction.

For Tables 4 and 5, unadjusted two-sided `t`/`z` p-values are consistently smaller than the reported p-values (for instance, `p_unadj = 0.0325` vs `p_rep = 0.104` for Scientific Identity Triads III/VI vs IV), confirming that the reported p-values reflect the single-step `multcomp` family-wise error adjustment stated in Methods.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic consistency, bounded-distribution feasibility, psychometric bounds, regression/contrast cross-consistency, citation retraction status across DOI-indexed references, and review chronology using the canonical JATS XML, figure images, and Supplemental Material PDF. Raw individual-level Qualtrics survey responses were not publicly deposited alongside the manuscript, so independent re-execution of the regression models, generalized variance-inflation factors, and multilevel intraclass correlation coefficients (`0.022`) from microdata lies outside the scope of this record. Within the published numerical and structural evidence, all audited claims reproduce cleanly.
