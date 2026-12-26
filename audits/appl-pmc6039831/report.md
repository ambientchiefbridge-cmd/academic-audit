# Audit Report: Impact of 2017 ACC/AHA guidelines on prevalence of hypertension and eligibility for antihypertensive treatment in United States and China

- Work ID: `appl-pmc6039831`
- Track: `applied-econ`
- DOI: `10.1136/bmj.k2357`
- PMCID: `PMC6039831`
- Journal: BMJ (Clinical research ed.), 2018

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6039831, cached with the bundle. The study uses the 2013-14 and 2015-16 cycles of the US National Health and Nutrition Examination Survey and the 2011-12 baseline of the China Health and Retirement Longitudinal Study. It restricts both populations to adults aged 45 to 75 years and compares the 2014 JNC-8 hypertension and treatment criteria with the 2017 ACC/AHA criteria. The paper prints two tables. Table 1 covers the US and Table 2 covers China. Each cell gives a survey-weighted percentage or a weighted count in millions, with a 95% confidence interval. The printed tables carry no unweighted counts. The Abstract, Results and Discussion restate many of the same values in text.

## Audited Claims & Verbatim Quotes

The audit covers every printed estimate and confidence interval in Tables 1 and 2 (158 estimate-interval pairs), and the Abstract and Results values that restate table entries. One discrepancy was sealed as a finding. In the China prevalence paragraph, the JNC-8 prevalence of 38.0% is given with a 95% interval of 36.1% to 39.9% in one sentence. In the next sentence, the same estimate is given as 36.1% to 48.9%. The upper limit 48.9 is the upper limit of the relative-increase interval printed in the same paragraph (45.1%, 41.3% to 48.9%). The quoted sentences are the two places in the Results where this prevalence is restated with an interval.

Seven matched comparisons between text and tables were sealed. Six agree within rounding: the US hypertension count of 55.3 million, the China hypertension count of 184.2 million, the US additional intensification count of 13.9 million, the China additional intensification count of 30 million, the US treated share of 82.7%, and the China share of men among JNC-8 hypertensives, 46.3%.

## Deterministic Forensic Verification

Seven claim-consistency checks were sealed. Each compares two printed values for the same quantity under the same endpoint, time, arm, population, adjustment, scale and unit, using the half-unit tolerance of the matched mode. Six pass. One fails, the China prevalence interval described above. The contain-only pass over the 158 printed estimate-interval pairs in both tables found no estimate outside its own interval. That containment result is recorded but was not counted as substantive.

Several values were recomputed by hand and are not sealed, because no kernel mode computes them. The US relative increase of 26.8% reproduces as 14.8 / 55.3 = 26.76%. The China relative increase of 45.1% does not reproduce from the printed counts. The printed counts give 82.7 / 184.2 = 44.9%, and the rounding bounds of both counts (82.65 to 82.75 and 184.15 to 184.25) keep the result between 44.86% and 44.94%, so 45.1% lies outside them. The paper does not state a different denominator or an unrounded basis. This row is listed as unsealed because no kernel mode computes a relative increase, and an unstated basis could explain it.

The US treated share of 65.3% reproduces within bounds: 0.827 x 55.3 / 70.1 gives 65.2%, and the rounding bounds allow 65.1% to 65.4%. The China treated share of 32.3% reproduces: 0.468 x 184.2 / 266.9 = 32.3%. The paper's own partitions hold within rounding. For China, 86.2 treated plus 74.5 candidates plus 23.4 lifestyle-only gives 184.1, against the printed 184.2. For the ACC/AHA group, 86.2 plus 129.8 plus 51.0 gives 267.0, against the printed 266.9. The US partition gives 45.8 plus 15.6 plus 8.7 equals 70.1.

The sex and ethnicity splits sum to 100 within rounding in every column. These are survey-weighted percentages with no printed counts, so no conservation test applies. The mean-age and comorbidity values quoted in the US Results (60 v 56 years; 14.1% v 9.9% black; 26.7% v 9.6% diabetes; 11.3% v 4.3% chronic kidney disease; 15.9% v 3.7% atherosclerotic disease) match Table 1 by hand. They were not sealed as matched checks, because the text compares column values across two groups and the tables print weighted estimates without a count.

No nhst, regression or contingency check applies, because the tables print no test statistics and no unweighted counts. Precheck reports no leads on count and percentage pairs, on text against table estimates, or on estimates outside their intervals. Precheck reports no tables with recomputable counts beyond the weighted estimates above.

## Counterfactual Mechanism & Sensitivity Analysis

![Sealed interval mismatch](diagrams/mechanism.svg)

The sealed finding is a mismatch between two printed intervals for one prevalence. If the first sentence's upper limit of 39.9 is correct, the second sentence's upper limit is 9.0 points too high. If the second sentence's upper limit of 48.9 is correct, the first sentence's is 9.0 points too low. The printed lower limit of 36.1 and the estimate of 38.0 agree in both sentences, so only one number is affected. Both sentences are in the Results. The Abstract does not print the prevalence interval, so the Abstract is not affected. The interval width changes from 3.8 points to 12.8 points under the second sentence. The sealed finding does not change the reported estimates, counts or treatment shares. The Abstract figures compared in this audit are not altered by it.

The relative-increase interval printed in the same paragraph ends at 48.9. The paper's relative increase of 45.1% is also not reproduced by the printed counts, which give 44.9%. These two observations are noted together because the upper limit 48.9 appears in both places. Only the prevalence-interval mismatch is sealed. The relative-increase value is listed as unsealed.

Two statements in the text also differ from other parts of the paper and carry no kernel check. The Results say the Chinese adults newly recommended for treatment "more frequently were women", while Table 2 prints a lower share of women in that group (42.2% against 53.6%). The limitations paragraph dates the China data to 2010-11, while the Methods and Table 2 give 2011-12.

## Falsification Checks & Alternative Explanations

For the sealed finding, the two sentences were compared for the same endpoint, time, population, arm and adjustment. The alternative that the sentence with 48.9 describes a different quantity was tested. The 48.9 value is the upper limit of the relative increase, which is a different quantity. However, the sentence containing 48.9 gives the prevalence 38.0% with the lower limit 36.1, and those values belong to the prevalence, not to the relative increase. The alternative that the paper states a different interval method for the second sentence was tested against the Methods. The Methods state only that survey analyses with patient-level weights were used. They do not state a different interval for one sentence, so no benign alternative clears the finding.

For each of the six passing comparisons, the Methods weighting statement was recorded as the basis for treating the printed estimates as weighted national values. No passing comparison relies on an unweighted count.

## Limitations & Scope of Verdict

The verdict covers the printed values in Tables 1 and 2 and the restated Abstract and Results values. The supplementary figures A to C, which the paper cites for subgroup and treatment-pattern results, were not retrieved, so the subgroup claims were not checked. Crude and weighted counts behind the survey estimates are not printed. Relative increases, treated shares and partitions were recomputed by hand from printed values only, and the rounding bounds were used where the result depends on two printed values. The statement that 3.7 million patients equal 1.3% of overall patients in the Limitations cannot be tested, because the denominator 'overall patients' is not printed. Using the printed China total of 266.9 million gives 1.4%, which rounds differently. The paper does not state a denominator for the 1.3% figure, so it is listed as unsealed. Two further values were listed as unsealed for the same reason: the China relative increase of 45.1% and the 3.7 million share. The verdict is FINDING_CONFIRMED on one sealed claim-consistency mismatch, which does not affect the headline estimates.
