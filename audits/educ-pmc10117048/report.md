# Audit Report: Undergraduate STEM Students' Science Communication Skills, Science Identity, and Science Self-Efficacy Influence Their Motivations and Behaviors in STEM Community Engagement

- Work ID: `educ-pmc10117048`
- Track: `education-policy`
- DOI: `10.1128/jmbe.00182-22`
- PMCID: `PMC10117048`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

- `pmc_pmc10117048` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10117048&retmode=xml` (SHA-256: `2cf7c0747372deb3ea5324cef2a37b72db8b18119c7229a2e2852b04f2bbdfac`)

The target is a 2023 survey study of undergraduate STEM students at one land-grant university. The survey was distributed in spring 2022, and the paper states that n = 110 students completed the entire survey. It reports four community engagement scales (two motivation scales and two behaviour scales) and three affective measures (science communication skills, science self-efficacy and science identity). The study uses simple linear regressions and a one-way ANOVA with Tukey post hoc tests. The canonical source is the PMC JATS XML above. The paper has seven tables and two figures. Figure images were not examined numerically, and no supplementary files are listed. Raw survey responses were not retrieved, so every check below uses printed summary values only.

## Audited Claims & Verbatim Quotes

The sample size is stated in the Methods as "In total, n = 110 students completed the entire survey." The Table 4 caption reads "Descriptive statistics of the 110 survey responses," and the Table 4 means are printed as "Mean 3.536 3.883 2.889 2.63889 4.10 4.088 3.616." The Scale 4 item is "Overall, how often do you engage with your local community in STEM engagement or outreach activities?" (Table 1).

The Table 5 block reads "F 49.68 7.561 df 1, 108 1, 108 P value <0.0001 0.0070 R squared 0.3151 0.06543." The Table 6 block reads "F 17.70 13.22 4.122 0.07151 DFn, DFd 1, 104 1, 104 1, 104 1, 104 P value <0.0001 0.0004 0.0449 0.7897." The Table 7 blocks print df 1, 108 for every predictor and scale.

The audited claims are: the five printed means of Table 4 and the Scale 4 mean; the F statistics, df and p values of Tables 5, 6 and 7; the R-squared values, which equal F / (F + df2) for each simple regression; the count sums in Tables 2 and 3; the Table 1 reliability coefficients; and the Results and Discussion statements that compare printed values.

## Deterministic Forensic Verification

Twenty-two checks are sealed: one ARITHMETIC_IMPOSSIBILITY finding (chk-grim-scale4-mean), five GRIM passes on Table 4 means (chk-grim-scale1-mean, chk-grim-scale2-mean, chk-grim-scale3-mean, chk-grim-selfefficacy-mean, chk-grim-identity-mean), and sixteen nhst F-test passes (four in Table 5, four in Table 6, and eight in Table 7). In all, 6 mean checks and 20 F rows were run. Four Table 7 science self-efficacy F rows were run by hand with the same F survival function and reproduce, but they are not sealed. Twenty R-squared values were checked by hand against F / (F + df2) and all reproduce at printed precision; no kernel mode tests R-squared from F alone, so these are not sealed.

The failing check is the Scale 4 mean. Scale 4 is one item, so each respondent contributes one whole-number score. With N = 110, the possible means at five decimals are 290/110 = 2.63636 and 291/110 = 2.64545. The printed 2.63889 falls between them, and no integer total over 110 responses produces it. The same value is reproduced exactly by 285/108 = 2.63889. The Scale 1, 2 and 3 means (3.536, 3.883 and 2.889) reproduce from 1945/550, 3417/880 and 1589/550 respectively, and the self-efficacy and identity means reproduce from 1349/330 and 1989/550.

All 16 sealed F rows reproduce. For each row I recomputed p from the printed F and df at the printed F precision and compared it with the printed p. The Table 6 Scale 4 row (F = 0.07151) and the Table 7 science communication Scale 2 row (F = 15.07, p = 0.0002, exact p = 0.000179) sit near a rounding boundary. Both reproduce.

Count sums were checked as follows. Table 3 gender (18 + 86 + 5 + 1), race (3 + 8 + 88 + 9 + 2) and academic progress (24 + 20 + 37 + 16 + 9 + 4) each sum to 110. Table 2 major counts sum to 105, five short of 110. Table 2 prints no total, so this is a count-only sum, and it is not sealed; see the falsification section. Table 1 alphas range from 0.755 to 0.892, all above the 0.7 threshold stated in the Methods.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the Scale 4 mean behaves under different integer denominators. Under the paper's stated N = 110, the nearest attainable means are 2.63636 (total 290) and 2.64545 (total 291). The printed 2.63889 lies 0.00253 above the first and 0.00656 below the second. Under N = 108 it is exact, since 285/108 = 2.63889. The two Scale 4 regressions in Tables 5 and 7 print df 1, 108, which is N - 2 for N = 110, so the regressions were fitted to 110 cases. The descriptive mean and the regression sample therefore disagree on N.

Sensitivity to scoring was tested. With half-point scoring (items_per_score = 2) and N = 110, the candidates are 580/220 = 2.63636 and 581/220 = 2.64091, and neither reproduces the printed value. Scanning N from 90 to 120 and items_per_score from 1 to 8, the printed value is reproduced at N = 108 for every items_per_score tested, and no items_per_score value tested reproduces it at N = 110.

The headline ordering is not sensitive to this. Under either integer candidate, Scale 4 (2.636 or 2.645) remains below Scale 3 (2.889) and the two motivation scales (3.536 and 3.883). The regression slopes, F values and p values do not use the descriptive mean, so they are unchanged.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: two respondents did not answer the Scale 4 item, so the mean is over 108. The paper states that all 110 students completed the entire survey, and its Scale 4 regressions print df 1, 108, which corresponds to 110 cases. The alternative is therefore not supported by the paper's own statements.

Alternative explanation 2: half-point or differently scaled scoring. The response options for Scale 4 are not printed. Half-point scoring still fails at N = 110 (580/220 and 581/220). Other scoring schemes cannot be excluded from the printed information, but none tested reproduces 2.63889 at N = 110.

Alternative explanation 3: the Table 6 df of 104 instead of 108. This is explained by the paper. The Table 6 caption lists 1st to 5th year only, and Table 3 prints 4 respondents in the Other category. 110 - 4 = 106 respondents, which gives df 104. This is not a finding.

Table 2 (major counts sum to 105 against 110): not sealed. The table prints no total, and the paper does not state that every respondent answered the major question. The sentence "n = 110 students completed the entire survey" concerns survey completion, not item-level completeness, so the shortfall is not ruled out by the text.

Text statements compared with the tables: the statement that effect sizes are larger for science communication and self-efficacy than for identity holds for the average R-squared across the four scales (0.118, 0.099 and 0.077) and for Scales 1 to 3. It does not hold for Scale 4, where identity has the largest R-squared (0.1426, against 0.0770 for communication and 0.0850 for self-efficacy). The Discussion sentence on predictor strength has the same Scale 4 exception. Two statements could not be tested: the R-squared values above 0.3 among affective measures (tables not shown) and the claim that Scale 3 item 5 was significantly lower (no test printed).

Near-threshold rows, listed for completeness: Table 6 Scale 4 (F = 0.07151, R-squared 0.0006872), which is consistent only for F values at the top of its rounding band; Table 7 science identity Scale 4 (F = 17.97, R-squared 0.1426), consistent across the full F rounding band; Table 7 science communication Scale 2 (p = 0.0002 against exact 0.000179).

## Limitations & Scope of Verdict

This audit uses printed summary statistics only. No item-level data, standard errors, t statistics for the slopes, or ANOVA F and post hoc values are printed, so the standard deviations printed in Table 4 and the ANOVA described in the Statistical analysis section could not be recomputed. Figure images were not examined numerically. The verdict is FINDING_CONFIRMED with severity tier tier2_table_arithmetic and headline impact does_not_affect_headline. The finding is limited to one descriptive mean and its denominator. It rests on the paper's stated sample size of 110 and its printed regression degrees of freedom; if the paper's authors excluded two respondents from the Scale 4 descriptive statistic only, the printed mean would be consistent and this finding would not stand. The paper gives no such exclusion.
