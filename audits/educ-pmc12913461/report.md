# Audit Report: AI literacy and creative self-beliefs among Chinese college students: examining the underlying mechanisms and boundary conditions

- Work ID: `educ-pmc12913461`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1719970`
- PMCID: `PMC12913461`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc12913461` (`jats_xml`): PMC JATS XML of the article (source snapshot recorded in `source_snapshot.json`).

The study is a cross-sectional survey of 644 valid responses from Chinese college students, collected with self-report questionnaires in classroom settings. The sample is described in the methods as 270 males (41.9%) and 374 females (58.1%), with 280 freshmen (43.5%), 160 sophomores (24.8%), and 204 juniors (31.7%). The analysis uses PROCESS Model 4 for simple mediation and Model 15 for moderated mediation, with 5,000 bootstrap samples. The precheck found four tables and three figures. The figures were not examined, and no value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the sample composition, the printed correlation matrix (Table 1, N = 644), the regression fit statistics in Table 2 and Table 4, and the mediation effects in Table 3.

Verbatim anchors, extracted with `desk.py quote`:

- Table 1: "TABLE 1 The correlation of the main study variables ( N = 644). Variables M ± SD 1 2 3 4 5 6 7 8 9 10"
- Sample composition: "with 270 males (41.9%) and 374 females (58.1%). Academic year distribution included 280 freshmen (43.5%), 160 sophomores (24.8%), and 204 juniors (31.7%)."
- Retained sample: "After quality checks, 644 responses were retained as valid, representing a 94.2% response rate."

Printed values used in the checks. Table 1: a lower-triangle matrix of ten variables, with entries printed to two decimals, and significance markers at p < 0.05 and p < 0.01. Sample composition: 270 and 374 (sex), 280, 160 and 204 (academic year), each with printed one-decimal percentages. Table 3: total effect 0.575 (interval 0.511 to 0.638), direct effect 0.206 (0.137 to 0.274, 35.8%), indirect effect 0.369 (0.293 to 0.447, 64.2%).

## Deterministic Forensic Verification

Three checks were run. Each is substantive: one reconciles the full printed correlation matrix, and two reconcile printed counts to their printed total and percentages.

- chk-1 (Table 1, `correlation_matrix_forensics`, mode `psd_feasibility`): the ten-by-ten matrix, mirrored from the printed lower triangle, is feasible as a positive semi-definite matrix once each entry is allowed its two-decimal rounding box. No impossible three-variable subset was found. The raw printed matrix has a smallest eigenvalue of -0.0022, so as typed it is not exactly PSD, but the largest perturbation needed to reach PSD is 0.0013, which is below the half-unit of 0.005. Verdict REPRODUCED_CLEAN.
- chk-2 (sex composition, `contingency`): 270 and 374 sum to the printed N of 644. The percentages reproduce: 270/644 = 41.93, printed 41.9; 374/644 = 58.07, printed 58.1. Verdict REPRODUCED_CLEAN.
- chk-3 (academic year, `contingency`): 280, 160 and 204 sum to 644. The percentages reproduce: 280/644 = 43.48, printed 43.5; 160/644 = 24.84, printed 24.8; 204/644 = 31.68, printed 31.7. Verdict REPRODUCED_CLEAN.

Derived values, computed in this audit and not printed in the paper. The sex-composition counts are fixed by their printed percentages: 41.9 percent of 644 lies between 269.5 and 270.2, so 270 is the only integer count, and 58.1 percent lies between 373.8 and 374.5, so 374 is the only one. The academic-year counts are fixed the same way (280, 160 and 204). If gender was coded 1 for female, the Table 1 gender mean is 0.5807 (printed 0.58) and the sample standard deviation is 0.4938 (printed 0.49). The coding is not stated in the paper, so this is an assumption about the coding and is not counted.

The regression fit statistics were checked for internal consistency with the stated N and predictor count. For the creative self-beliefs model in Table 2 (four predictors, residual df 639), R-squared 0.33 implies F between 76.9 and 80.5 (printed 79.45). For the problem-solving model (four predictors), R-squared 0.41 implies F between 108.7 and 113.3 (printed 110.12). For the full Table 2 creative self-beliefs model (five predictors), R-squared 0.53 implies F between 141.0 and 146.8 (printed 145.31). For the Table 4 creative self-beliefs model (eight predictors, df 635), R-squared 0.54 implies F between 91.3 and 95.1 (printed 92.15). These are consistent within rounding and are not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed values through the kernel checks to the derived bounds. Because the printed percentages are one-decimal values, each count in the sample composition is uniquely determined. A count of 269 or 375 for either sex would print as 41.8 or 58.2 percent, which the paper does not print.

For the mediation decomposition in Table 3, the printed direct and indirect effects sum to the printed total (0.206 + 0.369 = 0.575). The relative effects reproduce: 0.206 / 0.575 = 35.8 percent and 0.369 / 0.575 = 64.2 percent. The midpoints of the bootstrap intervals are 0.2055 (direct), 0.370 (indirect), and 0.5745 (total), each within rounding of the printed estimate. A product check using the Table 2 standardized coefficients (0.63 and 0.58) gives an indirect path of 0.365. Rounding each coefficient by half a unit allows products from 0.359 to 0.372, which includes the printed 0.369. These mediation checks are consistent but are not counted, because the kernel has no mediation-identity mode and the bootstrap estimates and standardized coefficients come from different scales.

## Falsification Checks & Alternative Explanations

Alternative explanations were considered for each residual, and none is counted as a finding.

- Table 4, AI literacy to creative self-beliefs row. The printed coefficient is 0.20 with a printed t of 0.04 and three significance stars. A t of 0.04 corresponds to p of about 0.97, which contradicts the stars. The comparable Table 2 row for the same outcome gives 0.21 with t of 5.85 (p < 0.001). The cell is contradicted by the other cells, so it is recorded as a single-cell discrepancy and is not counted.
- Table 1, AI literacy mean. The printed 3.60 differs from the unweighted average of the four subscale means (3.30, 3.81, 3.60, 3.73), which is 3.61. The gap is 0.01, which is below the 0.2-point threshold, and the composite may use item weights that the paper does not describe. Not counted.
- Table 3, column layout. The header has no column for the point estimate, so the first numeric column under "Boot SE" holds the effect estimate. The values are read here in the order estimate, standard error, lower limit, upper limit, relative effect. This is a typesetting issue and does not affect the numbers.
- Table 2 and Table 4 coefficients for the same outcome differ slightly (problem-solving 0.58 versus 0.59; gender -0.18 versus -0.17). Table 4 adds moderator terms, so differences of this size are expected. Not counted.
- Table 1 significance markers. At N = 644 the critical correlation is about 0.077 at p < 0.05 and about 0.101 at p < 0.01. Every printed marker in the matrix is consistent with these thresholds. This is a decision check that is consistent and is not counted.
- Whole-row duplication. No row of Table 1 or the other tables is duplicated in another row, so the cloned-tuple rule was not triggered.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the internal arithmetic of the printed correlation matrix, the sex and academic-year counts, and the derived consistency statements above. It does not assess the measurement instruments, the validity of the composite AI literacy scale, the causal interpretation of the mediation or moderated mediation models, or the choice of PROCESS models. The Cronbach alpha values stated in the methods were not recomputed, because item-level data are not available. The three figures were not examined, so no value was read off an image. The supplementary materials were not available. Table 4 contains cells that do not reproduce internally, as described above; they are recorded without being counted. Every number in this report is either printed in the paper, derived from printed values by the arithmetic shown, or a rounding bound computed from those values.
