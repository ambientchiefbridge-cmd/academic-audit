# Audit Report: Racial discrimination and anger expression: a preliminary test of a social cognitive model.

- Work ID: `psyc-pmc13506903`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2026.1711803`
- PMCID: `PMC13506903`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13506903, retrieved from the NCBI E-utilities efetch endpoint and pinned by SHA-256 in the source snapshot (`ac83642f1d63561be0bb80d1daa84c445f7df7c543de970aa6bdbd55d7a27b81`). Precheck counted six tables, three figures, and one supplement file. The tables and the JATS text were used as checked sources. The supplement and the figure images were not opened.

The study is a cross-sectional survey of 159 community participants in New York, of whom 155 form the analytic sample. The text describes the sample as racially diverse, with 67% women, 39% Black participants, and 39% Latino/a participants. Mean age is 39.26 years (SD 12.93). The authors test whether social vigilance and discrimination-related rumination mediate the links from perceived racial discrimination, stigmatization, and physical threat to anger-in and anger-out, using PROCESS models with 5,000 bootstrap samples.

Two primary numeric sources are used in this audit: the analytic-sample statement in the Results and the race ANOVA reported in the Results. Table 1 (demographics), Table 2 (correlations), Table 3 (group means), and Tables 4 to 6 (indirect effects) were read for consistency. The cross-sectional design limits the causal reading of the mediation results, and the authors say so.

## Audited Claims & Verbatim Quotes

Claim A (Results): the analytic sample and the disclosed missing cases. The verbatim passage is "a final analytical sample of 155 (97.48% of full sample) had complete data on key variables and were included as the analytic sample." The same paragraph states "A total of 67.3% were women ( n = 103, 2 missing)."

Claim B (Results): race differences in rumination. The verbatim passage is "rumination, F (3,151) = 3.37, p = 0.02." The same sentence reports anger-out and anger-control tests with F(3,151) = 2.99, p = 0.04 and F(3,151) = 5.48, p = 0.002.

Claim C (Methods): the analysis approach for preliminary tests. The verbatim passage is "Preliminary analyses employ ANOVA for categorical predictors and correlations for continuous variables."

## Deterministic Forensic Verification

Two checks were run and both are consistent.

- chk-1 (`nhst`, F test): F(3,151) = 3.37, printed p = 0.02, two-tailed. The exact p from the F distribution with 3 and 151 degrees of freedom is 0.0202 (derived). At the printed precision of two decimals, the bound for a printed 0.02 is [0.015, 0.025), which contains 0.0202. Result: consistent, no decision change.
- chk-2 (`supplement_conservation`, denominator conservation): main analytic n = 155 (printed). Subgroup counts for women are 103 (printed in text) and for men 50 (printed in Table 3). Declared missing is 2 (printed in text). The sum 50 + 103 + 2 = 155 is derived and matches. The printed 67.3% (Table 1 gives 67.32%) reproduces as 103 / 153 = 67.32% (derived), which is the denominator of the disclosed non-missing gender counts. Result: consistent.

Derived values not counted: 155 / 159 = 97.48%, which matches the printed 97.48%. Table 1 race percentages with a denominator of 155 reproduce for Black participants (60 / 155 = 38.71%) and Latino/a participants (61 / 155 = 39.35%). White participants (10 / 155 = 6.45%) also reproduce.

Discrepancies that were not counted. Each is listed with its derived value and the reason it was not counted.

1. F(3,151) = 2.99, printed p = 0.04. The derived exact p is 0.0329, which falls outside the printed bound [0.035, 0.045). The significance decision at alpha 0.05 does not change. The brief excludes this type of mismatch.
2. F(3,151) = 5.48, printed p = 0.002. The derived exact p is 0.0013, outside the printed bound [0.0015, 0.0025). The decision does not change, so this is not counted.
3. The age correlation is printed as r(151) = -0.20, p = 0.01. Table 2 states n = 152 for age correlations, which implies df = 150. The derived two-tailed p at r = -0.20 is 0.0132 with df 151 and 0.0135 with df 150. Both round to 0.01, so the df label does not change the printed p.
4. Table 3 gives Latino/a n = 62. Table 1 gives 39.35%, which equals 61 / 155. The Table 3 group counts sum to 156 with 62 and to 155 with 61. The four-group ANOVA df of 151 implies N = 155, which is consistent with 61. This is a single-cell mismatch that the other sources contradict, so it is not counted.
5. Table 1 gives Other race as 11.25%. No integer count out of 155 gives 11.25% (17 / 155 = 10.97%, 18 / 155 = 11.61%, derived). Three Table 1 race rows reproduce only with a denominator of 151, the same denominator that fits the education rows (item 6): Asian/Pacific Islander 7 / 151 = 4.64%, American Indian/Alaska Native 4 / 151 = 2.65%, and Other 17 / 151 = 11.258%, printed as 11.25% (derived; truncated rather than rounded). Table 1 therefore mixes denominators of 155 and 151 across race rows, and the implied counts 61 + 7 + 60 + 10 + 4 + 0 + 17 = 159 (derived) exceed 155, so the race rows are not a partition of the sample; the percentages sum to 103.05% (derived). Table 3 gives Other race n = 24, which equals 7 + 17 (derived), consistent with Table 3 pooling Asian/Pacific Islander with Other. These mismatches disappear under an alternative denominator or grouping the paper does not rule out, so they are recorded here and not counted.
6. Table 1 education percentages reproduce exactly with a denominator of 151 (counts 1, 19, 33, 38, 22, 24, 2, and 12 sum to 151, derived). The analytic sample is 155 and the text states complete data, but four cases are not accounted for. Table 3 gives high school n = 53 and some college or more n = 97 (sum 150), while Table 1 implies 98 for some college or more. The text states "about 65%" for some college or more, which fits 97 or 98 out of 150 or 151. The four-case gap is undisclosed, so it is recorded here and not counted.

The mediation tables were checked for internal arithmetic only. For each primary model the total indirect effect equals the sum of the social vigilance and rumination effects at printed precision, for example 0.08 + 0.06 = 0.14 for anger-in with total discrimination. Those bootstrap intervals are containment checks and are not counted under the brief.

Result: two substantive checks, both consistent. The verdict meets the two-check minimum for a clean verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed p = 0.02 is consistent with any exact p in [0.015, 0.025). The F value is printed to two decimals, so its rounding bound is [3.365, 3.375). Across that range the derived exact p runs from 0.0200 to 0.0203 (derived), which lies inside the printed bound.

For chk-2, a change of the male count from 50 to 51 would make the sum 156 against the main n of 155 with two declared missing, which would fail. A change of the declared missing count from 2 to 1 would also fail. The 2 missing cases are printed, so the sensitivity bound is one case in either direction.

The mediation intervals (Tables 4 to 6) cannot be recomputed without the raw data, so no sensitivity to bootstrap seed or resampling was assessed. The sensitivity analysis reported in the text concerns statistical power for regression effects and was not recomputed.

No value in this report was read from a figure image. The Results text and the printed tables are the only sources of the values above.

## Falsification Checks & Alternative Explanations

Alternative one: the gender denominator of 153 might indicate a case-level exclusion rather than missing responses. The text states "2 missing" directly, which is an explicit disclosure. The sum 50 + 103 + 2 = 155 closes exactly, so the disclosed explanation is internally consistent.

Alternative two: the race percentages in Table 1 might use a different denominator. Black, Latino/a and White percentages reproduce with 155, while Asian/Pacific Islander, American Indian/Alaska Native and Other reproduce with 151. The race rows are therefore not treated as a single partition here.

Alternative three: the education denominator of 151 implies four undisclosed cases beyond the gender-missing cases. This is an alternative explanation for the education counts that the paper does not address, and it is recorded as a discrepancy above.

Alternative four: the F test df could reflect a different number of groups. Four race groups give df1 = 3, and N = 155 gives df2 = 151. This matches the printed df and supports the analytic sample of 155, which in turn supports the Latino/a count of 61 over 62.

Reading Tables 1 to 6 row by row found no duplicated rows or copied value tuples.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two checks: one F-test p-value recomputation and one denominator-conservation check. These are the only checks that meet the substantive standard in the brief. The verdict is limited. It does not establish the mediation results, the correlations, the group-difference superscripts in Table 3, or the bootstrap intervals in Tables 4 to 6, because these need raw data or are containment-only.

The two F tests at p = 0.04 and p = 0.002 were not counted, which leaves the verdict resting on the one exact F test and on the disclosed gender counts. The discrepancies listed above should be read as the main open items. The supplement and figure images were not used. The reliability coefficients (alpha values from 0.79 to 0.92) are printed in the text and were not recomputed, because item-level data are not available.

The sample description, the mediation design, and the cross-sectional limits are as the authors state them. This audit does not assess the theory or the choice of covariates.
