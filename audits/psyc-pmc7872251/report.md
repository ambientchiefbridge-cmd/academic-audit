# Audit Report: The comfort in touch: Immediate and lasting effects of handholding on emotional pain.

- Work ID: `psyc-pmc7872251`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0246753`
- PMCID: `PMC7872251`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7872251` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7872251&retmode=xml` (SHA-256: `cf13f432fc94f4cbc05768507bd235075d759150b8ba829d814ab0e5cc05ac87`)

The article reports two linear mixed models (emotional pain and comfort) in a 2 x 2 within-couple design: negative or neutral video, crossed with holding hands or holding a squeeze ball. The Methods state 60 recruited couples. Ten were ineligible for the second session, two dropped out after session 1 and one was removed for technical reasons, leaving 47 couples. The arithmetic 60 - 10 - 2 - 1 = 47 was computed by hand and reconciles. A follow-up survey was completed by 31 participants and analysed with a separate model. The article contains no tables (table count 0) and three figures. The supplementary files (S1 File and supplementary figures) and the OSF data were not retrieved, so no statistic from them is checked or claimed.

## Audited Claims & Verbatim Quotes

Each sealed check in `proof.json` carries its verbatim locator, the printed statistic, its degrees of freedom and its printed p value or confidence interval. The sealed nhst rows are chk-1 to chk-10: the main effects and interaction of the emotional-pain and comfort models, the covariate effects, the relationship-satisfaction interaction, and the follow-up touch effect on lasting pain (chk-8). The regression rows are chk-11 and chk-12. Two rows, chk-7 and chk-11, come from the authors' published response to reviewers, which is part of the cached article record and quotes the supplementary text. They describe the primary models re-run on the 31-couple follow-up subset, not the main 47-couple sample. The row in chk-12 is in the article's Results and controls for emotional pain at first recall. The Methods sentence on the model, quoted in each check's `methods_quote`, states that the lmer models use the Satterthwaite degrees of freedom method and base confidence intervals and p-values on the t-distribution. A second Methods sentence states that the pairwise comparisons are tukey-adjusted. The inventory records every claim with its status.

## Deterministic Forensic Verification

Rows run, in total:

- 35 t-statistics printed with a df and a p value (nhst). Each two-sided p was recomputed from the Student t distribution at the printed df, and the rounding half-unit of the printed t was propagated to a p range. The df values are Satterthwaite values printed in the article, so none was assumed.
- 4 Pearson correlations (r with p). Not sealed: the number of observations behind each is not printed.
- 35 b / t / 95% CI triples (regression). These are the estimate-CI-t rows the open-lead list named (32 listed, with 3 more not shown) and the same statistics restated. Each was tested for whether the printed t can be reproduced from b and the printed CI endpoints, with rounding bounds applied to all three printed values.
- 1 percentage with a count (the 79 percent response rate, see below) and 1 hand-computed count reconciliation (60 - 10 - 2 - 1 = 47).

Results of the t-tests. 33 of the 35 reproduce at their printed p value (unadjusted). Two do not: t(136) = 0.28 printed p = 0.99 (computed unadjusted 0.7799) and t(87.9) = 0.85 printed p = 0.83 (computed unadjusted 0.3976). The Methods state that the pairwise comparisons are tukey-adjusted over the four conditions of the 2 x 2 design. The studentized-range Tukey p with k = 4 and q = |t| x sqrt(2) gives 0.9923 and 0.8303, which reproduce the printed values. The nhst kernel tests unadjusted p values only, so these two rows are not sealed.

Sealed nhst rows (REPRODUCED_CLEAN; printed p against computed p, rounding range in brackets):

- chk-1, t(170.47) = -4.47, printed p below 0.001, computed below 0.001.
- chk-2, t(136.18) = -0.28, printed p = 0.78, computed 0.7799 [0.7761, 0.7837].
- chk-3, t(135.50) = 0.16, printed p = 0.87, computed 0.8731 [0.8692, 0.8771].
- chk-4, t(131.95) = 6.74, printed p below 0.001, computed below 0.001.
- chk-5, t(160.71) = 0.22, printed p = 0.83, computed 0.8262 [0.8223, 0.8300].
- chk-6, t(128.27) = 2.96, printed p = .004, computed 0.00367 [0.00361, 0.00372].
- chk-7, t(106.55) = -2.69, printed p = 0.008, computed 0.00830 [0.00818, 0.00841].
- chk-8, t(29.05) = -2.24, printed p = 0.03, computed 0.03291 [0.03255, 0.03327].
- chk-9, t(175.83) = 9.96, printed p below 0.001, computed below 0.001.
- chk-10, t(177) = 2.09, printed p = 0.04, computed 0.03805 [0.03759, 0.03850].

The sealing limit is 10 passing rows per check type, so 23 further passing rows were recomputed and reproduce but are not sealed. Their printed and computed p values are: t(132.48) = 0.37 (0.71; 0.7120); t(74.4) = 0.04 (0.97; 0.9682); t(132.45) = -1.03 (0.31; 0.3049); t(131.35) = -1.43 (0.15; 0.1551); t(128.22) = -1.42 (0.16; 0.1580); t(128.23) = 0.16 (0.88; 0.8731); t(112.97) = 1.51 (0.13; 0.1338); t(132.48) = 1.17 (0.24; 0.2441); t(88.58) = -0.85 (0.40; 0.3976); t(88.03) = 0.74 (0.46; 0.4613); t(101.56) = 0.08 (0.94; 0.9364); t(86.71) = -0.90 (0.37; 0.3706); t(74.6) = 2.82 (.006; 0.0062); t(54.03) = 5.37 (below 0.001); t(53.38) = 5.33 (below 0.001); t(57.32) = 3.81 (below 0.001; 0.0003); t(29.76) = -2.15 (0.04; 0.0398); t(29.02) = -2.24 (0.03; 0.0329); t(28.06) = -0.75 (0.46; 0.4595); t(28.35) = -0.78 (0.44; 0.4419); t(116.90) = 9.66 (below 0.001); t(87.16) = 6.38 (below 0.001); t(133) = -6.74 (below 0.001). The row t(29.05) = -2.24 duplicates chk-8 at a second printed df. The t(29.76) = -2.15 row is the statistic of chk-12, and t(87.16) = 6.38 is the statistic of chk-11; in both cases the p value itself reproduces, and only the printed CI is the problem.

Confidence-interval triples (regression_consistency). Under the t-distribution at the printed df, with the rounding of b, the CI endpoints and t taken into account, 25 of the 35 triples are consistent. Ten are not, which reduces to seven distinct statistics. The kernel's own endpoint test (tolerance 0.03) flags two of them: b = 3.12, t(87.16) = 6.38, CI [2.17, 4.06] (expected endpoints 2.148 and 4.092) and b = -0.59, t(29.76) = -2.15, CI [-1.12, -0.05] (expected -1.1506 and -0.0294). Both are sealed as provisional findings with tier3_minor_rounding and does_not_affect_headline (the CI excludes zero under either reference, and the printed p values are not changed). The other five outlying statistics (b = 2.80, t = 6.74; b = -0.84, t = -1.43; b = -0.58, t = -2.24; b = -0.81, t = -2.69; b = -0.62, t = -0.90) are kernel-feasible at tolerance 0.03; their endpoints differ from the t-based endpoints by 0.01 to 0.02. Five further triples (b = -0.05, t = -0.28; b = 0.05, t = 0.16; b = 0.12, t = 0.22; b = 0.00, t = 0.16; b = 0.05, t = 0.08) are flagged by the kernel's implied-SE step only because beta is printed to two decimals and is small; once the rounding of b is included, each is consistent with its printed t.

Open leads from the lead list. The lead list named the following estimate-CI-t rows, and each was tested by the same rounding-aware calculation. Pairwise rows: t(133) = -6.74 with CI [-3.88, -1.72] and t(87.7) = -6.38 with CI [-4.40, -1.84] have no printed estimate of the same model. Their CIs are Tukey-adjusted for four conditions: with q(0.95; 4 groups, df) and SE = half-width x sqrt(2) / q, the implied t is 6.745 at df 133 (printed 6.74) and 6.384 at df 87.7 (printed 6.38), so these leads are explained by the stated Tukey adjustment. The covariate and main-effect rows t(54.03) = 5.37 and t(53.38) = 5.33 (both CI [0.32, 0.69]), t(57.32) = 3.81 (CI [0.21, 0.66]), t(28.06) = -0.75 (CI [-0.06, 0.02]) and t(88.58) = -0.85 (CI [-0.61, 0.24]) each reproduce their printed t within the rounding bounds of b, the CI and t (computed implied ranges 5.22 to 5.63, 5.22 to 5.63, 3.79 to 4.05, -1.46 to -0.68 and -0.92 to -0.86). The lead t(116.90) = 9.66 with b = 0.61 and CI [0.49, 0.73] reproduces its printed t (computed range 9.59 to 10.59). The pairwise row t(87.9) = 0.85 with CI [-0.39, 0.77] is Tukey-adjusted for four conditions: its midpoint 0.19 over the Tukey standard error gives an implied t of 0.857 (printed 0.85). None of these leads is a sealed finding.

Percentage with a count. "We received responses from 79% of our couples (N = 31)." With 47 couples in the sample, 31 responses is 65.96 percent; with 60 recruited couples it is 51.67 percent. The 79 percent is reached by 37 of 47 (78.72 percent) or 31 of 39 (79.49 percent). Neither 37 nor 39 is printed and the denominator is not stated, so the row is inconclusive rather than a finding.

Correlations. r = 0.47 (p < 0.01), r = 0.30 (p = 0.04), r = 0.14 (p = 0.37) and r = 0.03 (p = 0.83) cannot be tested without the number of observations behind each. For illustration only, with n = 47 the two-sided p values are 0.0009, 0.0405, 0.348 and 0.841.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the first Tukey-adjusted row to be an unadjusted p of 0.99 at df 136, the printed |t| would have to be about 0.013 (computed), not 0.28. For the second to be an unadjusted p of 0.83 at df 87.9, |t| would have to be about 0.215 (computed), not 0.85. The Tukey adjustment is the reading that reproduces both printed values from the printed statistics.

For the two CI findings, the printed |t| that would reproduce the printed endpoints under the t-distribution is the quantity that would need to change. For chk-11, the rounding bounds of the printed b and CI give an implied t between 6.52 and 6.61 at df 87.16 (computed), so the printed 6.38 would need to be replaced by a value in that range, or the printed endpoints would need to sit about 0.02 to 0.03 further out at each end. For chk-12, the implied t at df 29.76 lies between 2.21 and 2.29 (computed), against the printed 2.15. Neither change alters the p value category or the CI's exclusion of zero.

The degrees-of-freedom choice does not move the nhst results. For t = 0.28, the unadjusted two-sided p is 0.7806 at df 50, 0.7801 at df 100, 0.7799 at df 136, 0.7798 at df 200 and 0.7795 at df 1000 (computed).

## Falsification Checks & Alternative Explanations

Benign alternatives were tested for every failing or uncertain row.

First, the Tukey adjustment over four conditions is stated in the Methods and reproduces both adjusted p values, so those two rows are explained by the stated method and are not sealed as nhst discrepancies.

Second, for the two sealed CI rows the normal reference (z = 1.96) run on the same printed values is kernel-feasible for both, and the printed endpoints for 34 of the 35 triples are reproduced by normal critical values within rounding. This suggests that the printed intervals may be normal-theory intervals, which would differ from the t-based intervals the Methods describe. The paper states the t-distribution reference, and neither listed non-finding (rounding, footnote-explained denominator, unstated df) clears these rows, so they remain sealed as provisional. The authors could confirm which interval method was used.

Third, the 79 percent response rate has no stated denominator. The 47-couple, 60-couple and implied 37-of-47 and 31-of-39 readings were each tested, and the article states none of them, so the row is inconclusive.

Fourth, the four correlations have no printed n, so their p values cannot be checked deterministically.

Counts reconcile: 60 recruited minus 10, 2 and 1 excluded gives 47, matching the sample size stated in the Methods and used in the Results. The follow-up df values (for example 29.05) are close to n - 2 for the 31 follow-up participants, which is consistent with that sample.

## Limitations & Scope of Verdict

The verdict covers the 12 sealed checks: 10 nhst rows that reproduce, and 2 provisional regression findings of minor size. It does not verify means, standard deviations, effect sizes or model coefficients beyond the t, b and CI triples named above. The supplementary files and the OSF data were not retrieved, so no supplementary analysis is checked and none is claimed. The figures were not read as data. The article states that its data cannot be shared publicly, and no data were obtained. Two sealed rows (chk-7, which reproduces, and chk-11, a finding) are printed only in the published author response within the cached record, where the authors quote their supplementary text. The supplementary file itself was not retrieved, so its final wording could differ. The finding in chk-12 is printed in the article itself. The 23 passing rows that were recomputed but not sealed are listed above with their printed and computed values. The two CI findings depend on the t reference stated in the Methods; if the authors used normal-theory intervals, the findings would not apply.
