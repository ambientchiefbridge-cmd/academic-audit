# Audit Report: The contribution of maternal characteristics and cesarean delivery to an increasing trend of severe maternal morbidity.

- Work ID: `nutr-pmc6327483`
- Track: `nutrition-epi`
- DOI: `10.1186/s12884-018-2169-3`
- PMCID: `PMC6327483`
- Journal: BMC pregnancy and childbirth

## Target Work & Canonical Source Anchors

- `pmc_pmc6327483` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6327483&retmode=xml` (SHA-256: `d8cfe0d138886c73361a2c862ba2df7a022baa2b111f6127847e2ae25c32cd68`)

The paper (Leonard, Main and Carmichael, 2019) is a population-based cohort of California live births from 2007 to 2014. The Results report 47,973 severe maternal morbidity (SMM) deliveries among 3,556,206 deliveries, a prevalence of 1.35%. Table 1 prints counts and percentages for SMM and non-SMM deliveries. Table 2 prints adjusted odds ratios and population attributable risk percentages (PAF), Table 3 prints per-year odds ratios, and Figures 1 and 2 show prevalences and predictions. The source is the JATS full text only. The supplementary tables (S1 to S3) and Figure S1 are separate files and were not in the cached source. The publication timeline (received 2018-10-16, accepted 2018-12-28, published 2019-01-09) is taken from the cached editorial metadata. The audit covers the printed Table 1 counts and percentages. It does not reproduce the model-based estimates.

## Audited Claims & Verbatim Quotes

The audit anchors on three verbatim passages. The first is the Results count: "Severe maternal morbidity occurred in 47,973 deliveries (1.35%)." The second is the Methods denominator: "The final sample of complete cases included 3,556,206 deliveries with linked records and plausible gestational duration (> 20 weeks)." The third is a Table 1 row, quoted from the flattened table as "Did not complete high school 12,399 (26) 795,985 (23)." The same table layout supplies the SMM counts for maternal race/ethnicity, obstetric history and pre-pregnancy BMI group used in the verified checks.

The Methods also state the outcome definition: "The outcome under study was severe maternal morbidity that occurred during the delivery hospitalization." That sentence is the methods quote attached to each sealed check.

## Deterministic Forensic Verification

Values are labelled as follows. Printed values are the counts and percentages as they appear in the source. Derived values are sums and percentages I computed from the printed counts. No value was read off a figure image.

I ran a count-sum reconciliation on ten Table 1 categorical splits: age, maternal education, race/ethnicity, obstetric history and pre-pregnancy BMI group, each in the SMM column and the non-SMM column. Four splits were sealed as substantive checks, all in the SMM column with main-text denominator 47,973. Each sealed split sums exactly to 47,973 and each printed percentage lies within half a unit of the value I derived:

- Maternal education (4 levels): 12,399 + 12,659 + 11,335 + 11,580 = 47,973. Derived 25.85, 26.39, 23.63 and 24.14 percent against printed 26, 26, 24 and 24.
- Maternal race/ethnicity (6 levels): 12,915 + 12,418 + 10,418 + 6,105 + 3,852 + 2,265 = 47,973. Derived 26.92, 25.89, 21.72, 12.73, 8.03 and 4.72 percent against printed 27, 26, 22, 13, 8 and 5.
- Obstetric history (3 levels): 21,134 + 15,617 + 11,222 = 47,973. Derived 44.05, 32.55 and 23.39 percent against printed 44, 33 and 23.
- Pre-pregnancy BMI group (6 levels): 2,092 + 22,902 + 12,369 + 6,111 + 2,660 + 1,839 = 47,973. Derived 4.36, 47.74, 25.78, 12.74, 5.55 and 3.83 percent against printed 4, 48, 26, 13, 6 and 4.

The largest distance between a derived and a printed percentage across these four splits is 0.46 points, against a half-unit limit of 0.5. The verdict REPRODUCED_CLEAN rests on these four checks. Sealed rows: 4 of 10 splits. Not sealed: the SMM age split (its aggregate row fails, see below) and all non-SMM splits (their sums differ from the printed header, see below).

Rows that miss or sit near a rounding threshold. Each is listed with its rounding interval for the printed value and the distance by which the derived value falls outside it:

- Age 35 or older, SMM column: printed 24; derived 11,173 / 47,973 = 23.29; interval [23.5, 24.5); miss 0.21 point. The printed sub-rows 17 (ages 35 to 39) and 6 (40 or older) sum to 23. Not counted.
- Pre-pregnancy comorbidity, SMM column: printed 15; derived 6,937 / 47,973 = 14.46; interval [14.5, 15.5); miss 0.04 point. Not counted.
- Maternal race/ethnicity "Other", non-SMM column: printed 5; derived 156,851 / 3,508,232 = 4.47; interval [4.5, 5.5); miss 0.03 point. Not counted.
- Primary cesarean without induction, non-SMM column: printed 6; derived 169,941 / 3,114,656 = 5.46 on the delivery-method denominator; interval [5.5, 6.5); miss 0.04 point. Not counted.
- Diabetes, non-SMM column: printed 4; derived 39,299 / 3,508,232 = 1.12; interval [3.5, 4.5); miss 2.38 points. Not counted; see the falsification section.
- Other comorbidity: printed 15 (SMM) and 7 (non-SMM); derived 4.41 and 0.75. The printed values equal the parent comorbidity row's percentages. Not counted; see the falsification section.

Discrepancies seen but not counted as findings:

- Non-SMM sums. Age, education, race/ethnicity and obstetric history each sum to 3,508,233 in the non-SMM column. The Table 1 header prints 3,508,232, and the Table 1 title prints n = 3,556,205. The Methods total of 3,556,206 equals 47,973 + 3,508,233, so the printed header appears to be one count low.
- BMI non-SMM sum. The six BMI groups sum to 3,507,233, which is 1,000 below 3,508,233. The three obesity classes do sum to the printed obesity row (741,309).
- Delivery method. The SMM categories sum to 36,837, which is 11,136 below 47,973. The printed SMM percentages reproduce on the 36,837 denominator (38.52, 11.54, 16.23, 3.71 and 30.01 percent against printed 39, 12, 16, 4 and 30). Cesarean subtypes (18,396) plus the 11,136 gap equal the printed cesarean total of 29,532.
- Twin/multiple birth and preterm birth rows. The SMM cells print 54,189 and 261,427, which exceed the SMM total of 47,973. The non-SMM cells print 3,114 and 10,896. The printed percentages match the counts only when the two columns are exchanged (3,114 / 47,973 = 6.49 percent, printed 6; 54,189 / 3,508,232 = 1.54 percent, printed 2).

Tables 2 and 3 were not recomputed. The cesarean odds ratio 2.66 (2.61, 2.73) sits at the geometric midpoint of its interval within rounding (2.669), but that is containment-only on a narrow interval and is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The PAF estimates in Table 2 come from marginal predictions after recoding every cesarean delivery to vaginal, with bootstrap intervals. Those predictions need the fitted models and individual-level records, which are not in the source, so the PAF values (cesarean 37.1 percent, 95% interval 36.0 to 38.0) were not recomputed. Crude Table 1 proportions are context only and are not the PAF. Among SMM deliveries, cesarean is 29,532 / 47,973 = 61.56 percent; among non-SMM deliveries it is 1,143,410 / 3,508,232 = 32.59 percent.

Sensitivity of the sealed checks is limited to the rounding interval of each printed percentage. A printed value is reproduced when the derived value lies within half a unit of it. For the four sealed splits every printed value is reproduced, and the closest margin is 0.045 point (BMI obesity class 2, derived 5.55 against printed 6, which is inside the 0.5 limit). No threshold beyond rounding was applied.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the printed percentages use a different denominator. For the delivery-method split this holds. Its printed SMM percentages reproduce on the 36,837 categorised deliveries, so the discrepancy is explained by a denominator the paper does not state. I did not count it.

Alternative explanation two: the non-SMM counts are correct and the header is off by one. This is consistent with the Methods total. I did not count it.

Alternative explanation three: the BMI non-SMM gap of 1,000 reflects missing or excluded BMI values. The paper does not disclose BMI missingness, so the gap would disappear only under an undisclosed exclusion. It is reported and not counted.

Alternative explanation four: the twin and preterm rows are a layout transposition. The count and percentage pairs are internally consistent only after the columns are exchanged, which supports that reading. It concerns layout, not a statistic in the text, and is not counted.

Whole-row duplication. I compared the Table 1 rows used in the checks against one another and found no duplicated value tuples, so no cloned-row finding is claimed.

Not verified. The fitted-model ORs, PAFs, the Table 3 trend ORs and the Figure 2 predictions. These require data that are not in the source.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for four count-sum reconciliations in the severe maternal morbidity column of Table 1. It is a statement about the arithmetic of those printed counts and percentages. It is not a verdict on the adjusted associations, the attributable-risk estimates or the time trend, which were not recomputed.

Supplementary Tables S1 to S3 and Figure S1 were not in the cached source, and the precheck found four supplement files that were not retrieved. Table 1 discrepancies listed above were not counted as findings, because each either falls within the rounding rule, matches a denominator or disclosure the paper does not state, or is a layout or header error. The single-cell comorbidity and diabetes mismatches are the largest deviations in Table 1 and are reported for the reader. Whether they should be counted is a judgement left to the reviewer.
