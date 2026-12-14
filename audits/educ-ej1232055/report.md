# Audit Report: A Meta-Analysis of Research on Technological Pedagogical Content Knowledge by Gender

- Work ID: `educ-ej1232055`
- Track: `education-policy`
- DOI: `10.30935/cet.634182`
- Journal: Contemporary Educational Technology, 2019, 10(4), 358-380

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF retrieved from the ERIC full-text host (source id `pdf_educ-ej1232055`, SHA-256 `a409fe2f2cea5b8e6fc795e497a4ee0f0bd9d662852941f2690bbe99a77b067b`). The paper is a 23-page meta-analysis by Ergen, Yanpar Yelken, and Kanadli that pools 29 primary studies (2007 to 2017) of technological pedagogical content knowledge (TPACK) by gender. It uses a random-effects model on Cohen's d, a subgroup analysis by TPACK sub-dimension on 25 studies, moderator analyses (place, design, study type, scale), and an Egger intercept test. Its quantitative content is carried in Table 1 (study and sample counts with percentages), Table 2 (subgroup analysis), Table 3 (overall and heterogeneity statistics), Table 4 (moderator Q tests), and Table 5 (Egger test). The PDF text layer of Table 2 is partly garbled, so only values that could be assigned to a row without ambiguity were used. No value was read from Figure 1 through Figure 4 images. Every number in this report is printed in the paper or derived from printed values by the arithmetic described below.

## Audited Claims & Verbatim Quotes

The methods statement used as the methods anchor for every check reads: "combining effect sizes in this study was performed according to Random Effects Model." Two verbatim quotes anchor the main numeric claims. The first reports the Egger intercept test: "the intersection value (B0) was calculated as -0.76339 for gender." The second reports the moderator heterogeneity for study type: "Q b value is 15.107, df 1, p -value is 0.000." Source locators for all nine checks were obtained with `desk.py quote` and are stored in `proof.json` with their verbatim quotes.

The paper's main claim is that the overall random-effects Cohen's d is -0.059 with a printed interval of (-0.111, -0.007), and that the Egger intercept does not indicate publication bias. The moderator analysis reports that research place, study type, and the TPACK subscale (Table 2) carry significant heterogeneity, while research design and scale do not.

## Deterministic Forensic Verification

Nine checks were run and all are recorded as `REPRODUCED_CLEAN`.

Three `supplement_conservation` checks (`denominator_conservation`) test whether printed category counts sum to the 29 included studies, with zero declared exclusions. Study type: 14 articles plus 15 theses equals 29, and the printed 48.28% and 51.72% reproduce (14/29 and 15/29). Research design: 24 experimental plus 5 relational equals 29, and the printed 82.76% and 17.24% reproduce. Scale: the nine scale rows (3, 14, 3, 2, 1, 1, 3, 1, 1) sum to 29, consistent with the scale column of Table 1.

Six `nhst` checks recompute analytic p-values from printed statistics. The Egger test (Table 5) uses t = 0.6922 with 27 degrees of freedom and two-tailed p; the exact ratio -0.76339/1.10291 gives t of -0.69216, and the two-tailed p is 0.494747, which rounds to the printed 0.49475 at five decimals. The printed t has four decimals, so the p interval implied by t in [0.69215, 0.69225] is [0.494691, 0.494753], which contains the printed value. Four moderator and heterogeneity Q statistics were tested as chi-square with one or four degrees of freedom, or as printed: research place Q_b = 9.358 (df 1) gives p = 0.00222, printed 0.002; research design Q_b = 0.349 (df 1) gives p = 0.55468, printed 0.555; study type Q_b = 15.107 (df 1) gives p = 0.000102, printed 0.000; scale Q_b = 9.168 (df 4) gives p = 0.05703, printed 0.057. The Table 2 subgroup Q_b = 44.25 (df 6) gives p = 6.6e-8, printed 0.000.

Arithmetic verified but not entered as checks. The Egger confidence interval is reproduced from the printed intercept and standard error with the t critical value for 27 degrees of freedom (2.0518): the interval is (-3.02637, 1.49959), against printed (-3.02638, 1.4996). The heterogeneity I-squared for Table 3 is (Q - df) / Q = (168.94 - 28) / 168.94 = 83.426 percent, printed 83.43. The chi-square critical value for 28 degrees of freedom at the .05 level is 41.337; the text prints it as "41,337."

`regression_consistency` was not run because the paper prints no regression coefficient with a standard error and t value; the overall effect is reported as a Cohen's d with an interval only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two computations that connect the printed heterogeneity and publication-bias statistics: I-squared from Q and its degrees of freedom, and the Egger t from the intercept and its standard error. Both reproduce from printed values.

Rounding sensitivity was derived from the printed precision. The random-effects standard error is printed as 0.025, so its rounding range is 0.0245 to 0.0255. Under a t distribution with 28 degrees of freedom (critical value 2.0484), the corresponding half-width of the printed interval lies between 0.05019 and 0.05223. The printed half-width is 0.052 plus or minus 0.0005, which overlaps that range. The fixed-effect standard error is printed as 0.009, with rounding range 0.0085 to 0.0095, giving half-widths between 0.01741 and 0.01946. The printed half-width of 0.0195 plus or minus 0.0005 overlaps that range as well. The printed intervals are therefore consistent with the printed standard errors under a t critical value, but not under a normal critical value of 1.96, which would give a random-effects half-width of 0.049.

For the Egger p-value, the printed t of 0.6922 has a rounding range of 0.69215 to 0.69225, which moves the two-tailed p between 0.494691 and 0.494753. The printed 0.49475 lies inside that range, so no counterfactual adjustment is needed to reproduce it. The Egger result does not change the conclusion of no detected asymmetry.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the Q_b and Egger p-values differ from printed values because a different test was used. The chi-square and t tests used here reproduce every printed p at the printed precision, so no alternative test was needed for those six values.

Alternative explanation two: the random-effects interval uses a normal critical value, and the printed standard error is a rounded value that differs from the one implied by the interval. The printed interval is consistent with a t critical value of 2.048 at the printed standard error, so this explanation is not needed. The paper does not state its interval method, and the check does not depend on it.

Alternative explanation three: the category counts in Table 1 reflect an undisclosed exclusion. Each printed percentage in Table 1 reproduces against the printed subtotal for its own variable, and no exclusion is disclosed. See the discrepancy list below.

Discrepancies seen but not counted. (1) Table 1 subtotals do not match the text total. The sample-group rows sum to 7,656 (154, 2,705, and 4,797), while the Findings section gives a total of 9,562 with those same three groups. The gender rows of Table 1 sum to 7,803 (4,441 female and 3,362 male), while the text gives 5,320 female and 4,242 male, summing to 9,562. The limitations paragraph reports 1.61, 48.22, and 50.17 percent, which reproduce on a base of 9,562 with 154, 4,611, and 4,797 respondents. The teacher difference, 4,611 minus 2,705, equals 1,906, the same gap as 9,562 minus 7,656. These figures are not reconciled in the paper. The printed Table 1 percentages reproduce against their own subtotals, so the mismatch is recorded here rather than counted.

(2) Study inclusion arithmetic. The text (p. 362) lists 6, 24, 7, and 3 excluded studies, which total 40 and leave 28 from 68, not the 29 stated. The flow chart (Figure 2) lists 39 excluded, with sub-items that add to 41 when the 2 and 2 whole-text and full-text items are included. The text's count of 3 and the flow chart's counts of 2 and 2 differ, and no single consistent reading was found. Not counted.

(3) Discussion limits. The Discussion (p. 370) states that the lower limit of the overall effect is -0.127 and that the upper limit is -0.027 and -0.077. Table 3 and the Findings section give -0.059 with interval (-0.111, -0.007). Not counted.

(4) The Egger t of 0.6922 is printed unsigned while the intercept is negative. Not counted.

(5) The scale percentage 48.27 for 14 of 29 studies is a truncation of 48.2759. Not counted.

(6) The chi-square critical value 41.337 is printed as "41,337" in the text. Not counted.

Whole-row duplication was checked across Tables 1, 3, and 4. No two rows repeat the same value tuple.

## Limitations & Scope of Verdict

The verdict covers the nine printed checks above, which are three count partitions and six analytic p-values. These checks test internal arithmetic. They do not test the primary studies, the effect-size extraction from those studies, the coding reliability reported as 95 percent agreement, or the forest and funnel plots, which are images and were not read.

Table 2 could not be fully recovered from the PDF text layer, so per-subscale intervals and p-values were not checked beyond the Q_b test for the subgroup set. The 25-study subgroup analysis and the 29-study overall analysis use different study sets, and the subgroup k values were not reconciled against the Table 2 row counts.

The discrepancies in the discrepancy list are recorded for the reader and do not change the verdict on the checks that were run. The verdict does not assert that the Table 1 counts are correct or incorrect; the paper's own text and table disagree on those counts, and the audit does not resolve that disagreement. The paper's policy discussion, including its interpretation of gender differences, is outside the scope of this audit.
