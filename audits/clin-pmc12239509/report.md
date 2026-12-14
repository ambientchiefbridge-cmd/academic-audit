# Audit Report: Effectiveness of Cucumis sativus L. Supplementation on Mood, Anxiety, and Sleep Quality: A Randomized Double-Blind Placebo-Controlled Study

- Work ID: `clin-pmc12239509`
- Track: `clinical-trials`
- DOI: `10.1002/hsr2.70979`
- PMCID: `PMC12239509`
- Journal: Health science reports

## Target Work & Canonical Source Anchors

- `pmc_pmc12239509` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12239509&retmode=xml` (SHA-256: `980fe2aab57513f23ac1de81b0e6d97986d48da2f19a591caa1f60a03eb111b1`)
- `ctgov_nct06246383` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06246383` (SHA-256: `dd5b759eaa525c37182c329ca061f14f061c6ef62797e054003f6fcf3fd5c585`)

The target is a 60-day, two-arm, double-blind, placebo-controlled randomized trial of a standardized cucumber extract (Q-actin, 20 mg per day) against rice-protein placebo. The paper is registered as NCT06246383. Its primary outcome is sleep quality. Secondary outcomes are fatigue, mood, stress, anxiety and health-related quality of life. The Methods state that the analysis used a 2 (Group) by 3 (Time: Day 15, Day 30, Day 60) repeated-measures ANCOVA with baseline as covariate, and that log10 transformation was applied to variables that departed from normality. Results are reported as F statistics with degrees of freedom and p-values. Data were collected from May to August 2024, and the article was published on 9 July 2025.

Four tables and one CONSORT flowchart are in the source. The flowchart image was not used for any value. Every number in this report is one of three kinds: printed in the paper, derived by the audit from printed values, or not used.

## Audited Claims & Verbatim Quotes

The audit covers the between-subject and within-subject F tests reported in the Results, the group sizes and ethnicity counts in Table 1, the overall mean age stated in the Participants section, and the percent changes in Table 3. Passages that anchor the counted checks are:

- Analysis method, Statistical Analysis section: "repeated measures ANCOVA, with baseline scores included as the covariate."
- Interaction tests, Results: "the interaction was nonsignificant, F (3, 231) = 0.62, p = 0.60."
- Age and sample, Participants section: "Participants were 81 adults (n = 27 men and n = 54 women, M age = 50.1 years)."
- Completion, Adherence section: "Of the 81 participants who enrolled and provided consent, 80 completed the trial."
- Table 1, age row: "Age 50.10 (7.0) 50.20 (8.8)."

The abstract also states "80 adults (M age = 50.10) were randomized", which conflicts with the 81 given in the Participants section and the Adherence section. The Table 3 percent-change values are quoted in the Results text but are not checked as counted items for the reason given below.

## Deterministic Forensic Verification

Eleven interaction F tests were checked with the nhst kernel, using the printed numerator and denominator degrees of freedom (3 and 231) and the printed p-value at its printed precision. Eleven checks returned REPRODUCED_CLEAN: F(3, 231) = 0.62, 0.61, 0.78, 1.80, 4.64, 1.97, 1.96, 2.02, 1.12, 0.56 and 1.18. The recomputed p-values were 0.6027, 0.6091, 0.5062, 0.1479, 0.0036, 0.1192, 0.1208, 0.1119, 0.3417, 0.6419 and 0.3181 respectively. Each rounds to the printed value at the printed precision. The F(3, 231) = 4.64 row was checked at three decimals against the printed 0.004.

One weighted-mean conservation check was run with the table_ratio_and_subgroup kernel. Using the Table 1 group sizes and means (42 with mean 50.10; 38 with mean 50.20), the implied overall mean is 50.148, which rounds to the printed 50.1 at one decimal. This uses N = 80 for the analysed sample, the same N reported as completers. The printed degrees of freedom are also consistent with N = 80: a between-subject error term of 77 equals 80 minus 2 groups minus 1 covariate, and the within-subject term of 231 equals 3 times 77. This consistency was derived by hand and is not a sealed check.

Quantities derived but not counted: the completion rate 80 of 81 is 98.77 percent, printed as 98.7 percent. The printed value equals the truncated figure rather than the rounded one. The female percentages in the control arm reproduce from its counts (28 of 42 is 66.7 percent).

Discrepancies seen but not counted:

1. Placebo-arm Table 1. The printed N is 38, but the female count of 26 reproduces its printed 60.5 percent only with a denominator of 43 (26 divided by 43 is 60.47 percent; 26 divided by 38 is 68.42 percent). The ethnicity counts for the placebo arm (36, 4, 2 and 1) sum to 43, and their printed percentages (84, 9, 5, 2) reproduce only with that denominator. A mismatch that disappears under another plausible denominator, and that the paper does not disclose, is excluded from the findings. The text's totals of 27 men and 54 women sum to 81, which matches a placebo arm of 39 (plus 42 controls), not 38 and not 43.
2. The Native Hawaiian or Pacific Islander row in Table 1 repeats the age values (50.1 (7.0) and 50.2 (8.8)) rather than reporting counts. This is a copy-paste pattern, so it is not treated as a cloned-tuple finding.
3. Of the seven Table 3 rows that have a Table 2 or Table 4 counterpart, only the CG mental-health value falls inside its rounding window when the percent change is computed under the conventional formula (baseline minus Day 60, divided by baseline). For CG perceived stress, the printed 47.39 percent compares with 10.75 percent derived (rounding window 10.57 to 10.93). For CG daytime fatigue, the printed 0.96 percent compares with 23.04 percent derived. For CG sleep quality the printed value is 23.32 percent against 16.67 percent derived (window 16.00 to 17.33). The Methods state that analyses used log10-transformed values, so the percentages may have been computed on a scale whose values are not printed. The percent-change arithmetic was therefore not sealed: no kernel mode covers it, and the formula is not stated.
4. Three p-values sit one printed unit away from the recomputed value: F(3, 231) = 1.16 with p = 0.32 (recomputed 0.326), F(3, 231) = 1.45 with p = 0.22 (recomputed 0.229), and F(3, 231) = 0.53 with p = 0.65 (recomputed 0.662). A fourth, F(3, 231) = 0.19 with p = 0.904 (recomputed 0.903), misses at three decimals. In each case the significance decision is unchanged, so these are not findings.
5. The Results state a 0.52 percent trait-anxiety change for "the CG"; the comparison group is the placebo group. Several Results sentences describe Table 3 values as improvements where the table prints negative signs, for example the mental-health change (text 36.94 percent improvement; table minus 36.94 percent).
6. The abstract states 80 randomized, while the Participants and Adherence sections state 81 enrolled, as noted above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed F statistic and degrees of freedom to the recomputed p-value, and from the printed group sizes and means to the overall mean. The sensitivity analysis asks what would change a counted outcome.

For the F tests, ten of the eleven printed p-values lie between 0.11 and 0.64, and one (F = 4.64, p = 0.004) is significant at alpha 0.05. A decision flip for the ten would require a recomputed p-value near 0.05, and none is close to it. A flip for the 4.64 test would require a recomputed p above 0.05, and the recomputed value is 0.0036. The rounding window for p at two decimals is plus or minus 0.005. The largest distance from a counted recomputed value to its printed value is 0.0038 (F = 0.78, p = 0.51, recomputed 0.5062), still inside that window.

For the weighted mean, the rounding window for the printed overall mean at one decimal is plus or minus 0.05 around 50.1, and the implied weighted mean is 50.148. The gap of 0.048 lies inside the window. If the placebo arm had 39 analysed participants and the overall mean were computed over 81, the check would need a placebo-arm mean that is not printed, so it could not be run.

For the Table 1 denominators, the placebo-arm percentages would reproduce under a denominator of 43. Under the printed denominator of 38, the same counts would give 68.42 percent female and 94.74, 10.53, 5.26 and 2.63 percent for the four ethnicity rows. Under the printed 38 the female count of 26 is inconsistent with the printed 60.5 percent, so either the count or the percentage is wrong, and the text cannot settle which.

For the Table 3 percent changes, the largest unexplained gap in the arithmetic is the perceived-stress value (47.39 printed against 10.75 derived under the conventional formula). A reading of the table on a transformed scale could change every derived value, so the sensitivity of the mismatch to the scale cannot be bounded from the printed material.

## Falsification Checks & Alternative Explanations

The eleven F tests were each checked against the printed p-value at its printed precision, and each one reproduced. The main alternative explanation for a mismatch would be a different test structure, such as a Greenhouse-Geisser or Sidak-corrected p. The Results print uncorrected F statistics, and the eleven recomputed p-values match the printed p-values without any correction, so the corrected alternative is not needed to explain them.

A second alternative is that the analysed sample was 81 rather than 80. With 81 analysed, the between-subject error degrees of freedom would be 78, not 77. The printed 77 therefore points to 80 analysed, which matches the disclosed one dropout. The 81 figure is the enrolled number, not the analysed one.

A third alternative for the Table 1 placebo arm is that the 43 denominator reflects a different sample, such as an enrolled count that includes participants who were later excluded. The paper does not disclose a second denominator, so this explanation cannot be tested from the material available, and the mismatch is recorded as a discrepancy rather than a finding.

For the Table 3 percent changes, one alternative is that the percentages were computed from the untransformed raw means, which are not printed, or from the log10 scale. Either would make the printed percentages unreproducible from the printed table. This is why the item is reported, not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict rests on eleven interaction F tests and one weighted-mean check. It does not cover the main-effect F tests, which were not sealed, the post hoc t tests, the Table 2 means and standard deviations beyond the age subgroup, Table 4, or the Table 3 percent changes. The main-effect and post hoc tests report p-values as inequalities or without test statistics for most comparisons, so they cannot be recomputed deterministically from the printed material.

The verdict is about the arithmetic consistency of the printed statistics. It does not assess the trial's randomization, blinding, adherence, adverse-event reporting, or the conclusion that the extract improves mood, sleep and quality of life. The paper's own Results state that the group-by-time interactions were not significant, and this report does not disagree with that reading. The data are stated to be available only on request, so the raw data were not available to the audit, and the Table 3 and Table 1 discrepancies cannot be resolved from the paper alone.
