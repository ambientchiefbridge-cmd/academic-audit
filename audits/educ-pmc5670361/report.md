# Audit Report: Montessori Preschool Elevates and Equalizes Child Outcomes: A Longitudinal Study

- Work ID: `educ-pmc5670361`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2017.01783`
- PMCID: `PMC5670361`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5670361` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5670361&retmode=xml` (SHA-256: `4574d589f492d8b4ddd30ebcc815733796542ca1c450b7d06a461dd8ee70a5e4`)

The canonical source is the JATS XML of the article (PubMed Central record PMC5670361), cached and hashed as listed above. The article reports a longitudinal lottery-based comparison of 70 children in two Montessori magnet preschools with 71 children in other schools, tested four times over three years (Methods, Participants). The article is a 2017 report in Frontiers in Psychology. The audit uses the printed text, the three printed tables, and the printed captions, including the sample sizes printed in the Figure 4 caption. Figure images were not read for values. The supplementary material, the raw data and the publisher PDF were not retrieved.

Sample sizes used in the checks are those printed in the text, tables and captions. Group sizes at Time 4 (58 Montessori and 66 control) are taken from the Figure 4 caption and are used only where the degrees of freedom in the text are consistent with them (df 122 equals 58 + 66 minus 2).

## Audited Claims & Verbatim Quotes

The audit covers the printed inferential statistics in the Results and Appendix, the participant counts in the Methods and Table 1, and the mastery-orientation percentages. Each sealed check carries its verbatim source passage in `proof.json`. The seven discrepancies are:

1. Academic achievement ANCOVA at Time 4, printed as F(2,119) = 7.24, p = 0.008 (Results). The printed numerator df of 2 does not reproduce the printed p.
2. Theory of mind ANCOVA at Time 4, printed as F(2,115) = 4.47 p = 0.04 (Results).
3. Executive function ANCOVA at Time 4, printed as F(2,118) = 3.00, p = 0.09 (Results, described as a trend).
4. Time 4 income-gap t test, printed as t(62) = 1.59, p = 0.41, Cohen d = 0.21 (Results).
5. Mastery choices at Times 3 and 4, printed as 45 of 69 (65%) against 33 of 71 (47%), Fisher p = 0.03 (Results).
6. The intent-to-treat version of the academic ANCOVA, printed as F(2,117) = 9.58, p = 0.002 (Methods, Lottery).
7. Table 1, Caucasian children in the Montessori group, printed as 48% under a column header of n = 70.

The sixteen passing checks cover the academic t tests at Times 3 and 4, the theory of mind t test at Time 3, the three income-group t tests, four F tests (school type, lower income, school enjoyment, social problem solving), the mastery comparison at the first two time points, the participant-flow counts (174, 141, 33 and 16), and the weighted mean of the Montessori and control ages (41.15 months).

## Deterministic Forensic Verification

Rows run and counted from the sealed bundle: 23 kernel checks were sealed, of which 7 are discrepancies and 16 reproduce. By type: 15 nhst rows (5 discrepancies, 10 reproduce), 2 contingency rows (1 discrepancy, 1 reproduces), 1 grim row (a discrepancy), 4 supplement_conservation rows (all reproduce) and 1 table_ratio_and_subgroup row (reproduces). Of the 16 passing rows, 10 are nhst rows (the per-type cap of 10 is reached), 1 is a contingency row, 4 are participant-flow rows and 1 is the weighted-mean row.

Each discrepancy was recomputed from its printed inputs with the kernel:

- chk-anc-academic-df: F = 7.24 at df (2, 119) gives p = 0.0011 (derived); the printed p is 0.008.
- chk-anc-academic-itt-df: F = 9.58 at df (2, 117) gives p = 0.00014 (derived); the printed p is 0.002.
- chk-anc-tom-df: F = 4.47 at df (2, 115) gives p = 0.0135 (derived); the printed p is 0.04.
- chk-anc-ef-df: F = 3.00 at df (2, 118) gives p = 0.0536 (derived); the printed p is 0.09.
- chk-inc-t4-t: t = 1.59 at df 62 gives two-sided p = 0.117 (derived); the printed p is 0.41.
- chk-mastery-t34-pct: 33 of 71 = 46.48% (derived), which rounds to 46 at zero decimals; the printed value is 47.
- chk-t1-caucasian-grim: 33 of 70 = 47.14% and 34 of 70 = 48.57% (derived), which print as 47 and 49; the printed value is 48.

The passing rows reproduce at the printed decimals. Examples: t(136) = 2.10 gives p = 0.0376 (printed 0.04); Fisher exact p for 37 of 70 against 35 of 71 is 0.737 (derived, printed 0.74); F(2,122) = 3.94 gives p = 0.0220 (derived, printed 0.022).

Rows recomputed by hand and not sealed, with the reason for each:

- Fisher Z for the two income-achievement correlations (0.46 and 0.23), printed as Z = 2.46, p = 0.01. No kernel mode tests the difference between two correlations. With the Figure 4 caption sizes (58 and 66) the Fisher Z is 1.43 (p = 0.15, derived). Any split of 141 children gives Z of at most 1.53 (derived). The printed Z does not reproduce on either reading. Listed as unsealed because the kernel has no two-sample correlation mode.
- Cohen d for executive function at Time 3, printed as 0.35 with t = 2.09 at df 135. For any split of the groups d is at least 0.356 (derived), so the printed 0.35 does not reproduce. No kernel mode tests Cohen d. Unsealed.
- Cohen d for theory of mind at Time 4, printed as 0.32 with t = 1.74 at df 122. With the Figure 4 sizes (58 and 66) d = 0.31 (derived). Unsealed for the same reason.
- Partial eta-squared for the executive function ANCOVA, printed as 0.03. The derived value is 0.025 with numerator df 1 and 0.048 with df 2. No kernel mode tests eta-squared. Unsealed.
- Income means by half. The lower half (n = 67, mean $32,627) and the higher half (n = 74, mean $105,804) pool to $71,032 (derived). Table 1 group means ($73,208 with n = 70 and $68,914 with n = 71) pool to $71,046 (derived). The gap of $14 is larger than the printed rounding, but the paper discloses one family that declined to state income and prints no n for the overall income mean. Inconclusive.
- Income split counts. The halves sum to 141, while the Table 1 footnote says one family declined to state income. The kernel's denominator check treats the printed 141 as conserved, so it returns REPRODUCED_CLEAN and is not sealed. This is listed as an unsealed discrepancy.
- Control school history. The printed counts are 43 (same schools), 26 (one switch) and 1 (two switches), which sum to 70 against 71 control children. The count 43 is printed as a word and the paper does not state that these categories cover every control child. Unsealed.
- Table 1 ethnicity chi-square, p = 0.63. No subsample counts are printed, so the chi-square cannot be run on printed values. The five control percentages each fit 71 children.
- Within-Montessori income t test, t(56) = 1.41, p = 0.16, d = 0.37: the p reproduces by hand (0.164, derived). Not sealed because the passing nhst rows are capped at 10.
- Creativity F(1,94) = 0.96, p = 0.33: reproduces by hand (0.330, derived). Not sealed for the same cap.
- Slope estimates (ΔB with SE and p) for academic growth, theory of mind growth and the control executive function slope. Beta and SE alone are not substantive. The printed p values lie inside the rounding ranges of beta and SE (derived p from 0.007 to 0.057 for the control executive function slope; z from 1.85 to 2.03 for the academic slope).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Four of the seven discrepancies share one mechanism that can be tested. For an ANCOVA with two program groups and one covariate, the numerator df for the group effect is 1, and the denominator df is N minus 3. The printed denominators (119, 117, 115 and 118) are consistent with that model. Recomputing with numerator df 1 reproduces the printed p in all four ANCOVA rows (0.0082, 0.0025, 0.0367 and 0.0859, derived, which round to 0.008, 0.002, 0.04 and 0.09). The printed partial eta-squared values for the two academic rows and the theory of mind row also match numerator df 1 (0.057, 0.076 and 0.037, derived) and not df 2 (0.108, 0.141 and 0.072, derived). The school-type analysis with three levels prints numerator df 2 and reproduces exactly (F(2,122) = 3.94, p = 0.0220, derived), which shows that df 2 is the correct label for a three-level model, not for the two-group models.

The Time 4 income t value is explained by the printed effect size. A d of 0.21 with balanced groups implies t near 0.84 (derived) and p of 0.40 to 0.41, which is close to the printed p. A t of 1.59 at df 62 gives d of at least 0.40 for any split of the groups (derived), which matches the printed Time 3 value and not the Time 4 value. The value of t that would reproduce the printed Time 4 p and d is therefore about 0.84, not 1.59.

The mastery percentage is sensitive to the base. At a base of 71 the count 33 gives 46.48% (derived). A base of 70 gives 47.14% (derived), which rounds to the printed 47. The printed Fisher p of 0.03 does not support the base of 70: the two-tailed Fisher p for 45 of 69 against 33 of 70 is 0.0404 (derived), which rounds to 0.04, while the base of 71 gives 0.0283 (derived), which rounds to 0.03. The printed p is therefore consistent with the base of 71 and the printed percentage is not.

The Table 1 percentage is also sensitive to the base. At 69 children all five Montessori percentages fit (33 of 69 is 47.83%, derived). At the printed 70, four fit and the 48% does not. The paper states no missing ethnicity value, so the printed base was used. Rounding down 48.57% to make the column add to 100 would also give 48.

Rounding bounds. The percentage 47 at zero decimals requires a value between 46.5 and 47.5. The value 46.48 is 0.02 below the lower bound, so the discrepancy is outside the half-unit tolerance. The F and t values are printed to two decimals, so the p values derived from them carry a rounding range that is far smaller than the gaps reported here.

## Falsification Checks & Alternative Explanations

Each discrepancy was rerun under the benign alternatives that the paper does not rule out.

- For the four ANCOVA rows, the alternative is numerator df 1. It reproduces each printed p, and for three rows the printed partial eta-squared. The paper does not describe a third group level in these models, so the printed df 2 is the discrepancy. The factor in these ANCOVAs is between subjects (Montessori against control), so a sphericity correction for a within-subject factor does not apply, and the verifier's sphericity note does not change the result. The significance decision is the same under both df (p below 0.05 for both academic rows and the theory of mind row; not significant at 0.05 for the executive function row under both df).
- For the Time 4 income row, the alternative is a t value other than the printed one. The printed d and p are consistent with each other at a t near 0.84, so the printed t is the value that does not match. Both p values are above 0.05.
- For the mastery row, the alternative is a base of 70 for the control group. The printed Fisher p rules it out (0.0404 against the printed 0.03). The paper states no missing-data rule for this comparison that would change the base.
- For the unsealed discrepancies (correlation difference, effect sizes, eta-squared, income means and the school-history count), the paper states no test that would resolve them with the printed values, so they are reported as unsealed rather than sealed.

Alternative explanations for the unsealed count rows: the declined family in Table 1 would lower the income-based count to 140, which does not explain the halves summing to 141, and no statement in the paper explains the school-history total of 70 against 71. The Time 4 analyses use 122 or 124 children (df 122 in the t tests and df 119 in the ANCOVA); this is consistent with the attrition described in the Methods and does not affect the df labels examined here.

## Limitations & Scope of Verdict

The verdict covers only the values printed in the article text, the three tables and the printed captions. It does not cover the supplementary material, the raw data or the figure images, none of which were retrieved. The kernel tests p values, t, F and chi-square statistics against their printed degrees of freedom, percentages against counts, and counts against printed totals. It does not test Cohen d, eta-squared, correlation differences or bootstrap intervals, so those rows are reported above as unsealed. The verdict is FINDING_CONFIRMED because seven kernel checks fail on printed values. None of the seven changes a significance decision in the article, and the passing checks cover the academic, mastery and income comparisons that the abstract reports.
