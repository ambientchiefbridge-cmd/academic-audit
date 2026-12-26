# Audit Report: Keeping Students Connected and Engaged in a Wet-Lab Research Experience during a Time of Social Distancing via Mobile Devices and Video Conferencing Software

- Work ID: `educ-pmc9053068`
- Track: `education-policy`
- PMCID: `PMC9053068`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC9053068, retrieved from the NCBI efetch endpoint and recorded in the source snapshot with its SHA-256 digest. The paper is a teaching report from the First-year Research Immersion program at a public university. It describes how remote students joined in-person wet-lab course-based undergraduate research sessions in spring 2021 through mobile devices and video conferencing, and it reports student feedback. Four research tracks are described. The printed quantitative content is limited to one descriptive table of lab formats (Table 1, no numbers), one table of collaboration scores from the Laboratory Course Assessment Survey (Table 2, with means, standard deviations, sample sizes and percentages of the possible range), and a small set of percentages from student feedback in the text. The supplemental appendices and the Figure 1 image were not retrieved, so nothing printed only there is checked.

## Audited Claims & Verbatim Quotes

Three groups of printed numbers were tested. The first is the mean collaboration score for each group in Table 2 (traditional n = 68, CURE n = 73, FRI n = 96). Each mean should be the average of a whole-number total of six items, each scored 1 to 4, so the mean times n should be a whole number. The second is the percentage-of-range column in Table 2. The third is the ranking percentages in the text (78%, 9% and 7%), which are reported against the sample of n = 95 stated in the text.

The scale and sample sizes are anchored by the Table 2 footnote, which reads "For a possible mean range of 6-24", and by the text sentence "n = 95" that follows the ranking question. The Table 2 rows are anchored by the printed cells for each group, for example "Traditional (LCAS ref) 20.87 4.0 68 87.0%".

## Deterministic Forensic Verification

Table 2 means. The three printed means were tested with the GRIM check at two decimals, with items per score 1 and a score range of 6 to 24. Traditional, 20.87 with n = 68: 1419 over 68 is 20.868 and rounds to 20.87. CURE, 21.11 with n = 73: 1541 over 73 is 21.110 and rounds to 21.11. FRI, 23.50 with n = 96: 2256 over 96 is exactly 23.50. All three are arithmetically possible, and each is sealed as a reproduced check. Rows run: 3. Rows sealed as reproduced: 3. Rows failing: 0.

Table 2 standard deviations (4.0, 3.2 and 1.5) are printed to one decimal with n of at least 10. The GRIMMER check is not substantive at that precision, so the standard deviations were not sealed.

Table 2 percentages of the possible range. The printed values (87.0, 88.0 and 97.9) reproduce as each mean divided by 24, which is the scale maximum: 20.87 over 24 is 86.96, 21.11 over 24 is 87.96 and 23.50 over 24 is 97.92. The stated range of 6 to 24 would give (mean minus 6) over 18, which is 82.6, 83.9 and 97.2 for the same three means. The text claims that FRI collaboration is above 95 percent and the reference groups are below 90 percent hold under either formula. No kernel check takes the stated formula, so this column is reported as an unsealed definitional difference and not as a finding.

Ranking percentages in the text. With n = 95, the printed values are reproduced by 74 (77.9, printed 78), 9 (9.47, printed 9) and 7 (7.4, printed 7). These are the only whole counts that give the printed values, and together with an implied 5 respondents in unprinted options they account for the 95 students. Checked by hand and not sealed, because the counts are not printed.

Percentages without a stated sample size. The text reports 49% (survey no. 1), 58% (survey no. 2), 68% (end-of-semester connection) and 62% (end-of-semester contribution). No sample size is printed for any of these, so they cannot be recomputed and are listed as untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The GRIM result depends on the score being a whole-number sum of six items. If the paper had used averaged item scores, the arithmetic would change, but the printed range of 6 to 24 and the footnote make the sum reading the stated one. For each mean, only one whole total falls inside the rounding interval: 1419 for 20.87, 1541 for 21.11 and 2256 for 23.50. A total of one unit lower or higher would print a different mean at two decimals.

The percentage-of-range finding is sensitive to the formula. Under mean over 24 the printed values reproduce exactly. Under the range formula the reference groups are lower by about 4 points and the FRI group by about 0.7 points. The text's directional claims are unchanged under either formula, so the sensitivity analysis gives no headline change.

## Falsification Checks & Alternative Explanations

Alternative one: the sample sizes in Table 2 differ from the sizes used for the means, for example because some students left items blank. The footnote does not describe missing items, and the GRIM test assumes that every item was answered. The reproduced means are consistent with complete data over the printed n, and no other n is printed. No missing-data explanation is needed.

Alternative two: the means are of a different scale. The footnote states the scale as six items with a possible mean range of 6 to 24, and the printed means lie within that range.

Alternative three: the percentages were computed on a different denominator. This is the same as the definitional difference described above, and it does not affect any printed claim.

The text sentence on the ranking question gives n = 95, which is not the same group as the n = 96 for FRI collaboration in Table 2. The two are different measures from different instruments, and no comparison between them is made in the text.

## Limitations & Scope of Verdict

This verdict covers three deterministic checks on printed means and one definitional column. The paper reports student perceptions, and the underlying responses were not retrieved, so no percentage in the feedback sections can be recomputed without a printed sample size. The supplemental appendices and Figure 1 were not retrieved. The examination inventory lists those items as untested.

The overall verdict is REPRODUCED_CLEAN. It rests on three substantive GRIM checks at two decimals, each run with its printed sample size and each arithmetically possible. The percentage-of-range column and the untested percentages are listed as unsealed observations and do not change the verdict, because the verdict requires at least two substantive verified checks and three were sealed. No finding is recorded, and no headline claim is contradicted by the arithmetic checked here.
