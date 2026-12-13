# Audit Report: Increasing the Use of Student-Centered Pedagogies from Moderate to High Improves Student Learning and Attitudes about Biology

- Work ID: `educ-pmc4803092`
- Track: `education-policy`
- DOI: `10.1187/cbe.15-03-0062`
- PMCID: `PMC4803092`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4803092` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4803092&retmode=xml` (SHA-256: `c0d529b86e213e0091d157a785a094ac2245dce1b3c7dab48a3fce9cd9541f52`)

Connell, Donovan, and Chambers (2016) report a quasi-experimental comparison of two sections of introductory nonmajors biology (Biol 101) taught by the same instructor during Winter 2014 at Western Washington University. One section used a moderately student-centered structure (Moderate section, stated enrollment of 172), while the other used an extensively flipped, group-based active-learning structure with regular formative assessment (Extensive section, stated enrollment of 182). Outcomes included three shared course exams (`n = 174` Extensive, `n = 163` Moderate), a 40-item pre/post content assessment analyzed via multiple linear regression (`n = 158` Extensive, `n = 142` Moderate) and item response theory (IRT), and the Views about Sciences Survey Form B12 (VASS) measuring student attitudes (`n = 128` Extensive, `n = 115` Moderate). Publisher JATS metadata records receipt on 2015-03-23, acceptance on 2015-12-21, and publication on 2016-01-01 (273-day turnaround), with Michelle Smith listed as monitoring editor.

## Audited Claims & Verbatim Quotes

All numerical targets and methodological rules were anchored verbatim from the canonical PMC JATS XML (`pmc_pmc4803092`):

> "Ninety-six textbooks were purchased through our bookstore by students in the Moderate section (enrollment of 172), and none were purchased by students in the Extensive section (enrollment of 182)." (`body`)

> "Completed all three course exams 174 (96) 2.9 ± 0.9 163 (95) 2.8 ± 1.0 Completed the pre and post content assessments 158 (87) 2.9 ± 0.8 142 (84) 2.9 ± 1.0 Completed the pre- and post-VASS surveys 128 (71) 3.0 ± 0.8 115 (67) 3.0 ± 0.9" (`table-wrap[@id='T3']`)

> "(grand mean of 72.0%) compared with students in the Moderate section (grand mean of 63.6%; t = 6.57, p < 0.001)." (`body`)

> "Section (reference level: Moderate) (β 2 ) 2.51 ± 1.23 0.045 ... Year in university (reference level: Freshman) (β 5 ) Sophomore 0.39 ± 1.92 0.84 Junior -2.25 ± 2.37 0.28 Senior 1.19 ± 3.43 0.73 ... The r 2 for the full model regression equation was 0.38. The p values are the results of t tests to determine whether the slope (β) of each factor was significantly different from 0." (`table-wrap[@id='T4']`)

> "Section (reference level: Moderate) (β 2 ) 0.18 ± 0.11 0.11" (`table-wrap[@id='T5']`)

> "Students in the Extensive section had a significantly greater mean expert shift (0.40 ± 1.10) compared with students in the Moderate section (-0.02 ± 0.88; t = 3.23, p = 0.001)." (`body`)

## Deterministic Forensic Verification

Ten deterministic kernel checks were executed against the published summary statistics, regression tables, participation margins, bounded attitude shift distributions, focal test p-curve, and editorial timeline:

1. **Table 4 Junior regression coefficient (`chk_table4_junior_nhst_drift`, `MINOR_NHST_DRIFT`)**: With `N = 158 + 142 = 300` pre/post assessment completers and 9 regression parameters (intercept plus 8 predictors/indicators), residual degrees of freedom are `df = 291`. Dividing the reported slope by its standard error gives `t = -2.25 / 2.37 = -0.949367`. The exact two-tailed p-value at `df = 291` is `p = 0.343222`, which exceeds the reported `p = 0.28` by `0.063222` (over 12 times the 2-decimal half-ULP tolerance of `0.005`), without reversing the `alpha = 0.05` significance decision.
2. **Table 3 Moderate pre/post participation percentage (`chk_table3_moderate_prepost_pct`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: Table 3 reports Moderate-section pre/post content assessment participation as `142 (84)` under the header "Number of students (percent total enrollment)". Relative to the stated Moderate enrollment of `172`, `142 / 172 = 82.558%`, which rounds to `83%` rather than `84%`. By contrast, `158 / 182 = 86.813%` (Extensive pre/post) rounds cleanly to `87%`, and Moderate exams (`163 / 172 = 94.767% -> 95%`) and VASS (`115 / 172 = 66.860% -> 67%`) also match `172`.
3. **Eight clean checks (`REPRODUCED_CLEAN`)**:
   - Table 4 `Section` treatment slope (`2.51 ± 1.23`, `df = 291`, `t = 2.04065`, recomputed `p = 0.042188`, reported `0.045`, delta `0.0028 <= 0.005`).
   - Table 5 IRT `Section` slope (`0.18 ± 0.11`, `df = 291`, `t = 1.636364`, recomputed `p = 0.1028`, reported `0.11`, inside rounding bounds `[0.0791, 0.1292]`).
   - Course exam Student's t-test (`t = 6.57`, `df = 335`, recomputed `p = 1.92e-10 < 0.001`).
   - VASS expert shift Student's t-test (`t = 3.23`, `df = 241`, recomputed `p = 0.00141`, rounds to `0.001`).
   - VASS expert shift SPRITE feasibility on the discrete integer shift domain `[-3, 3]` for both Extensive (`n = 128`, `0.40 ± 1.10`) and Moderate (`n = 115`, `-0.02 ± 0.88`) sections.
   - Simonsohn p-curve across the four headline parametric tests (`t = 6.57`, `F = 29.83`, `F = 5.21`, `t = 3.23`): strongly right-skewed (`p_right_skew = 0.0`, `p_inadequate_33 = 1.0`).
   - JATS editorial timeline (monotonically ordered across 273 days; 2 of 86 references cite monitoring editor Michelle Smith).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Table 4 `Junior`, reproducing `p = 0.28` at `df = 291` requires `|t| = 1.0823`. At the reported `SE = 2.37`, that corresponds to `beta = -2.565` (for instance, a single-digit transcription slip from `-2.55` to `-2.25` yields `t = -1.0759, p = 0.2828`), or at `beta = -2.25` it requires `SE = 2.079`. Conversely, holding `-2.25 ± 2.37` fixed, the rounded p-value is `0.34` (or `0.38` if a digit swap occurred in `p`). Across all other five covariate t-tests in Table 4 (`HS bio 1 yr`: `0.0998 -> 0.10`; `HS bio 2 yr`: `0.3629 -> 0.36`; `Other sci`: `0.0307 -> 0.031`; `Sophomore`: `0.8392 -> 0.84`; `Senior`: `0.7289 -> 0.73`), unadjusted two-tailed t-tests match every reported p-value to the printed decimal place.

For Table 3 Moderate pre/post participation (`142 (84)`), reproducing `84%` at `N = 172` requires `144` or `145` completers (`144 / 172 = 83.72%`, `145 / 172 = 84.30%`), whereas `142` completers at `N = 172` gives `83%`. Furthermore, no single integer enrollment denominator `D` reconciles all three Moderate rows simultaneously: `163/D` rounding to `95%` requires `D` in `{171, 172}`, `115/D` rounding to `67%` requires `D` in `{171, 172}`, and `142/D` rounding to `84%` requires `D` in `{169, 170}`—disjoint integer sets.

## Falsification Checks & Alternative Explanations

Every benign explanation was tested before classifying the two anomalies:

1. **Rounding sensitivity (`Junior`)**: Varying `beta` in `[-2.255, -2.245]` and `SE` in `[2.365, 2.375]` restricts `|t|` to `[0.9453, 0.9535]`, yielding two-tailed `p` in `[0.3411, 0.3453]` at `df = 291`. Even at `df -> infinity`, the minimum possible p-value across the entire rounding box is `0.3403`, never reaching `0.28`.
2. **Degrees of freedom and missingness (`Junior`)**: If undeclared missing demographic covariates reduced `N` below `300`, `df` would shrink and `t`-distribution tails would widen, strictly increasing `p` above `0.3432` rather than decreasing it to `0.28`.
3. **One-tailedness and multiple-testing adjustments (`Junior`)**: One-tailed testing gives `p in [0.1705, 0.1727]`, which does not match `0.28`. Bonferroni, Holm, or FDR adjustments only inflate p-values (`>= 0.3432`), and Table 4's footnote plus the exact match of the other five rows confirms unadjusted two-tailed t-tests.
4. **Mid-quarter enrollment attrition (Table 3)**: Although two Moderate-section drops (`172 -> 170`) would yield `142 / 170 = 83.53% -> 84%`, both Exam 3 and the post-VASS survey were administered in the final week of the quarter alongside the post-content assessment, and `170` contradicts `163 (95)` (`163 / 170 = 95.88% -> 96%`) and `115 (67)` (`115 / 170 = 67.65% -> 68%`). Similarly, Extensive VASS (`128 / 182 = 70.33%` vs `71%`) would reconcile if Extensive enrollment ended at `181` (`174/181 = 96.1%`, `158/181 = 87.3%`, `128/181 = 70.7%`), so Extensive percentages were not flagged.

## Limitations & Scope of Verdict

This audit relies exclusively on the published PMC JATS XML, figure images, and supplemental PDF (`supp_15.1.ar3_CombinedSupMats.pdf`, which contains an activity worksheet and the 40-item content assessment without student-level data). Individual student microdata for course grades, Scantron responses, IRT parameter files, and VASS records are not publicly deposited, so regression residuals, exact covariance terms, and the discrepancy between Table 4's overall model `F = 29.83` and `r^2 = 0.38` (`F = 22.29` for `k = 8, N = 300` vs `F = 29.83` for `k = 6, N = 300`) cannot be re-estimated from raw rows. Neither confirmed discrepancy affects the study's main conclusions regarding student-centered pedagogy: the exam score t-test (`p < 0.001`), Table 4 `Section` effect (`p = 0.0422` vs `0.045`), Table 5 IRT `Section` effect (`p = 0.1028` vs `0.11`), and VASS expert shift (`p = 0.0014` vs `0.001`) all reproduce within expected tolerances.
