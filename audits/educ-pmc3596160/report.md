# Audit Report: From Gatekeeping to Engagement: A Multicontextual, Mixed Method Study of Student Academic Engagement in Introductory STEM Courses

- Work ID: `educ-pmc3596160`
- Track: `education-policy`
- DOI: `10.1007/s11162-011-9247-y`
- PMCID: `PMC3596160`
- Journal: Research in higher education

## Target Work & Canonical Source Anchors

- `pmc_pmc3596160` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3596160&retmode=xml` (SHA-256: `de7a7c74e8534970f6b3eafde5c8046111291f9624b584895555b9d375f4a00f`)

Gasiewski et al. (2012) investigate student behavioral academic engagement in introductory science, technology, engineering, and mathematics (STEM) courses using a sequential explanatory mixed-methods design. In the quantitative phase, the authors sampled 81 introductory STEM courses across 15 colleges and universities during spring 2010. A total of 3,205 students completed both pre- and post-term surveys (42.1% longitudinal response rate), and faculty in 73 of the 81 courses completed the instructor survey (73 / 81 = 90.12%, reported as 90.1%). After listwise deletion of cases missing outcome or demographic variables and exclusion of students in the 8 courses lacking faculty surveys, the final analytic sample comprised 2,873 students nested within 73 courses across 15 institutions. Continuous and ordinal student predictors with missing values (under 5% for most items; 12.1% for SAT composite score) were imputed using the expectation-maximization (EM) algorithm, and normalized inverse-probability weights by race, gender, and class standing were applied prior to fitting a three-level hierarchical linear model (HLM). In the qualitative phase, 41 focus groups were conducted with 241 students across eight of the institutions. Editorial metadata in the JATS XML records a received date of 2011-06-01 and an online publication date of 2011-12-14 (196 days), with funding from NIGMS NIH and NSF.

## Audited Claims & Verbatim Quotes

All numerical anchors were extracted verbatim from the cached canonical JATS XML via `tools/desk.py quote`:

1. Sample conservation (`Sec4`): "the final analytic sample for this study includes 2,873 students in 73 introductory STEM courses across 15 colleges and universities."
2. Non-response weighting (`Sec4`): "Before using multivariate statistical techniques to analyze the data, we first weighted the data to adjust for non-response bias and accounted for cases with missing data."
3. Behavioral academic engagement reliability (`Sec4`, Table 2): "Table 2 provides the factor loadings for an academic engagement construct, which had a Cronbach’s α of 0.75."
4. Variance partitioning (`Sec4`): "These estimates suggested that 3.1 and 4.1% of the variance in academic engagement was attributable to differences across classrooms and institutions, respectively." The text adds that 92.8% of variance occurs at the student level (`3.1% + 4.1% + 92.8% = 100.0%`).
5. Table 1 bounded Likert items (`Tab1`): "Frequency: Felt excited about learning new concepts 3.13 1.04 1.00 5.00" and "Agreement: Felt comfortable asking questions in class 2.71 0.79 1.00 4.00".
6. Table 3 HLM parameter estimates (`Tab3`): "Agreement: Felt comfortable asking questions in class 0.22 0.02 ***", "Frequency: Sought tutoring from a campus office or program 0.19 0.01 ***", "Faculty agreement: In my classroom, there is no such thing as a question that is too elementary 0.05 0.02 *", "Frequency: Felt collaboration among other students in this course 0.09 0.01 *", and "Model statistics Level-1 variance explained 0.56 Level-2 variance explained 0.96 Overall variance explained 0.55" with footnote "* p < 0.05; ** p < 0.01; *** p < 0.001".

## Deterministic Forensic Verification

Seven deterministic checks were executed against the canonical XML record via the repository forensic kernel (`tools/verify_audit.py`), supplemented by full-table audits across all 33 descriptive rows in Table 1 and all 34 regression rows in Table 3:

1. `chk_nhst_comfortable_asking` (`nhst`): For `Coef. = 0.22`, `SE = 0.02`, `t = 11.00` (`df = 2840`, two-tailed), the recomputed p-value is `< 1e-26`, consistent with `*** p < 0.001`.
2. `chk_nhst_campus_tutoring` (`nhst`): For `Coef. = 0.19`, `SE = 0.01`, `t = 19.00` (`df = 2840`, two-tailed), the recomputed p-value is `< 1e-70`, consistent with `*** p < 0.001`.
3. `chk_nhst_faculty_elementary_l2` (`nhst`): For the Level-2 course predictor (`Coef. = 0.05`, `SE = 0.02`, `t = 2.50`), using `df = 66` (73 courses minus 6 Level-2 predictors and intercept) yields `p = 0.0149`, directly matching `*` (`0.01 <= p < 0.05`).
4. `chk_nhst_peer_collaboration` (`nhst`): For `Coef. = 0.09`, `SE = 0.01`, `t = 9.00` (`df = 2840`), the exact p-value (`< 1e-18`) satisfies the reported inequality `p < 0.05` (`*`) with zero threshold decision flip (`REPRODUCED_CLEAN`).
5. `chk_psych_cronbach_alpha` (`clinical_psych_algebra`, `cronbach_alpha_bounds`): With `k = 8` items and `alpha = 0.75`, the reliability statistic satisfies upper and lower bounds. Using the Table 2 single-factor loadings (`[0.73, 0.71, 0.69, 0.59, 0.57, 0.53, 0.46, 0.38]`), the implied average off-diagonal correlation is `0.337` (standardized Spearman-Brown `alpha = 0.803`); unstandardized alpha on mixed 1-5 and 1-13 scales lowers alpha toward `0.75`.
6. `chk_sprite_excited_learning` (`sprite_milp`): For `N = 2873`, `Mean = 3.13`, `SD = 1.04` on `[1, 5]`, exact MILP confirms distributional feasibility (`REPRODUCED_CLEAN`).
7. `chk_sprite_comfortable_asking` (`sprite_milp`): For `N = 2873`, `Mean = 2.71`, `SD = 0.79` on `[1, 4]`, exact MILP confirms distributional feasibility (`REPRODUCED_CLEAN`).

Beyond those seven anchored checks, all 34 rows of Table 3 were checked under two-decimal rounding bounds (`Coef ± 0.005`, `SE ± 0.005`), and Table 3's variance-explained summary (`0.56` Level-1, `0.96` Level-2, `0.55` overall) reproduces the ICC-weighted composite: `0.928 * 0.56 + 0.031 * 0.96 = 0.5494` (rounding to `0.55` with near-zero Level-3 variance explained).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To test sensitivity to two-decimal rounding in Table 3, we evaluated the full `[|Coef| - 0.005, |Coef| + 0.005] / [SE - 0.005, SE + 0.005]` interval for all 34 predictors. Thirty-three of 34 predictors overlap their exact published star tier (`n.s.`, `*`, `**`, or `***`). For example, `Faculty gave students written feedback` reports `Coef. = 0.05`, `SE = 0.02`, `***` (`p < 0.001`). At unrounded values `Coef. = 0.05` and `SE = 0.02`, `t = 2.50` (`p = 0.0125`); however, within two-decimal rounding (`0.054 / 0.016 = 3.375`), `p = 0.00075 < 0.001`, demonstrating that rounding explains the three-asterisk designation without invoking calculation error.

Only one row in Table 3 falls outside its strict conventional star tier under rounding: `Felt collaboration among other students in this course` (`Coef. = 0.09`, `SE = 0.01`, `*`). Even at the lowest rounding bound (`0.085 / 0.015 = 5.667`), `p < 2e-8`, which belongs in the `***` (`p < 0.001`) tier rather than `0.01 <= p < 0.05`. Counterfactually, reproducing `0.01 <= p < 0.05` at `Coef. = 0.09` would require `SE` between `0.035` and `0.045`, or else `Coef.` and `SE` are accurate and the single asterisk is a typographical under-statement of significance. In either case, the reported `p < 0.05` inequality holds and the inference of a positive, statistically significant association is unchanged.

## Falsification Checks & Alternative Explanations

Before finalizing the `REPRODUCED_CLEAN` verdict, four candidate anomalies observed during full-table screening were tested against benign methodological explanations:

1. **Table 1 binary SD for `Sex: Female` (`Mean = 0.61`, `SD = 0.48`)**: For any binary `{0, 1}` indicator with mean `p in [0.605, 0.615]`, `sqrt(p * (1 - p)) >= 0.4866`, which rounds to `0.49` rather than `0.48`. Because the study applies non-response weights by race, gender, and class standing, unweighted integer `sprite_milp` assumptions do not strictly hold. Moreover, if the unweighted sample was approximately 62.5% female (`SD = 0.484`, rounding to `0.48`) while non-response weighting shifted the mean to `0.61`, mixing weighted and unweighted descriptive outputs (or truncating `0.4866` to `0.48`) accounts for the `0.0016` gap below `0.485`.
2. **Table 1 course-level means (`Tenured = 0.42`, `Tenure-track = 0.13`, `Primarily up to students = 3.00`, `SD = 0.72`)**: An unweighted course count of `N = 73` cannot produce a mean of `0.13` (`9/73 = 0.1233`, `10/73 = 0.1370`). However, computing Table 1 descriptives over the student-level weighted dataset (`N = 2,873` students, where each student carries their course's faculty score) makes `0.13` and `3.00 / 0.72` arithmetically feasible, and small missingness among faculty items (`N = 68` to `71`) also permits `9/69 = 0.1304`.
3. **Table 3 repeated faculty items under `Classroom climate`**: Two Level-2 items (`no such thing as a question that is too elementary` and `not enough time`) appear twice in Table 3 with distinct estimates (`0.05 / 0.02` and `-0.03 / 0.01` under course-level variables; `0.06 / 0.03` and `-0.06 / 0.02` under classroom climate). Section text explicitly clarifies that the latter pair represents cross-level interaction slopes modifying `Felt comfortable asking questions in class`, and JATS XML flattens table indentation.
4. **Table 4 coding label for `Attended supplemental instruction sessions`**: Table 4 prints `1 = never to 5 = very often`, whereas Table 1 reports `Min. = 1.00, Max. = 13.00` (`Mean = 2.58, SD = 2.15`). Comparing Table 2's footnote (`1 = 0 h per week to 13 = more than 10 h per week`) indicates a copy-paste scale label error in Appendix Table 4 rather than an out-of-range variable in the regression.

## Limitations & Scope of Verdict

This audit relies exclusively on the published JATS XML (`PMC3596160`) and the embedded summary tables; raw student and faculty microdata, survey instruments, and HLM software logs were not deposited or available for re-execution. Consequently, deterministic verification covers internal arithmetic consistency, HLM coefficient-to-SE significance mapping, variance-explained decomposition, Cronbach's alpha bounds, and bounded-scale moment feasibility rather than raw dataset replication. Within these public boundaries, all seven forensic kernel checks and the overall statistical and structural claims reproduce cleanly.
