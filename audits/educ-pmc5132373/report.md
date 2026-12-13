# Audit Report: Student Buy-In to Active Learning in a College Science Course

- Work ID: `educ-pmc5132373`
- Track: `education-policy`
- DOI: `10.1187/cbe.16-07-0212`
- PMCID: `PMC5132373`
- Journal: CBE life sciences education (2016)

## Target Work & Canonical Source Anchors

Cavanagh et al. (2016) surveyed undergraduate students in a 2000-level Human Anatomy and Physiology course (`363` enrolled) at the University of Connecticut during a Fall semester to test the exposure-persuasion-identification-commitment (EPIC) buy-in model alongside self-regulated learning (MSLQ) and final course grades. Out of `363` enrolled students, `245` (`67%`) participated in the Qualtrics survey. Canonical JATS XML metadata record a submission date of `2016-07-09` and an acceptance date of `2016-10-04` (`87` days turnaround), handled by editor Mary Lee Ledbetter.

Canonical source anchor used for all deterministic checks:

- `pmc_pmc5132373` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5132373&retmode=xml` (SHA-256: `d88af34ea85058a1ff1af3324b0521cf72d4317fd90902b598cca7a8c4f494e1`)

## Audited Claims & Verbatim Quotes

Nine statistical, psychometric, and demographic claims were extracted verbatim from `pmc_pmc5132373`:

1. Sample size and demographics (`Table 1` and `Methods -> Participants`): "Student participants included 245 students (67% of course enrollees; 64% female), with most (90%) enrolled in the course as part of a general or major credit requirement." Table 1 reports `Gender`: `Male 80 (33)`, `Female 158 (64)`, `Chose not to identify 7 (3)`.
2. Gender and race/ethnicity one-way ANOVAs (`Results -> Tests of Group Differences`): "In this course, male students reported significantly greater persuasion ( F (2,215) = 6.21, p = 0.002) and commitment ( F (2,203) = 5.49, p = 0.005) to active learning than their female counterparts" and "final course grade, which was higher for white students (M = 81.6, SD = 10.91) than for underrepresented minority students (M = 76.5, SD = 12.95), was found to be statistically significant ( F (1,231) = 6.79, p = 0.01)."
3. EPIC identification and MSLQ engagement summary moments (`Results -> Background Analyses`, `Methods -> Measures`): "On average, students reported having completed approximately six activities (M = 6.27, SD = 3.26), because they were believed to contribute positively to learning" and "Overall student engagement in self-regulated learning was represented by a mean score of 3.91 out of 7 (SD = 0.62); the average course grade was 80.12 (SD = 11.93) on a 100-point scoring scale." Methods state students rated `38` learning behaviors on a `1` to `7` scale.
4. Serial mediation regression parameters (`Results -> EPIC Process Model` and `Table 3`): "Exposure to active-learning principles in this course significantly predicted the likelihood that students would be persuaded of the value of these practices ( b = 0.70, SE = 0.08, t = 8.63, p < 0.001)." Table 3 lists `r 2 = 0.26` for Model 1 (`Persuasion`), `0.44` for Model 2 (`Identification`), `0.53` for Model 3 (`Commitment`), and `0.19` for Model 4 (`Engagement`), with direct `Exposure -> Engagement` path `0.05*`. Text also reports "( b = 0.05, lower level confidence interval [LLCI] = 0.009, upper level confidence interval [ULCI] = 0.089)".

## Deterministic Forensic Verification

All nine anchored checks passed deterministic kernel verification (`REPRODUCED_CLEAN`):

- `chk_nhst_gender_persuasion` (`nhst`): `F(2, 215) = 6.21` yields exact `p = 0.00238811`, matching reported `p = 0.002` within 3-decimal rounding (`abs_p_delta = 0.00038811`).
- `chk_nhst_gender_commitment` (`nhst`): `F(2, 203) = 5.49` yields exact `p = 0.00476398`, matching reported `p = 0.005` within 3-decimal rounding (`abs_p_delta = 0.00023602`).
- `chk_nhst_race_grade` (`nhst`): `F(1, 231) = 6.79` yields exact `p = 0.00976273`, matching reported `p = 0.01` within 2-decimal rounding (`abs_p_delta = 0.00023727`).
- `chk_grimmer_epic_identification` (`grimmer`): Identification sum scores (`0` to `16`, integer steps, `n = 245`) with `M = 6.27` and `SD = 3.26` pass exact GRIM and GRIMMER parity constraints (`feasible = true`). Cross-checking `Table 2` item-level exposure counts and identification percentages yields an implied total of `1,466.93` endorsements, or `5.99` per `245` participants and `6.27` per `234` respondents (`1466.93 / 234 = 6.2689`), closely corroborating the text mean.
- `chk_sprite_mslq_engagement` (`sprite_milp`): Self-regulated learning (`38` items on a `1` to `7` scale, `n = 245`, `M = 3.91`, `SD = 0.62`) satisfies Popoviciu/Bhatia-Davis variance bounds and yields an exact HiGHS MILP integer histogram witness (`feasible = true`).
- `chk_regression_model1_exposure_persuasion` (`regression_consistency`): For Model 1 (`Persuasion ~ Exposure`), `b = 0.70`, `SE = 0.08`, and `t = 8.63` satisfy `b / SE = 8.75` within 2-decimal rounding of `SE` (`[0.075, 0.085)` permits `t` in `[8.18, 9.40]`). Using `df2 = 216` (`N = 218`), `t^2 / (t^2 + df) = 8.63^2 / (8.63^2 + 216) = 0.2564`, matching `r2 = 0.26`.
- `chk_regression_exposure_engagement_ci` (`regression_consistency`): Point estimate `b = 0.05` lies centrally inside `[0.009, 0.089]` (midpoint `0.049`).
- `chk_evidential_fragility_pcurve` (`evidential_fragility`, `p_curve`): Across the three verbatim ANOVA F-tests (`6.21`, `5.49`, `6.79`), all exact p-values fall at or below `0.01` with zero values in `[0.025, 0.050]`, showing no left-skew (`p_left_skew = 0.9938`) and no inadequacy against 33% power (`p_inadequate_33 = 0.8950`).
- `chk_contingency_table1_gender` (`contingency`): Table 1 gender counts (`80`, `158`, `7`) sum exactly to `245` and match `33%` (`32.65%`), `64%` (`64.49%`), and `3%` (`2.86%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two structural sensitivities merit explicit documentation even though they do not invalidate the core conclusions. First, in the serial mediation narrative and `Figure 1` caption, the authors report `(b = 0.05, lower level confidence interval [LLCI] = 0.009, upper level confidence interval [ULCI] = 0.089)` immediately after describing the four-step pathway from exposure through persuasion, identification, and commitment to engagement. By product-of-coefficients algebra on `Table 3`, the four-step serial indirect effect is `0.70 * 0.52 * 0.57 * 0.06 = 0.01245` (bounded within `[0.0111, 0.0138]` under 2-decimal coefficient rounding), whereas `0.05` is the `Model 4` direct effect `c'` (`0.05*`), whose midpoint `(0.009 + 0.089) / 2 = 0.049` corresponds to `SE ≈ 0.0203` (`t ≈ 2.41, p ≈ 0.017`). Similarly, `Table 3` marks `Identification -> Engagement` as `0.04*` (`p < 0.05`) while `Figure 1` prints `c' = .04***` (`p < 0.001`), and `Figure 1` total effects `c` (`0.63`, `0.65`, `0.08`) are smaller than the same-sample OLS sums `c' + indirect` (`0.754`, `0.806`, `0.125`), consistent with mixed sample sizes between bivariate regressions and listwise mediation models.

Second, the supplemental PDF (`supp_15.4.ar76_CombinedSupMats.pdf`, page 4) prints the MSLQ instruction header as `"1-Not at all true to 4- Completely true"`, contradicting the main article's `1` to `7` scale. Under a `[1, 4]` bound at `M = 3.91`, the Bhatia-Davis variance ceiling gives a maximum possible sample SD of `sqrt(245/244 * (3.91 - 1) * (4 - 3.91)) = 0.5129`, which cannot reach the reported `SD = 0.62`. This proves the analyzed dataset used the `1` to `7` scale stated in the Methods and Results rather than a `4`-point scale.

## Falsification Checks & Alternative Explanations

Before classifying the verdict, several potential anomalies were tested against benign explanations:

- **ANOVA denominator degrees of freedom (`df2 = 215, 203, 231` vs `n = 245`)**: The implied ANOVA sample sizes (`218`, `206`, `233`) are `27`, `39`, and `12` below `245` without explicit per-test N disclosures. However, Methods state that persuasion, identification, and commitment prompts were gated by prior endorsement of `"I did this"` on Exposure, `Table 2` shows item exposure counts at most `n = 234`, and `Table 1` includes explicit `"Did not respond"` categories (`Age: 5`, `Course type: 4`). Conditional survey branching and item-level non-response under SPSS listwise ANOVA deletion provide a direct benign explanation.
- **Race/ethnicity ANOVA (`F(1, 231) = 6.79`)**: Using `M_1 = 81.6` (`SD = 10.91`) and `M_2 = 76.5` (`SD = 12.95`) at `N = 233`, `n_1 = 155` (Non-Hispanic white only) with `n_2 = 78` produces `F = 9.98`, whereas grouping White and Asian/Pacific Islander (`n_1 = 193`, `n_2 = 40` underrepresented minority) reproduces `F = 6.77` (`df2 = 231`). Thus the text phrase "white students" likely refers to non-URM students (`White + Asian`) in the binary contrast.
- **Regression `t`-ratios**: Small discrepancies between `b / SE` and reported `t` (e.g., `0.05 / 0.01 = 5.0` vs `t = 4.15`; `0.70 / 0.08 = 8.75` vs `t = 8.63`) are fully explained by 2-decimal rounding of `b` and `SE` (`0.054 / 0.013 = 4.15`).

## Limitations & Scope of Verdict

This audit relies on the canonical JATS XML article (`PMC5132373`), figure image (`ar76fig1.jpg`), and supplemental questionnaire PDF without access to individual-level Qualtrics survey responses or final grade microdata. Consequently, raw mediation bootstrap confidence intervals (`0.009` to `0.089` and indirect paths), Cronbach's alpha (`0.87`), and exact per-model listwise case counts cannot be recomputed from microdata. The clean verdict establishes that all testable reported F-statistics, p-values, discrete scale moments, Model 1 regression relationships, p-curve skew metrics, and Table 1 gender margins are mathematically feasible and internally consistent under standard rounding and disclosed survey branching.
