# Audit Report: Mental health during the COVID-19 pandemic: Effects of stay-at-home policies, social distancing behavior, and social resources

- Work ID: `psyc-pmc7439968`
- Track: `psych-behavior`
- PMCID: `PMC7439968`

## Target Work & Canonical Source Anchors

The target is a cross-sectional and prospective report from an online national sample of US adults. The March 2020 wave ran from March 26 to March 28, 2020 and contained 435 participants, of whom 118 also had February 2020 symptom data. The canonical source is the PMC JATS full text, cached as `PMC7439968_fullText.xml` and read directly. No registry record is attached to this paper (precheck count of trial identifiers is zero). The precheck found three tables, one figure, one supplement, and eight nhst-type statistics. No retracted references were found. Citation lookups returned rate-limit responses, which is not a finding.

The paper reports that being under a stay-at-home order was associated with higher depression, GAD symptoms, insomnia and acute stress, and not with intrusive thoughts. It also reports that personal distancing was associated with higher depression, GAD, intrusive thoughts and acute stress, and not with insomnia. In the prospective subsample, depression and GAD rose between late February and late March.

## Audited Claims & Verbatim Quotes

The audited claims are the stay-at-home group comparisons in Table 1, the t tests quoted in the Results text, and the Table 2 correlation matrix. The Table 1 header reads "Stay-at-Home Status a" with sub-columns Yes (n = 283, 65.1%) and No (n = 152, 34.9%). Its footer gives the test form as t(433). The Results text reads, for the prospective depression change: "from 12.60 ( SD = 13.14) to 14.78 ( SD = 12.02), t (117) = 3.12, p = .002, d = 0.29." The GAD sentence reads: "from M = 4.42 ( SD = 5.55) to M = 5.42 ( SD = 5.28), t (117) = 2.99, p = .003, d = 0.28." The gender sentence reads "Women reported more intrusive thoughts ( M = 9.05, SD = 4.48) than men ( M = 7.50, SD = 4.12), t (430) = 3.73, p < .001". The Table 2 row for distancing reads "Personal distancing behavior | .23** | .38** | .02 | .08 | .23** | −.03 | .06".

The Table 3 coefficient rows, including "Stay-at-home status | 1.17 | .58 | .09*" for insomnia, were read as printed. Table 3 prints unstandardised b, SE and beta with significance markers only.

## Deterministic Forensic Verification

Twenty checks were sealed and all twenty reproduce. Eight are subgroup weighted-mean and pooled-SD conservation checks on the Table 1 overall column, using the Yes (283) and No (152) columns, N = 435. Eight are t-test checks for the Table 1 stay-at-home differences at 433 degrees of freedom. Three are text t-test checks, and one is a positive semi-definiteness check of the eight-by-eight Table 2 matrix.

Conservation results, all from printed values. Overall mean recomputed from arm means: distancing 0.486, printed 0.48, feasible under half-unit rounding; social support 77.804, printed 77.81; network size 13.661, printed 13.67, feasible because the arm means can each move by 0.005 and the feasible range is 13.656 to 13.666; depression 14.895, printed 14.90; GAD 5.663, printed 5.66; intrusive 8.256, printed 8.26; insomnia 7.445, printed 7.44; acute 22.123, printed 22.12. Pooled SDs are computed by the kernel with sample variance and reproduce within rounding for all eight rows.

The t-test results were recomputed from the printed t and 433 degrees of freedom. Two-sided P values, computed here: distancing 0.148 (printed .148), social support 0.181 (printed .180), network 0.865 (printed .869, which lies within the t rounding interval of 0.17), depression 0.024 (printed .025), GAD 0.007 (printed .007), intrusive 0.056 (printed .055), insomnia 0.129 (printed .128), acute 0.003 (printed .003). The depression and intrusive values sit at the edge of rounding. At the t-rounding limits of 2.255 and 2.265, P runs from 0.0240 to 0.0246, so the printed .025 is feasible only at the top of that interval. At 1.915 and 1.925, P runs from 0.0549 to 0.0562, so the printed .055 is feasible. The kernel accepted both.

The three text checks reproduce. For t(117) = 3.12 the printed P of .002 matches a two-sided value of 0.0023. For t(117) = 2.99 the printed P of .003 matches 0.0034. For t(430) = 3.73 the printed P below .001 matches 0.0002. The paired effect sizes in the text, d = 0.29 and d = 0.28, equal t divided by the square root of 118 (0.287 and 0.275), which is consistent with a paired-design d but was not sealed because the d definition is not stated.

Table 2 positive semi-definiteness was tested at two decimals. The matrix was assembled from the printed upper triangle with symmetric fill and unit diagonal, giving an eight-by-eight matrix. The kernel found no infeasibility.

Table 3 was not sealed as a kernel check. The table prints b, SE and beta with markers and gives no P values or confidence intervals, so the regression kernels cannot test a P value. By hand, the stars agree with b divided by SE for the rows examined. Age on depression gives t of -3.75, p below .01 as marked. Stay-at-home on insomnia gives t of 2.02, two-sided p of 0.044, matching the single star. Income on depression gives t of -2.13, p of 0.034, matching the single star. Distancing on insomnia gives t of 0.67, not significant, matching the blank marker. Stay-at-home on depression in the prospective model gives t of 0.88, not significant, matching the blank marker. The prospective block has only depression and GAD columns. Distancing on prospective depression gives t of 3.96, below .01, matching the double star.

The F and adjusted R-squared values in Table 3 were checked by hand. Converting each F to R-squared with its numerator and denominator degrees of freedom, and then computing adjusted R-squared, gives: depression 0.374 (printed 0.37), GAD 0.199 (0.20), intrusive 0.134 (0.13), insomnia 0.137 (0.14), acute 0.214 (0.21), prospective depression 0.714 (0.71), prospective GAD 0.643 (0.64). All seven agree with the printed values to two decimals. Derived values are the recomputed R-squared, P values and effect sizes above. Printed values are the table cells and text numbers used as inputs. No value was read from the figure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No sealed check fails, so no counterfactual value is asserted. The two P values at the edge of rounding were tested at the limits of t rounding. For depression, the printed .025 would have been unreproducible if the printed t had been outside the interval of 2.255 to 2.265; the printed t of 2.26 sits inside it, so the result depends on the rounding of t and is not a defect. For intrusive thoughts, the printed .055 would be unreproducible if t were below 1.915 or at least 1.925; the printed t of 1.92 is inside the interval.

The network-size overall mean is the closest conservation case. Arm means of 13.71 and 13.57 with the stated split give 13.661. The printed 13.67 needs both arm means to sit near the top of their rounding intervals. At the upper corner of the box, the weighted mean is 13.666, so 13.67 is feasible but only at the very edge. A change of 0.005 in either arm mean would have made the printed value unreproducible.

Sensitivity to the sample split was not tested beyond the printed 283 and 152, which sum to the printed 435. The table does not state whether a case with missing data was excluded from the overall column. Sensitivity to missing data is therefore unknown.

## Falsification Checks & Alternative Explanations

Alternative one for the depression and intrusive P values is that the paper used a different test, such as a Welch test, with a different degrees-of-freedom value. The table states t(433), which is consistent with the reported group sizes of 283 and 152, so the Student form with 433 degrees of freedom is the reading that the kernels test. A Welch test would have a different degrees-of-freedom value, and the stated form does not show one.

Alternative two for the network-size overall mean is that the overall column is computed over a different sample, for example one with missing network-size data. The overall column states N = 435 and the stay-at-home split sums to 435, so this alternative is not supported by the printed numbers. It is also not excluded, because the table does not state missing-data handling.

Alternative three for the Table 3 stars is that the markers use a different threshold or a one-tailed test. The footer states that one star marks p below .05 and two stars mark p below .01. The by-hand checks used two-sided tests and agree with the markers, so no defect is indicated.

Alternative four for the prospective text tests is that they were paired tests on a subsample with 117 degrees of freedom, as the text states. The kernel test used that df directly, and the result agrees.

## Limitations & Scope of Verdict

The verdict covers the eight Table 1 conservation rows, the eight Table 1 t tests, three text t tests and the Table 2 positive semi-definiteness check. It does not cover the Table 2 significance markers, the Table 3 coefficient P values (none printed), the F tests (only stars), or the figure. The supplement was not retrieved. The abstract was not extracted as a separate source. The verdict makes no statement about whether the causal or prospective interpretation is justified, because the paper states its design is correlational. The numbers in Table 3 were checked against markers by hand only, not sealed.
