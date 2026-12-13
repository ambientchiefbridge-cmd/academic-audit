# Audit Report: The dual mediating effect of self-efficacy and motivation between conscientiousness and academic performance of university students in China: the moderated mediation effect of gender

- Work ID: `educ-pmc12066635`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2025.1538200`
- PMCID: `PMC12066635`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The target is a 2025 Frontiers in Psychology article (DOI 10.3389/fpsyg.2025.1538200, PMCID PMC12066635) on a moderated dual-mediation model linking conscientiousness, academic self-efficacy (ASE), academic motivation (AM), and academic performance (AP) among Chinese university students, with gender as the moderator. The single canonical source is the JATS full text recorded as `pmc_pmc12066635` in `source_snapshot.json` (SHA-256 `92ca3fe7...`). No registry record applies, because the article reports no registered trial.

Values in this section are printed. The Methods state that 304 valid questionnaires were analyzed. They also state that the PROCESS macro model 83 was used, that conscientiousness was mean-centered, that gender was coded male 0 and female 1, and that bootstrap intervals used 5,000 resamples. The article has three tables and three figure entries. No figure image was read, so no value in this report comes from a figure.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 2 regression coefficients, t statistics, and model-summary R-squared and F values; the Table 1 correlation matrix; and the Table 1 ASE mean. The verbatim locators are stored in each check in `proof.json`. The interaction row reads "Conscientiousness*gender -0.1803 0.0887 -2.0317 *". The direct-effect row reads "ID Conscientiousness 0.8460 0.1514 5.5886 *** ... 0.2503 0.0564 4.4388 ***". The model-summary row reads "Model summary R 2 0.4296 0.5228 0.4920 F 27.7688 *** 46.3327 *** 35.7154 ***".

The conditional-effect rows read "Male 0.6657 0.0722 9.2145***" and "Female 0.4854 0.0572 8.4850***". These rows are discussed below and were not counted.

## Deterministic Forensic Verification

Six checks were run with the repository's forensic verifiers. All returned REPRODUCED_CLEAN.

1. `chk-t2-interaction-t` (regression_consistency). The printed coefficient -0.1803 and SE 0.0887 give a derived t of -2.0327 (rounding range -2.0344 to -2.0310), which contains the printed -2.0317. With 295 residual df the derived two-sided p is 0.043, matching the single asterisk.
2. `chk-t2-direct-effect-t` (regression_consistency). The printed 0.2503 and SE 0.0564 give a derived t of 4.4379 (range 4.4331 to 4.4428), which contains the printed 4.4388. The same coefficient appears as the direct effect in Table 3.
3. `chk-t2-asm-mediator-t` (regression_consistency). The printed 2.2193 and SE 0.3543 give a derived t of 6.2639 (range 6.2629 to 6.2649), which contains the printed 6.2630. The residual df of 296 follows from n = 304 and seven predictors.
4. `chk-t2-dv-model-f-r2` (regression_consistency). The printed R-squared of 0.4920 with eight predictors and 295 residual df gives a derived F of 35.714 (rounding range 35.706 to 35.721), which contains the printed 35.7154.
5. `chk-t1-correlation-psd` (correlation_matrix_forensics). The printed four-variable correlation matrix at three decimals has a derived smallest eigenvalue of 0.3344, so it is positive definite and feasible.
6. `chk-t1-ase-mean-grim` (grim). With n = 304 and five items on a 1 to 5 scale, the only integer item total that rounds to the printed ASE mean of 3.6592 is 5562 (derived). This check has low power, because the granularity is 1/1520.

The model-summary F values were also recomputed from the printed R-squared values. The derived F for the first model is 27.773 (range 27.767 to 27.778) against the printed 27.7688. The derived change-in-R-squared F for the interaction is 4.137 (range 4.112 to 4.163) against the printed 4.1277.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram separates the checks that passed from the printed values that were not counted. The counted checks depend on coefficients, standard errors, and summary statistics, and none of them depends on how gender was coded.

The uncounted gender-coding pattern is the most consequential item. The Methods state that male is coded 0 and female 1. Under that coding, the simple slope of conscientiousness on ASE is the printed main effect 0.8460 for males and 0.8460 minus 0.1803, which is 0.6657 (derived), for females. Table 2 instead prints 0.6657 for males and 0.4854 for females. The printed 0.4854 equals 0.8460 minus 2 times 0.1803 (derived), and the printed pair is reproduced exactly only under codes 1 for male and 2 for female. Table 3 follows the same labels. The printed conditional indirect effects of 0.1918 for males and 0.1399 for females equal 0.6657 times 0.2882 and 0.4854 times 0.2882 (derived 0.19185 and 0.13989). Under the stated coding they would be 0.2438 and 0.1918 (derived). The moderated-mediation values follow the same pattern. The text's description, that the slope is steeper for males and gentler for females, holds under either labeling. The sensitivity of the reported result to this choice is therefore a relabeling of the two groups, not a change in the size of the moderation. The index of moderation through ASE is 0.1803 times 0.2882, or 0.0520 (derived), which matches the printed -0.0520 without reference to coding.

## Falsification Checks & Alternative Explanations

Alternative explanation for the coding pattern: the analysis used codes 1 and 2, and the Methods description is out of date. That explanation accounts for every printed conditional value, so the pattern was not counted as an impossibility. The result for the moderation index is unchanged under either coding.

Alternative explanation for the R-squared-change p value: the text reports the R-squared change as p < 0.001, while the printed F of 4.1277 with 1 and 295 df gives a derived p of 0.043. The printed table marks it with a single asterisk, and both values are below 0.05, so the significance decision does not change. This was not counted.

Alternative explanation for the indirect effect through AM: the printed 0.0825 differs from the product of the printed coefficients, 3.0278 times 0.0273 (derived 0.08266). Input rounding gives a product range of 0.08251 to 0.08281 (derived). The printed value is feasible only at the lower edge of that range, so this was not counted. The male ASE-mediated indirect effect is similarly feasible only at an edge (0.19185 derived, feasible range 0.19182 to 0.19193 against the printed 0.1918).

Table 3 bootstrap intervals cannot be recomputed from printed summaries. Their asymmetry around the point estimates, for example 0.2503 with interval 0.1393 to 0.3613, is consistent with a percentile bootstrap and was not tested.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the six checks listed. It does not assess the sampling procedure, the validity of the scales, the measurement models, the bootstrap intervals, or the causal interpretation of the mediation.

Discrepancies seen but not counted. First, the gender-coding pattern in Tables 2 and 3, described above. Second, the participant flow: 1,040 submitted minus 737 judged invalid is 303 (derived), while the text reports 304 valid. This single-number difference was treated as a typographical discrepancy and not as an impossibility. Third, the text's p < 0.001 for the R-squared change against a derived p of 0.043. Fourth, the indirect effect through AM (0.0825 printed, 0.0827 derived), which is feasible only at an edge. Fifth, the Table 3 bootstrap intervals, which were not recomputable.

No reference-level citation check was completed, because the precheck reference lookup returned HTTP 429. No supplementary file exists for this article in the snapshot.
