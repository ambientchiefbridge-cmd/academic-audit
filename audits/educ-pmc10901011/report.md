# Audit Report: How positive childhood experiences foster college students' adjustment: the role of sibling number and self-esteem

- Work ID: `educ-pmc10901011`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2024.1305609`
- PMCID: `PMC10901011`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC10901011, retrieved through the NCBI eutils efetch endpoint and pinned in the bundle snapshot by SHA-256 hash (`b031d087da87bdd7d1d78d7fd5ef8d16b4b82bf7cdcec63506082d30849b0510`). The paper reports a 2024 cross-sectional questionnaire study of Chinese college students. The Methods section states that 6,000 questionnaires were distributed and 5,787 valid questionnaires were recovered, a recovery rate of 96.45%. The three instruments are a ten-item Positive Childhood Experiences scale, a ten-item Rosenberg self-esteem scale, and the Chinese College Student Adaptation Scale with six dimensions and 51 items.

The analysis uses four main-text tables. Table 1 is a correlation matrix with sample means and standard deviations. Table 2 contains three mediation regressions. Table 3 summarizes the indirect effect with a bootstrap interval. Table 4 contains three moderation regressions with a four-level sibling variable. The precheck found no supplement files, no registered trial numbers, and no linked code repositories. The reference-level citation lookup returned HTTP 429 and checked zero references, so the retraction status of cited works was not assessed.

## Audited Claims & Verbatim Quotes

The Methods text gives the sex composition as: "The research participants were college students, consisting of 2,775 males, accounting for 47.95%, and 3,012 females, accounting for 52.05%." The ethnic composition is given as: "The research included 5,627 Han, accounting for 97.24%, and 160 ethnic minorities, accounting for 2.76%." The major composition is given in a single sentence that lists twelve categories and their counts, ending with: "252 were art students, accounting for 4.35%."

Table 1 prints the sex row as mean 1.520 and standard deviation 0.500. The ethnic row is printed as mean 1.028 and standard deviation 0.164. The major row is printed as mean 9.118 and standard deviation 2.411.

Table 2 prints the first model with the positive childhood experiences coefficient "0.423***(53.694)", the second model with "0.449***(47.828)", and the F statistics "F (1,5,785) = 2883.044" and "F (1,5,785) = 2287.526". The text describes the first model as having "t = 53.694, p = 0.000 < 0.05". The Table 3 bootstrap cell reads "0.257 ~ 0.288" for the indirect effect whose printed point estimate is 0.200.

## Deterministic Forensic Verification

Five substantive checks were run. All five reproduce from printed values. The verdict rests on these five checks.

1. Sex row, Table 1 (`table_ratio_and_subgroup`, subgroup conservation). The two counts sum to 5,787, which is the printed sample size. Coding male as 1 and female as 2 gives a pooled mean of 1.52048 (derived, rounds to the printed 1.520) and a sample standard deviation of 0.49962 (derived, rounds to the printed 0.500). The reverse coding gives 1.4795, which is not printed. The coding orientation is therefore inferred from the match. The printed percentages 47.95 and 52.05 also reproduce from the counts.
2. Ethnic row, Table 1 (`table_ratio_and_subgroup`, subgroup conservation). The counts 5,627 and 160 sum to 5,787. With Han coded 1 and minorities coded 2, the pooled mean is 1.02765 (derived, rounds to 1.028) and the sample standard deviation is 0.16398 (derived, rounds to 0.164). The printed percentages 97.24 and 2.76 reproduce from the counts before rounding (97.2352 and 2.7648).
3. Major row, Table 1 (`table_ratio_and_subgroup`, subgroup conservation). The twelve counts sum to 5,787. Coding the categories 1 to 12 in the order the Methods lists them gives a mean of 9.11820 (derived, rounds to 9.118) and a sample standard deviation of 2.41149 (derived, rounds to 2.411). The standard deviation is close to the rounding boundary, so the match is narrow. Every printed category percentage reproduces to two decimals.
4. Model 1, Table 2 (`regression_consistency`). The printed t of 53.694 squared gives 2883.046 (derived). The printed F of 2883.044 lies inside the range implied by the printed t at its rounding bounds, which is 2882.99 to 2883.10. The R-squared implied by t squared over (t squared plus 5,785) is 0.33261 (derived), which rounds to the printed 0.333.
5. Model 2, Table 2 (`regression_consistency`). The printed t of 47.828 squared gives 2287.518 (derived). The printed F of 2287.526 lies inside the range 2287.47 to 2287.57. The implied R-squared is 0.28337 (derived), which rounds to the printed 0.283.

Two further consistency checks were run and are not counted. The Model 3 R-squared of 0.520 is reproduced from the printed F(2,5784) of 3129.201 (derived 0.5197). The Table 1 correlation between positive childhood experiences and self-esteem (0.532), together with the printed standard deviations (0.727 and 0.614), implies an unstandardized slope of 0.44931 (derived), which rounds to the Model 2 coefficient 0.449.

No values were read off the simple-slope figures (Figures 1 to 3). Every number in this report is either printed in the paper or derived from printed values as stated above.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mediation chain printed in Table 2 and Table 3 has the following values: total effect c = 0.423, path a = 0.449, path b = 0.444, direct effect c' = 0.224, and indirect effect a times b = 0.200 (printed). Derived from the printed coefficients, a times b equals 0.19936. Under the rounding bounds of a (0.4485 to 0.4495) and b (0.4435 to 0.4445), the product ranges from 0.19891 to 0.19980. The printed 0.200 is therefore reachable only at the upper end of those bounds. The difference c minus c' is 0.199 (derived, with bounds 0.198 to 0.200), which is consistent with the printed indirect effect.

The printed proportion mediated, 47.16%, lies within the derived range of 46.97% to 47.29% computed from the rounding bounds of a, b and c. The point estimate from printed values is 47.13%.

Discrepancy not counted. The printed bootstrap interval for the indirect effect, 0.257 to 0.288, lies entirely above the printed point estimate of 0.200. Using the printed t values of the path coefficients (47.828 for a and 47.466 for b), the implied standard errors are 0.00939 and 0.00935. A normal-theory standard error for the product is then 0.00592 (derived), which gives an interval of 0.188 to 0.211. The lower bound of the printed bootstrap interval sits 9.6 of these standard errors above the point estimate. The kernel does not include a mediation check type, and the bootstrap specification (resample count, interval method, and any centering) is not printed in the paper. This discrepancy is recorded here for human review and is not a counted finding.

A benign scale explanation reconciles the interval. Model 1 is a simple regression of adjustment on positive childhood experiences, so the printed R-squared of 0.333 gives the standardized total effect as its square root, 0.577 (derived), and the ratio of that to the printed unstandardized c = 0.423 gives the scale factor between the two metrics. Applying that factor to a times b gives a completely standardized indirect effect of 0.272 (derived), with a range of 0.271 to 0.273 over the rounding bounds of a, b, c and R-squared. That value lies near the centre of the printed interval of 0.257 to 0.288. The most likely reading is that the printed interval is the bootstrap interval for the standardized indirect effect, which mediation software commonly reports beside the unstandardized one, printed next to the unstandardized point estimate. Under either reading the interval excludes zero, so the paper's mediation conclusion is unchanged.

Moderation (Table 4) was not recomputed beyond the printed t values. The Model 3 interaction for sibling category 3 is -0.078 with t = -3.696, which implies a standard error of 0.0211 (derived). The sibling variable is categorical with four levels, and the printed sibling counts needed to recompute the sibling row of Table 1 are not given in the paper.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the counted checks is a different category coding. For the sex and ethnic rows, the orientation was inferred from the printed means, and the reverse orientation gives means that are not printed (1.4795 and 1.972). For the major row, the listed order was tested against a standard disciplinary-code order, and only the listed order reproduces the printed mean of 9.118. These inferences are stated as inferences. The printed means and standard deviations reproduce under the stated coding, and no alternative coding was needed to reach a match.

A second alternative is a different denominator. All category counts sum to 5,787, the same sample size printed in each regression table. The 6,000 distributed questionnaires were not used as a denominator anywhere in the printed tables, so no denominator change explains the reproduced values.

Whole-row duplication was checked for Table 1, Table 2, Table 3 and Table 4. No two rows in the same table carry identical values across all columns, so no table copy-paste pattern was found.

The printed significance markers in Table 1 were not used as a counted check. The Ethnic-by-Grade correlation of 0.043 is marked *** while a two-tailed p near t = 3.27 at 5,785 degrees of freedom is about 0.001. Rounding of the printed correlation spans the 0.001 boundary, so the marker is consistent with the printed value and is not a discrepancy.

## Limitations & Scope of Verdict

The verdict covers five substantive checks on printed values: three subgroup mean and standard deviation reconciliations in Table 1 and two simple-regression t, F and R-squared consistency checks in Table 2. Those five checks reproduce. The verdict does not extend to the validity of the instruments, the adequacy of the mediation or moderation model, the causal reading in the Discussion, or the data-collection process, which is described only in summary (online distribution, a Harman single-factor test, and a stated common-method-bias result).

The audit had no access to the raw questionnaire data, the analysis syntax, or any supplement. The bootstrap interval in Table 3 is consistent with the standardized indirect effect rather than the printed unstandardized estimate; the bootstrap settings are not printed, so this reading is inferred and is not included in the verdict. The reference list was not checked because the citation lookup returned HTTP 429. The simple-slope figures were not read. The verdict is limited to the printed numbers in the four main-text tables and the counts in the Methods text.
