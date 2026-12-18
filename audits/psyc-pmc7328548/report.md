# Audit Report: Incremental validity of coronaphobia: Coronavirus anxiety explains depression, generalized anxiety, and death anxiety.

- Work ID: `psyc-pmc7328548`
- Track: `psych-behavior`
- DOI: `10.1016/j.janxdis.2020.102268`
- PMCID: `PMC7328548`
- Journal: Journal of anxiety disorders

## Target Work & Canonical Source Anchors

- `pmc_pmc7328548` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7328548&retmode=xml` (SHA-256: `7fa7cbfd01d82d2ecace153ab0dc281d1413506cc27c09e1452bddc048940ec2`)

The target is an online survey article published in 2020 by Lee, Jobe, Mathis and Gibbons. The printed sample is 453 adult MTurk workers in the United States who completed the survey on April 15, 2020. The printed composition is 215 women, 237 men and 1 participant of another gender. These counts sum to 453, which matches the printed total. The paper runs three hierarchical multiple regressions with depression, generalized anxiety and death anxiety as outcomes. Each has four steps: sociodemographics, COVID-19 factors, vulnerability factors (neuroticism, health anxiety, reassurance-seeking), and coronaphobia. The analysed text is the PMC JATS XML cached by the precheck. The paper has two tables. Table 1 lists the five reassurance-seeking items and prints no statistics. Table 2 prints final-step standardized coefficients, final-step R-squared, change in R-squared and the significance of the F change. The paper has no figures and no supplement. Precheck found no retraction, correction, expression of concern or public scrutiny notice, and no registered trial identifier.

## Audited Claims & Verbatim Quotes

The central claim is stated in the text as: "These results support the incremental validity of coronaphobia in explaining 6 % more variance in depression symptoms above sociodemographics, COVID-19 factors, and vulnerability factors." The same claim is made for generalized anxiety ("explaining 6% more variance") and, more modestly, for death anxiety ("explaining 1% more variance"). The audit checked the printed F statistics that carry each step, the printed R-squared values, the R-squared changes printed in Table 2 (.06, .06 and .01), and the significance markings of the F change in Table 2.

The printed F statistics are quoted from the source with the verified locators stored in `proof.json`. Examples are "R 2 = .04, F (4, 448) = 4.91, p < .01" for depression step 1 and "R 2 = .18, F (9, 443) = 10.94, p < .001" for death anxiety step 3. The methods sentence used as the falsification anchor reads: "Three separate hierarchical multiple regression analyses were performed based on Hunsley and Meyer's (2003) incremental validity approach."

## Deterministic Forensic Verification

Rows run: 12 nhst checks, one per printed F statistic in the three regressions. Rows sealed: 12. Each check recomputes the two-tailed p-value of an F statistic from its printed numerator and denominator degrees of freedom. The denominator df equal 453 minus the number of predictors minus 1 in each step, which agrees with the printed N of 453. All 12 checks match the printed p at the printed precision.

Recomputed p-values, computed with the F distribution in scipy (printed values, derived p-values):

- Depression step 1, F(4, 448) = 4.91, printed p < .01, recomputed p = .00070, consistent.
- Depression step 2, F(6, 446) = 5.77, printed p < .001, recomputed p = 8.4e-06, consistent.
- Depression step 3, F(9, 443) = 59.33, printed p < .001, recomputed p = 1.5e-70, consistent.
- Depression step 4, F(10, 442) = 69.34, printed p < .001, recomputed p = 4.1e-84, consistent.
- Generalized anxiety step 1, F(4, 448) = 1.76, printed p = .14, recomputed p = .1358, consistent.
- Generalized anxiety step 2, F(6, 446) = 4.74, printed p < .001, recomputed p = 1.1e-04, consistent.
- Generalized anxiety step 3, F(9, 443) = 53.99, printed p < .001, recomputed p = 9.0e-66, consistent.
- Generalized anxiety step 4, F(10, 442) = 60.52, printed p < .001, recomputed p = 1.9e-76, consistent.
- Death anxiety step 1, F(4, 448) = 1.46, printed p = .21, recomputed p = .2134, consistent.
- Death anxiety step 2, F(6, 446) = 1.85, printed p = .09, recomputed p = .0880, consistent.
- Death anxiety step 3, F(9, 443) = 10.94, printed p < .001, recomputed p = 2.0e-15, consistent.
- Death anxiety step 4, F(10, 442) = 10.31, printed p < .001, recomputed p = 1.1e-15, consistent.

Derived check, not counted as a kernel row: each printed F was recomputed from the printed R-squared, using F = (R2/k) / ((1 - R2)/df2) and a plus or minus .005 interval for the two-decimal R-squared. Every printed F falls inside the interval. Examples: depression step 1 gives F = 4.67 from R2 = .04, with interval [4.06, 5.28] containing 4.91. Death anxiety step 3 gives F = 10.80 from R2 = .18, with interval [10.44, 11.17] containing 10.94. The R-squared changes printed in Table 2 (.06, .06, .01) equal the differences between the final and step-3 R-squared values in the text.

Derived F change for the coronaphobia step, computed as (change in R2 / 1) / ((1 - final R2) / 442): depression gives F(1, 442) = 68.0, p = 1.9e-15; generalized anxiety gives F(1, 442) = 63.1, p = 1.6e-14; death anxiety gives F(1, 442) = 5.46, p = .020. The Table 2 markings p < .001, p < .001 and p < .05 agree with these central values. The death anxiety marking depends on rounding. If the two-decimal R-squared values are both allowed to vary by .005, the F change for death anxiety ranges from about 0 to 11, and the p-value crosses .05 at a change in R2 of about .0071. The printed values alone therefore do not fix that marking.

Printed percentages were checked against integer counts out of 453 (derived, not counted). Each reproduces at one count: 45.3% = 205, 47.0% = 213, 15.2% = 69, 28.7% = 130, 26.3% = 119, 18.8% = 85, 70.0% = 317, 72.0% = 326, 89.6% = 406 and 68.7% = 311.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram lays out the four nested models and the printed R-squared values in each step. The paper's mechanism is the increment that coronaphobia adds to the vulnerability block. In the printed values this increment is .06 for depression, .06 for generalized anxiety and .01 for death anxiety. Those increments are the only counterfactual quantities in the paper that can be recomputed from printed numbers, and they are derived here by subtraction.

Sensitivity to rounding: a two-decimal R-squared can be off by up to .005 in either direction. Under that bound the step-4 F statistics stay inside the intervals listed above. The F change for death anxiety is the one quantity whose significance marking is rounding-sensitive, as described in the previous section. No counterfactual value is asserted here beyond these bounds.

## Falsification Checks & Alternative Explanations

Rows run: 12 kernel nhst rows and 12 derived F-from-R-squared rows, plus 3 derived F-change rows and 10 derived percentage rows. Rows sealed: 12 (kernel only). Rows missed: none among the kernel rows.

Rows that sit near a threshold: death anxiety step 2 has printed p = .09 with recomputed p = .0880, which is about .003 above the .085 rounding edge. Generalized anxiety step 1 (p = .14, recomputed .1358) and death anxiety step 1 (p = .21, recomputed .2134) are not significant at .05. The generalized anxiety age coefficient at step 2 (beta = -.09, p = .06) cannot be recomputed because no standard error or t value is printed. The death anxiety F change sits at the .05 boundary under rounding, as stated above.

Alternative explanations considered. The printed p-values reproduce with N = 453 and the df pattern of the paper's regressions, so no alternative denominator is needed to explain them. Listwise deletion of cases would change the denominator df, and the paper does not state any deletion. Testing other N values was not done, and no finding depends on it.

Discrepancies seen but not counted, and kept out of the checks: (a) Table 2 prints final-step coefficients only, so step-level coefficients in the text, such as COVID-19 infection beta = .14 at depression step 2, cannot be compared with a table. (b) Table 2 prints the significance of the F change but not its value. (c) The text reports zero-order correlations (for example r = .81 between coronaphobia and reassurance-seeking), but no correlation matrix is printed, so positive semidefiniteness cannot be tested. (d) The text describes the two-item depression and generalized anxiety scales as rated from 1 (not at all) to 4 (nearly every day). I am not certain whether this anchor is the scale the authors used, and it is recorded as unsure rather than as a finding.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of the 12 printed F statistics and the derived consistency with the printed R-squared values, R-squared changes, and percentages. It does not assess the design, sampling through MTurk, the measurement validity of the coronaphobia scale, the choice of predictors, or whether the conclusions about incremental validity follow from the models. Standardized step-level coefficients and standard errors are not printed, so the coefficient-level results at each step were not tested. No data deposit was identified in the JATS metadata, so the raw data were not available to check.

Printed values were taken from the JATS text and Table 2. Derived values were computed with arithmetic and the F distribution in scipy, as described above. No values were read off figure images, because the paper has no figures.

The verdict is REPRODUCED_CLEAN, based on 12 substantive nhst checks. It is not a statement that the paper is free of all issues, only that the statistics it prints for these tests reproduce.
