# Audit Report: Testing the Effectiveness of Interdisciplinary Curriculum-Based Multicultural Education on Tolerance and Critical Thinking Skill

- Work ID: `educ-ej1246854`
- Track: `education-policy`
- Journal: International Journal of Educational Methodology (2020)

## Target Work & Canonical Source Anchors

The source is the open-access PDF of the article, read as extracted text (pages 1 to 13). Its title and authors match the cached work record. The study is a single-group pre-posttest design with 30 fourth-grade students in one primary school. It administered a tolerance attitude scale (four subscales, 21 items), a critical-thinking story test scored on a six-dimension rubric, and a tolerance-value story test scored on a three-dimension rubric. Each measure was analysed with a dependent-samples t-test and a reported effect size (Tables 2 to 4). The PDF's tables were read as running text, so table cells were matched by their order in the extracted text.

## Audited Claims & Verbatim Quotes

Two claims were sealed. The first is the posttest mean of the critical-thinking rubric, printed in Table 2 as "Posttest 30 14.54 1.98". The rubric description reads "Critical thinking skill consists of six dimensions and is prepared in three levels." The sample description reads "The research has been carried out with 30 fourth-grade students".

The second is the "being understanding" posttest row of Table 4, printed as "Posttest 30 2.99 .01". The scale is described as "being a 3-Likert type" and "a 21-item scale", with four sub-dimensions.

The other printed statistics were checked but not sealed: the t-tests and p values in Tables 2 to 4, the effect sizes in Tables 2 to 4, the tolerance rubric means in Table 3, the total-scale means in Table 4, and the text values that repeat them.

## Deterministic Forensic Verification

Every mean was tested as a GRIM-type value: a reported mean is possible only if some whole-number total over N students rounds to it. Each printed p was recomputed as a two-tailed p at df = 29 (N - 1 for a dependent-samples test with N = 30). Each printed d was compared with t / sqrt(30), which equals the mean difference divided by the standard deviation of the differences for a dependent-samples design.

Means: the printed pretest and posttest means of Table 2 (8.57 and 14.54), Table 3 (3.57 and 7.93) and the Table 4 total scale (2.76 and 2.89, over 21 items) were tested. Five of the six are attainable at N = 30 (rounding to the printed two decimals). The posttest mean 14.54 of Table 2 is not attainable: 436/30 = 14.533 prints 14.53 and 437/30 = 14.567 prints 14.57. This check is sealed.

Means with SDs: the "being understanding" posttest (2.99, SD .01, N = 30) was tested against every possible distribution of item averages on a 1 to 3 scale. None fits, for any item count from 1 to 21 and for either SD definition. At 21 items the smallest possible SD is .0162, which prints .02. This check is sealed with 21 items, the printed size of the whole scale, because the subscale's own count is not printed. The same test passes for the Table 2 pretest, both Table 3 rows and both Table 4 total rows. The other Table 4 subscale rows depend on item counts that the paper does not print and were not sealed.

t-tests and p values: the five Table 4 rows and the Table 2 and 3 rows were recomputed. All seven printed p values reproduce at df 29 to the printed digits. The seven printed t statistics are the values quoted in the text.

Effect sizes: the printed d values for Table 2 (4.05), Table 4 (1.79, 0.63, 0.69, 1.42, 1.05) equal t/sqrt(30) to the printed digits. The printed d for Table 3 (7.82) does not: t/sqrt(30) = 7.76 (the pooled-SD formula the paper states gives 7.24). The effect-size check is not sealed, because no kernel mode derives d from t and N or from two means and SDs. The paper describes d as the mean difference divided by the pooled SD; that formula reproduces none of the seven printed values, while t/sqrt(30) reproduces six.

Counts (tallied from the checks above): 6 printed means (5 attainable, 1 sealed), 7 p values (7 reproduce), 7 printed d values (6 equal t/sqrt(30) to the printed digits, 1 does not, not sealed), 2 total-scale weighted-mean checks (not sealed; see below), and text repeats of 7 t values, 6 means and 7 d values (each matches its table value). Rows sealed: 2. Rows run: 6 means, 6 mean-and-SD pairs (5 possible, 1 sealed), 7 p values, 7 d values and 2 weighted-mean totals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed mean, the two attainable neighbours of 14.54 at N = 30 are 14.53 and 14.57. A smaller N would also make 14.54 attainable (N = 28 gives 407/28 = 14.536, and the pretest 8.57 is also attainable at 28). The printed d values rule out N = 28 for the t-tests: t/sqrt(30) reproduces the printed d for Table 2 (4.05), whereas t/sqrt(28) would give 4.19. Half-point item scores do not rescue the posttest mean either: the attainable values are 14.53 (872/60) and 14.55 (873/60).

For the "being understanding" row, a mean that prints 2.99 needs a total shortfall of at least 0.15 points from the maximum of 3 across the 30 students. With at most 18 items in the subscale, one student's shortfall is at least 1/18, so the smallest possible SD is .0167. An SD printed as .02 or more would be possible; .01 is not.

Effect of the discrepancies on the reported results: the critical-thinking posttest mean changes by at most 0.03 under either neighbouring value, the t statistic and p value (df 29) are unchanged because they are printed separately, and the direction and significance of the gain are unaffected.

## Falsification Checks & Alternative Explanations

For the sealed posttest mean, three benign alternatives were tested. (1) A different denominator: N = 28 reproduces the mean but is excluded by the printed N = 30 in both rows of Table 2 and by the printed d values (see above). Other sample sizes that reproduce both means (28, 35, 37 and larger values) are excluded by the printed N = 30 in every row, and the d identity with sqrt(30) reproduces six of seven printed d values. (2) Half-point item scores: tested, and the attainable values still do not round to 14.54. (3) Item averaging: the reported means (8.57 to 14.54) lie outside the 1 to 3 range of a single item, so the means are sums and averaging does not apply.

For the "being understanding" row, the alternatives tested were: (1) an unprinted item count, excluded because every count from 1 to 21 fails; (2) a population SD in place of a sample SD, which also fails at every count; and (3) unanswered items, which cannot bring the SD under .0166, because a student below 3 is still below it by at least 1/18. A standard error printed in the SD column would be a misprint of that column and not a benign reading.

The unsealed effect size for Table 3 (d = 7.82 against t/sqrt(30) = 7.76) fits neither candidate formula. The paper states a pooled-SD formula, which reproduces no printed d value, while the identity t/sqrt(N) reproduces six of seven. No kernel check can test a d value from these inputs, so the discrepancy is listed here and not sealed.

For the total-scale means, subscale item counts are not printed. Using the four printed subscale means and every split of 21 items into four subscales of at least one item, no split reproduces both the pretest total of 2.76 and the posttest total of 2.89 within rounding. The paper does not state the item count of each subscale, or that the subscales partition the 21 items, so this result is not sealed.

## Limitations & Scope of Verdict

This verdict covers one printed posttest mean and one printed mean-and-SD pair. It does not establish the cause of the gain, the validity of the rubrics, or the reliability coefficients, which are untested. The source is the article PDF read as extracted text; table layout was reconstructed from that text, and supplementary material was not retrieved. The t-tests were checked at df 29, which the paper does not print; the p values reproduce at that df. The reported gains are consistent with the printed statistics; the sealed defects do not change them.
