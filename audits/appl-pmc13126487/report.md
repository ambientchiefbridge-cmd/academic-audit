# Audit Report: Patient Characteristics and Utilization Patterns of Ambulatory Atrial Fibrillation Ablation in the United States.

- Work ID: `appl-pmc13126487`
- Track: `applied-econ`
- PMCID: `PMC13126487`

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13126487, cached as `PMC13126487_fullText.xml`. The study is a retrospective cohort analysis of ambulatory atrial fibrillation (AF) ablation encounters (CPT 93656) in adults aged 18 and older, drawn from the Nationwide Ambulatory Surgery Sample for 2020 to 2022. The weighted encounter total is 326,032. The paper prints four tables: Table 1 gives baseline characteristics by year, Table 2 gives age-standardized rates by sex and race/ethnicity, Table 3 gives standardized rate ratios, and Table 4 gives standardized rate differences. The Abstract, Results and Discussion restate several of these values. The report uses only the JATS text and tables. No figure image was used for any value, and the Supplemental Tables and Figures were not read.

## Audited Claims & Verbatim Quotes

The first audited claim is the race and ethnicity distribution in Table 1. The verbatim row reads "Race & ethnicity, n (%) White 73,958 (88.13) 98,742 (87.47) 112,568 (87.11) Black 3,317 (3.95) 4,608 (4.08) 5,117 (3.96)", with the remaining race rows following in the same table block.

The second audited claim is the annual catheter ablation N and mean age. The verbatim row reads "Catheter ablation, N 83,922 112,881 129,229 Age, y, mean (SE) 65.2 (0.05) 65.6 (0.05) 66.1 (0.05)". The Abstract states "Mean age was 65.7 years".

The third audited claim is the sex distribution. The verbatim row reads "Female, n (%) 28,818 (34.34) 39,715 (35.18) 45,600 (35.29)".

The Methods state, verbatim, that "Descriptive statistics are presented as mean (standard error) for continuous variables and frequency (%) for categorical variables", which fixes how the percentages in Table 1 were computed.

## Deterministic Forensic Verification

Three checks were run. Check chk-1 is a contingency reconstruction of the race-by-year table. Each printed percentage was recomputed as the printed cell count divided by the printed annual N, and compared with the printed percentage at two decimals. All 18 race-by-year percentages reproduce to the printed precision. The verdict is REPRODUCED_CLEAN.

Check chk-2 is the subgroup weighted-mean conservation test on age. The annual means of 65.2, 65.6 and 66.1 years, weighted by the annual Ns of 83,922, 112,881 and 129,229, give a derived pooled mean of 65.70 years. This matches the 65.7 years printed in the Abstract. Rounding of the annual means to one decimal moves the pooled mean by at most 0.05, so the one-decimal result is stable. The verdict is REPRODUCED_CLEAN.

Check chk-3 is a contingency reconstruction of the female percentages. The female counts of 28,818, 39,715 and 45,600 divided by the annual Ns give 34.34, 35.18 and 35.29 percent, matching the printed values. The male row is derived as the annual N minus the female count and is not printed. The verdict is REPRODUCED_CLEAN.

Printed values are the counts, annual Ns, annual mean ages, sex and race percentages, and the Abstract mean age. Derived values are the race-row sums, the pooled mean age of 65.70 years, the male counts, and the pooled shares discussed below. No value was read from a figure image.

Several text statements do not reconcile with the printed tables. These are recorded in the next section and are not counted as findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the annual N values from Table 1 and the growth they imply. The 34.5 percent and 14.5 percent volume increases stated in the Results are derived from the printed N values as 112,881/83,922 and 129,229/112,881, and they match. The 54 percent three-year increase in the Discussion is derived as 129,229/83,922, which also matches. This reconciles the volume statements, which are based on counts, with the sentence that attaches them to ASR values in parentheses.

Several discrepancies were noted and not counted. First, the Results state "an increase of 0.7% each year in the proportion of ambulatory ablation procedures that are performed in rural hospitals". The printed rural shares are 1.67, 1.74 and 1.81 percent, a change of 0.07 percentage points per year, or a relative change of about 4.2 and 4.0 percent. Neither reading gives 0.7 percent. Second, the Abstract and Discussion state that rates were higher among Whites by "2.9 to 3.8" per 100,000 population. Table 4 gives standardized rate differences from -14.1 to -47.1 per 100,000. The 2.9 to 3.8 range matches the reciprocal of the Table 3 standardized rate ratios, which are unitless, so the unit label appears to be wrong. Third, the 2021 men's ASR confidence interval is printed as "[95% CI: 23.1-23.1]", which repeats the women's 2021 value.

The sensitivity of the verdict to these discrepancies is nil, because none of them enters a recomputed check. For chk-2, the 2022 annual weight is 129,229/326,032 = 0.396 of the pooled total. A shift of about +0.14 years in the 2022 mean alone would move the pooled value to 65.75, and a shift of about -0.11 years would move it to 65.65, so the printed 65.7 depends on the annual means being accurate to roughly one-tenth of a year.

## Falsification Checks & Alternative Explanations

The race-row sums differ from the annual Ns by 2 in 2020, 2 in 2021 and 2 in 2022. The income, payer, location, region and bed-size rows differ by 0 to 2 per year. The Methods say weighted discharge counts were used, and rounding each printed weighted count to an integer can produce differences of this size across six or three categories. The differences are therefore treated as rounding, not as missing or excluded cases. The Methods also say missing values were imputed by multiple imputation, which would ordinarily produce complete counts; the small residuals are consistent with the rounding explanation and are not counted.

The zero-width confidence intervals in Tables 2 to 4, such as "20.9 (20.9-20.9)", are printed throughout and are not explained in the Methods. They are noted as a presentation issue, because a national weighted estimate from a complex survey sample ordinarily has nonzero sampling variance. No recomputed check depends on those intervals.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on three checks. The audit covers Table 1 race and sex percentages and the Abstract mean age. It does not recompute the age-standardized rates in Table 2 or the rate ratios and differences in Tables 3 and 4, because the standard-population weights and the stratum-specific population denominators are not printed. The rate arithmetic in Tables 2 to 4 was spot-checked by hand against the printed rates, and it matched within the printed precision, but those spot checks are not counted as kernel checks in this bundle. The three text discrepancies are recorded and not counted. The verdict is limited to internal arithmetic of the printed values and makes no statement about the causes of the disparities.
