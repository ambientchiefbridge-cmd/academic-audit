# Audit Report: The Effect of Creating Digital Storytelling on Secondary School Students' Academic Achievement, Self Efficacy Perceptions and Attitudes toward Physics

- Work ID: `educ-ej1126693`
- Track: `education-policy`
- Journal: International Journal of Research in Education and Science, 3(1), 2017
- Authors: Nihat Kotluk, Serhat Kocakaya

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF of the article (source `pdf_educ-ej1126693`, kind `oa_pdf`, 11 pages). Its title and author names on the first pages match the cached work record. No DOI or PMCID is printed in the source. The full text was read from the PDF text layer. The PDF pages were not rendered as images, so table layouts were reconstructed from the text layer and checked against their own row sums and rank totals.

The study is a six-week quasi-experiment in two physics classes taught by the same teacher, with 64 tenth-grade students: 32 in the experimental group that created digital stories and 32 in the comparison group. Outcomes are the Modern Physics Achievement Test (MPAT), the Physics Attitude Scale (PAS) and the Physics Self-Efficacy Perception Scale (PSS). Analyses are Mann-Whitney U tests for pretest, posttest and gain scores, and Wilcoxon signed-rank tests within groups. Item-level data are not printed. No supplementary file was retrieved for this audit.

## Audited Claims & Verbatim Quotes

Table 6 reports the gain-score Mann-Whitney comparison. Its attitude row reads: "Attitude Experiment Control 32 32 42.02 22.98 1344.0 735.5 207.5 .000*". The experimental rank sum is printed as 1344.0 and the control rank sum as 735.5.

Table 4 reports the Wilcoxon tests within each group. The experimental row for self-efficacy reads "Self Efficacy 15 17 0 14.57 18.21 - 218.5 309.5 - 0.852 0.394", and the attitude row reads "Attitude 11 20 1 17.09 15.40 - 188.0 308.0 - 1.177 0.239". The control self-efficacy row reads "Self Efficacy 22 9 1 16.64 14.44 - 366.0 130.0 - 2.316 0.021*".

The Methods state: "For the analysis of data, obtained from MPAT, PAS and PSS, Mann-Withney U and Wilcoxon Signed Rank Tests have been used." The significance level is stated as 0.05.

## Deterministic Forensic Verification

Three kernel rows were run. Each is an nhst row that recomputes a two-sided p value from a printed Wilcoxon z statistic. All three reproduce at three decimals, and no row was sealed as a finding. Counted from the bundle after the final seal: 3 rows run, 3 passed, 0 sealed as findings. The rank-sum cell described in the next paragraph was not sealed, because no kernel mode accepts a derived rank-sum total as a binding.

The rank arithmetic was checked for every row of Tables 3, 5 and 6. For each group pair, the two rank sums add to 2080, which equals 64 x 65 / 2, the total of all ranks for 64 students. The printed mean ranks equal sum divided by 32 for every row except one. The exception is the Table 6 attitude experimental row, where 1344.0 / 32 = 42.00 but 42.02 is printed. The printed smaller U value in that row, 207.5, equals the control rank sum minus 528 (= 32 x 33 / 2), as every other printed U does. The experimental U is not printed; it would be 816.5 if the experimental rank sum is 1344.5, and 816.0 if it is 1344.0.

Table 4 row counts sum to 32 in each group, and rank sums in each row sum to 528 or 496, the totals for 32 pairs and for 31 nonzero pairs, respectively. Those rows are consistent.

The Mann-Whitney p values were recomputed with the untied normal approximation. Seven of nine reproduce at three decimals. Table 3 self-efficacy gives .398 against printed .396. Table 5 achievement gives .043 against printed .040. Both differences lie on the side a tie correction would move them. Those two p values were left unsealed because the tie pattern is not printed.

The Table 4 z values were compared with their untied values. The untied values are -0.851, -1.176 and -2.312 for the three rows that passed. Those are within the same rounding band as the printed z values and the printed p values match their printed z values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the unsealed rank-sum cell, the experimental total rank of 1344.0 implies that the two totals sum to 2079.5 (derived). The required total is 2080 (derived). Setting the experimental total to 1344.5 closes the sum exactly, gives mean rank 42.02 as printed, and gives U = 816.5, with control U = 207.5 as printed. The counterfactual is therefore a single printed digit, 0 in place of 5. No other printed value changes. This is a reading of the printed values, not a sealed result.

For the Table 5 achievement p, the untied normal approximation gives 0.0426 (derived). A two-sided p of .040 requires a standard deviation between 73.34 and 73.71, against 74.48 untied. That needs a tie correction of about 5,400 to 7,900 in sum(t^3 - t) for 64 scores. Such a correction is plausible for 22-item scores but cannot be checked without the raw data, so the row is not scored.

The headline result is a significant achievement gain in the experimental group, and that result does not depend on the unsealed cell. Table 6 achievement has p printed as .000 with a mean rank of 42.72 against 22.28, and its rank sums match.

## Falsification Checks & Alternative Explanations

For the rank-sum cell, a tie-based explanation was ruled out, because tied ranks do not change the sum of all ranks. Rounding was ruled out, because rank sums are printed as exact half-units. An alternative sample size was checked: every other row uses 32 and 32, and the text gives 32 per group. A different total was checked: the rank sums of 64 observations must total 2080 when every observation has a rank, and the paper reports 64 students with no missing ranks. 

For the Wilcoxon rows, the tests are stated in the Methods, and the printed p values are consistent with their printed z values at three decimals. The z values were compared with a tie-free recomputation only for direction; the tie correction cannot be determined, so no z value was scored as a mismatch.

For the Mann-Whitney p values, the test is stated in the Methods, but the tie correction is not. Both unreproduced values are in the direction a tie correction moves them, so the unstated correction is a sufficient explanation and those rows are unsealed.

Effect sizes, reliabilities and the MPAT content are not testable with the printed information. Alpha values for the three instruments require item-level data, which are not printed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN because the three sealed checks reproduce and the rank-sum cell cannot be bound. The verdict covers the tables and text of the PDF text layer. Table layouts were reconstructed from that text layer and checked arithmetically, not by visual inspection of rendered pages. Raw scores, item data and the supplementary material were not available. The unsealed discrepancy is a single rank-sum cell in Table 6, and the sum mismatch is confined to that cell. It does not affect the significance conclusions for the experimental gain, which the other printed values support.

The audit says nothing about the validity of the instruments, the comparability of the two classes before the study, or the choice of analysis. The pretest difference in achievement (Table 3, U = 238.5) is printed and consistent with the text, and it is noted here only as context for the gain comparison.
