# Audit Report: Substance Use Disorder in Early Midlife: A National Prospective Study on Health and Well-Being Correlates and Long-Term Predictors.

- Work ID: `appl-pmc4881872`
- Track: `applied-econ`
- DOI: `10.4137/sart.s31437`
- PMCID: `PMC4881872`
- Journal: Substance abuse : research and treatment

## Target Work & Canonical Source Anchors

The paper reports a prospective analysis of Monitoring the Future respondents. High school seniors from the classes of 1977 to 1997 were followed to age 35, and the Sample section states 25,536 eligible cases. The Table 1 note and the Table 2 and Table 3 notes each print "Unweighted N = 25,536". The Methods state that the follow-up sample is weighted for differential selection and attrition.

The canonical source is the PMC JATS XML, `pmc_pmc4881872` (SHA-256 `242fd52ebceaae40075a514c6c7f4c0452f8bb047e0429f151171154d881b882`). The editorial metadata give received 2015-10-28, accepted 2016-03-21 and published 2016-05-25. The publisher PDF was not retrieved, so table values were taken from the XML only. Precheck found no retraction, expression of concern or public scrutiny for this article.

## Audited Claims & Verbatim Quotes

Claim 1, Sample section: "The sample was 47.8% male, 75.0% White, 12.3% Black, 6.8% Hispanic, and 4.9% other race/ethnicity". Table 1, overall percent column, prints other race/ethnicity as 5.9%. The other printed values in this sentence (47.8, 75.0, 12.3, 6.8, 68.0 married, 45.2 bachelor's or higher) match Table 1.

Claim 2, Tables 2 and 3: relative risk ratios with 95% intervals, for example "Male 1.693(1.520, 1.887) *** 2.008(1.882, 2.142) ***" (Table 2) and "Religiosity 0.284(0.255, 0.317) ***" (Table 2). Each interval is printed beside its ratio, and the table notes state the reference groups.

Claim 3, Methods: "the follow-up sample is weighted to adjust for the differential probability of selection and for attrition." This statement determines whether the Table 1 percentages can be treated as unweighted.

## Deterministic Forensic Verification

Ratio intervals. I recomputed the geometric midpoint of every printed interval in Tables 2 and 3 and tested it against the printed ratio, allowing half a unit of the third decimal on each printed value. Of 189 ratio-interval values, 0 fell outside rounding. Four rows were sealed as REPRODUCED_CLEAN checks: Table 2 male (computed midpoint 1.6936, printed 1.693), Table 2 any 2-week binge drinking (3.1212, printed 3.121), Table 2 religiosity (0.2843, printed 0.284) and Table 3 financial independence (0.5286, printed 0.529). Rows run: 189. Rows sealed: 4, all passing.

Text against table. The Sample section prints 4.9% for other race/ethnicity and Table 1 prints 5.9%. Both describe the same analytic sample with no adjustment. The difference is 1.0 point against a combined half-unit tolerance of 0.1. The claim was sealed as CLAIM_CONSISTENCY_MISMATCH (chk-1), tier 2, with headline impact stated in proof.json. Rows run: 1. Rows sealed: 1, failing.

Abstract against Table 1. The abstract prints a past five-year AUD prevalence of 28.0% and a CUD prevalence of 6.1%. The Table 1 Overall row prints 28.0 in the AUD column and 6.1 in the CUD column. Both pairs match exactly (matched claim checks chk-6 and chk-7). Rows run: 2. Rows sealed: 2, both passing.

Sealed total. There are nine checks: three failing (chk-1, chk-8 and chk-9), four passing ratio checks (chk-2 to chk-5) and two passing abstract checks (chk-6 and chk-7). The four ratio checks test symmetry only, which does not depend on the interval level. Verdict: FINDING_CONFIRMED.

Table 1 sums. Within each block the printed percentages sum to 100.0, except the NDD race/ethnicity column, which sums to 100.1 from four rounded values. That is inside rounding, and Table 1 prints no counts, so no denominator reconciliation was run.

Table 1 weighted means. I computed the status-weighted value of each overall percentage from the status shares (11.4, 60.6, 28.0). Male gives 48.1 against a printed 47.8, and other race/ethnicity gives 5.73 against a printed 5.9. These were not sealed. The Methods state that the follow-up sample is weighted, so the table percentages are not known to be unweighted, and a weighted-mean check is not deterministic here.

Footnoted p-values. Both table notes state that the intervals are 95% intervals, and the Methods say the same. Five coefficients have intervals that exclude 1.0 while a footnote prints a p-value of 0.052 or higher. I recomputed the Wald p-value from each printed interval, once at the printed 95% level and once at 90%.

| Row | Ratio (interval) | Printed p | Implied p, 95% | Implied p, 90% |
| --- | --- | --- | --- | --- |
| Parent, AUD vs abstainers | 0.870 (0.765, 0.989) | 0.08 | 0.034 | 0.074 |
| Standard of living, AUD vs abstainers | 1.054 (1.001, 1.110) | 0.09 | 0.046 | 0.094 |
| Lower grades, CUD vs abstainers | 0.850 (0.741, 0.976) | 0.052 | 0.021 | 0.052 |
| Employed, CUD vs NDU | 0.798 (0.659, 0.966) | 0.052 | 0.021 | 0.052 |
| Married, CUD vs NDU | 0.792 (0.634, 0.988) | 0.083 | 0.039 | 0.084 |

The kernel's interval and p-value check fails for parent (chk-8) and married (chk-9). Both are sealed as RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, tier 2. The other three rows show the same pattern but lie inside the kernel's 0.02 margin above 0.05, so they are listed here and not sealed.

Significance markers. As a supporting inspection, I compared the stars on the other 184 coefficients with the p-value range implied by each interval after rounding. At the 95% level 28 rows disagree with their stars, including unstarred rows whose intervals exclude 1.0. At the 90% level only 3 disagree. This is not sealed because the stars are ranges, not printed p-values.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The interval findings have one simple reading: the printed bounds are 90% intervals carrying a 95% label. All five footnoted p-values reproduce within rounding at 90%, and none does at 95%. If that reading is right, true 95% intervals would be about 19% wider on the log scale (1.960 / 1.645). The paper does not state this, so it is an inference from the printed values.

The mechanism for the race/ethnicity finding is arithmetic. Table 1's other race/ethnicity value of 5.9 makes the four overall categories sum to 100.0 (75.0 + 12.3 + 6.8 + 5.9). The text value of 4.9 makes the same categories sum to 99.0. Solving for the missing share from the three other printed categories gives 100.0 - 75.0 - 12.3 - 6.8 = 5.9, which matches the table. The sum argument is supplementary: the sealed check compares the two printed values directly and does not depend on the categories making up the whole.

Sensitivity: the matched-claim tolerance is the sum of two half-units, 0.05 + 0.05 = 0.1 point. The gap of 1.0 point is ten times that tolerance. A reported value of 5.0 or 5.8 would still fall outside the tolerance for the text value of 4.9, so the mismatch does not depend on the exact rounding of either figure.

## Falsification Checks & Alternative Explanations

Different weighting. The Methods say the follow-up sample is weighted. If the text percentages used one weighting and Table 1 used another, the gap could be explained, but neither location states that. The Sample section and the Table 1 note both refer to the same 25,536 cases, so no separate sample is named. This alternative is recorded as not ruled out by the paper.

Different denominator. A denominator other than 25,536 would change the percentages, but the paper states no other denominator for this sentence.

Interval and p-value disagreement. The footnotes acknowledge that the intervals exclude 1.0 while the p-values exceed 0.05, but give no reason. Rounding cannot close the gap: the parent row implies a p between 0.032 and 0.035 at the 95% level. A different test, such as a likelihood-ratio test, could give a different p-value, but it would not be expected to match the 90% Wald value in all five rows. The survey weighting changes the standard error behind both numbers, not the relation between them. The 189 intervals pass the log-scale midpoint test, so an asymmetric interval method is not indicated.

Table 1 weighted means. The status-weighted gaps (male 48.1 against 47.8; other race/ethnicity 5.73 against 5.9) are not sealed because the paper states that 3.5% of respondents lack an AUD status. Those respondents can be in the overall column but not in the three status columns, and Table 1 prints no counts to separate them.

Prevalence figures in the Introduction, such as the 89.2% annual alcohol use prevalence, come from an external national report and are not recomputable from this paper. They were not checked.

## Limitations & Scope of Verdict

The verdict covers the full-text JATS XML only. The publisher PDF was not retrieved, so table layout and any footnote symbols were read from the XML. The ratio checks test only symmetry on the log scale within rounding; they do not re-estimate the models or test the significance stars. Standard errors are not printed, so implied p-values come from the interval widths. The retention rate of 54% and the attrition analysis cited in the text rely on data not printed in the paper and were not checked. The findings are one sample-composition percentage and the level of the printed regression intervals. They do not change the ratios or the significance markers, which follow the printed p-values.
