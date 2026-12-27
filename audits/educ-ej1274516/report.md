# Audit Report: The Effect of Digital Story Applications on Students' Academic Achievement: A Meta-Analysis Study

- Work ID: `educ-ej1274516`
- Track: `education-policy`
- DOI: ``
- PMCID: ``
- Journal: African Educational Research Journal

## Target Work & Canonical Source Anchors

- `pdf_educ-ej1274516` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1274516.pdf` (SHA-256: `1fe07be5102871c0d15800618a3396373fec5dad5124aed3a598b4cef8f5e525`)

The paper is a random-effects meta-analysis of experimental studies on digital story teaching and student academic achievement, published in the journal's special issue 8(3) in October 2020. Its authors report that data were collected in April 2020 from six bibliographic sources, that 83 candidate studies were screened, that 38 were excluded and that 45 studies were included. Because some studies report more than one achievement area, the analysis contains 94 effect sizes and 6,520 students (3,271 in treatment groups and 3,249 in control groups, according to Table 2). The first page of the cached PDF matches the title and authors on the work record. The cached copy has 14 pages, nine numbered tables and three figures. Table values were read from the PDF text layer and, where the text layer split a row, from a rendered page image. Figure values, including study weights, the trim-and-fill adjustment and the funnel plots, were not extracted and no kernel was run on them. No supplement is cited in the cached copy, and study-level extraction sheets were not retrieved.

## Audited Claims & Verbatim Quotes

The main claims are the pooled random-effects estimate, its confidence interval and heterogeneity statistics, the publication-bias statistics, the moderator analyses, and the descriptive counts that define the sample. Each claim was checked against its own table, its own printed statistics and the paper's text. The abstract states "the average effect size was estimated as 0.750". The Findings text states "a total of 6520 students were collected in the meta-analysis study" and, in the next sentence, "3271 students were in the experimental groups of individual studies and 3749 students were in the control groups". Table 2 prints "3271 3249" under the column headings "N (Treatment) N (Control)". The text reports the study-type split as "36 articles (38.29%)" and "58 of which are postgraduate education dissertations (61.70%)" out of a total of 94. The text states that the heterogeneity Q value "was found to be 433,754" with 93 degrees of freedom, which matches Table 3. The moderator tables report the course-type interval for non-mathematical studies as 0.585 with a 95 percent interval of 0.485 to 0.929 and a standard error of 0.051.

## Deterministic Forensic Verification

Rows run: 38 printed percentage cells across the five descriptive blocks of Table 1 and the sample-size and duration rows in the text; 13 estimate, standard error and interval rows (Tables 3, 4, 6, 7, 8 and 9); two text-against-table pairs (3749 against 3249 students, and 9 against 93 degrees of freedom); five chi-square p values recomputed from the printed Q statistics (Tables 3, 6, 7, 8 and 9); and hand arithmetic on the heterogeneity statistic, the critical chi-square value and the Mullen ratio.

Rows sealed: 26 checks. Twenty are findings: 17 percentage checks (one per failing cell), one text-against-table count check, one text-against-table degrees-of-freedom check and one interval check. The other six are passing blocks of percentage cells, sealed as reproduced. Five chi-square p values and all other interval rows except the one flagged below reproduce and were not sealed as separate checks.

Rows that miss the kernel: 17 of the 38 percentage cells. Each is listed in the Counterfactual section with its count, printed value and exact value. The text count of 3749 control students misses Table 2 (3249) by 500, and the Table 8 non-mathematical interval misses its printed standard error by a wide margin: the printed upper limit of 0.929 implies a standard error of 0.113, while the printed standard error of 0.051 gives an upper limit of 0.685. The lower limit of 0.485 agrees with the printed estimate and standard error.

Rows near a threshold: the pooled interval (0.637 to 0.862) and the course-type Q-value were compared at the printed precision of their standard errors and reproduce within half a unit of the printed standard error. The Table 9 origin Q-value of 0.001 gives a chi-square p between 0.969 and 0.982 across its rounding range, which includes the printed 0.977.

Derived arithmetic, not printed by the paper: the I-squared value (433.754 minus 93, divided by 433.754) is 78.559 percent, which matches Table 3. The chi-square critical value for 93 degrees of freedom at the 0.05 level is 116.511, which matches the text. The Mullen ratio 7854 / (5 x 94 + 10) is 16.3625, which matches the printed quotient.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The 17 percentage misses share one mechanism. Every printed percentage in the paper uses the denominator 94, which the paper states and which the printed counts in each block sum to. For each of the 38 printed cells, the exact value is count divided by 94. Under half-up rounding to two decimals, 21 cells reproduce and 17 do not. Under truncation to two decimals, all 38 cells reproduce. The 17 failing cells are exactly the cells where the two rules differ, and each printed value equals the truncated value. The gap between the printed value and the exact value is between 0.0051 and 0.0091 percentage points across the 17 cells, every one above the 0.005 half-unit tolerance. No integer count at n = 94 gives any of the 17 printed values under half-up rounding, and no integer denominator gives the printed value for its printed count. The paper does not state a truncation rule, so the printed values are not reproduced under the rounding rule the kernel applies.

The course-type interval mechanism is a transcription error in the upper limit. Under the normal reference and the printed standard error of 0.051, the interval is 0.485 to 0.685. The printed standard error is consistent with the course-type Q-value of 12.414: a fixed-weight recomputation from the printed estimates and standard errors gives about 12.48, and the printed chi-square p-values for the moderator Q-values reproduce. Replacing the printed upper limit with 0.685 would make the row internally consistent. This sensitivity result is derived, and it does not depend on any figure.

The text count mechanism is a single number that does not match the table. Changing the text value to 3249 would make the text total of 6520 agree with 3271 plus 3249, and the table total already agrees with that sum. Keeping 3749 would require the total to be 7020. No subset, exclusion or missing-data rule is stated for the control-group count, so the sum does not admit a benign explanation in the text.

## Falsification Checks & Alternative Explanations

Percentage checks. The first alternative is a different denominator. The counts of each block sum to 94, and the paper states a total of 94 studies, so no other denominator is printed or implied. The second alternative is a truncation convention. It reproduces all 38 cells, and it is a convention the paper does not state. The kernel tests rounding rules, and the differences are larger than the half-unit tolerance, so these 17 cells are sealed as findings. The 21 cells that round correctly are sealed in six passing blocks, and they are consistent with either convention.

Count check. The alternative that the text value (3749) is correct and the table value (3249) is wrong is excluded by the text total of 6520, which equals 3271 plus 3249. The alternative that the table counts a subset is excluded because the table heading says "Sample size achieved through meta-analysis studies" with no subset label, and the text describes the same population. The paper's descriptive text reports 3271 treatment students, which matches the table, so the text value is the one that does not reconcile.

Degrees-of-freedom check. The sentence beside Table 2 says "9 degrees of freedom of Q value (433,754)", while Table 3 prints 93 for the same Q value. The rendered page was read and prints 9, so this is not a text-extraction error. The same sentence gives the critical value for df = 93, and 94 effect sizes give 93, so the heterogeneity result stands and the text value is a likely dropped digit.

Interval check. Random-effects intervals for a standardized mean difference are symmetric around the estimate on the scale of the estimate, and the paper states that all calculations used a 95 percent interval. The printed interval for the non-mathematical row is centered at 0.707, not at its estimate of 0.585. A log transformation does not apply to a standardized mean difference, so no transformation explains the asymmetry.

Chi-square checks. Each Q-value p-value was recomputed with its printed degrees of freedom and reproduces within the rounding range of its Q-value. The heterogeneity p-value in Table 3 is printed as 0.000 and reproduces. None of these checks was sealed because each reproduces.

Unsealed observations. Table 5 reports a Rosenthal fail-safe N of 7854 from a printed Z of 27.08207 with 94 studies and a two-tailed alpha of 0.05. The standard formula, N = (Z x square root of k / 1.95996) squared minus k, gives about 17,853 from the same inputs, and the printed N would need a Z of about 18.02. The paper does not print the formula, and no kernel tests fail-safe N, so the value is recorded here and not sealed. Two course-type and level Q-values (12.414 and 15.166) were compared with fixed-weight recomputations from the printed rows (about 12.48 and 15.19). The paper uses random-effects weights, and their between-group term needs a tau-squared value that is not printed, so these are recorded as not testable rather than sealed.

## Limitations & Scope of Verdict

The verdict covers internal consistency of the printed numbers: the descriptive counts, the percentages derived from them, the interval and standard-error arithmetic, the chi-square p-values, and the agreement of the text with the tables. It does not assess the design of the meta-analysis, the inclusion criteria, the coding or the reliability of the coding, which the paper reports as 97 percent by a formula the audit did not reproduce. The findings are limited to the cached PDF. Study-level data, the coding sheet and the figures were not retrieved, so the study weights, the funnel-plot and trim-and-fill values and the forest-plot intervals are not tested. The fail-safe N is recorded but not sealed. The verdict makes no claim about the effect of digital story teaching outside the numbers in this paper.

The defects found do not change the pooled estimate, its interval, the heterogeneity statistics or the moderator p-values. They concern one control-group count and one degrees-of-freedom value in the text, one upper limit in a moderator row, and a set of percentages that use truncation where the kernel expects rounding. The headline impact is therefore recorded as not affecting the headline.

