# Audit Report: The Barcelona Brain Health Initiative: A Cohort Study to Define and Promote Determinants of Brain Health.

- Work ID: `clin-pmc6204574`
- Track: `clinical-trials`
- DOI: `10.3389/fnagi.2018.00321`
- PMCID: `PMC6204574`
- Journal: Frontiers in Aging Neuroscience

## Target Work & Canonical Source Anchors

The target is a 2018 cohort-study description, the Barcelona Brain Health Initiative, published in Frontiers in Aging Neuroscience. The canonical source is the JATS XML record recorded as `pmc_pmc6204574` (`jats_xml`). The precheck parsed one table (Table 1, demographic characteristics of enrolled participants) and six figures. No inferential statistics beyond one ANOVA footnote and one p-value were found in the text by the precheck, and no clinical trial registry identifier was present.

The Results-style text states that, as of the end of June 2018, 4,757 participants had enrolled and completed the first online questionnaire, that 189 were excluded for age, and that 362 were excluded for a reported neurological or psychiatric diagnosis. It then states that 4,206 participants (2,792 women) are active participants. The stated study design has three phases (Phase I online questionnaires, Phase II in-person assessment of 1,000 individuals, and Phase III a controlled trial of 500 participants), but only Phase I counts were recomputed here.

## Audited Claims & Verbatim Quotes

Two claims were recomputed from the single table and its footnote.

- Table 1 counts: men 1,414 and women 2,792 with total 4,206, and education-level counts for each sex.
- Age comparison: mean age 52.8 (SD 7.3) in men and 52.0 (SD 7.3) in women, with the printed p-value "<0.01" and the footnote "Univariate ANOVA comparing mean of men and women's age."

The participant total is stated in the text as "4,206 participants (2,792 women) are active participants in the study to date." The age footnote is the method statement used for the p-value.

## Deterministic Forensic Verification

Check `chk-1` (contingency) takes the four education rows by two sex columns and reconciles row totals, column totals, and the stated subject count. All reconciliations hold exactly: row totals 1, 176, 1,030, and 2,999 sum to 4,206; column totals 1,414 and 2,792 sum to 4,206; and the education counts within each sex sum to the printed column totals. The text also reports 4,757 enrolled, 189 excluded for age, and 362 excluded for diagnosis. Computed arithmetic gives 4,757 minus 189 minus 362 equals 4,206, which matches the stated active total. This flow arithmetic was verified directly and is not a separate bundle check.

Check `chk-2` (nhst) uses a derived statistic. The paper prints only the means, SDs, and an inequality for p, not a t or F value. A pooled-variance two-sample t was derived from the printed means, SDs, and group sizes (n = 1,414 and 2,792), giving t = 3.36 with df = 4,204. Under rounding of the means and SDs to one decimal (means in [52.75, 52.85] and [51.95, 52.05], SD in [7.25, 7.35]), the derived t lies between 2.92 and 3.80. The corresponding two-tailed p-values range from 0.00014 to 0.0035, which satisfies the printed p < 0.01 at every point of the interval. The footnote describes a univariate ANOVA, and for two groups with a pooled variance the F statistic equals t squared, which is 11.27 at the central value. The value of t is therefore derived, not printed, and this check is labelled accordingly.

Percentages in Table 1 were compared with recomputed values. Men 1,414 of 4,206 is 33.62 percent, printed as 33.4. Women 2,792 of 4,206 is 66.38 percent, printed as 66.6. Both printed values miss the recomputed value by about 0.17 point, which is under the 0.2-point threshold, so they are not counted. Women with superior education is 2,048 of 2,792, which is 73.352 percent against a printed 73.3, a miss of 0.002 point, also not counted. The other printed percentages in the table reproduce within their rounding intervals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a reconciliation: the counts in the table determine the printed margins and the stated total, and the printed means and SDs determine a derived t whose p-value must fall below 0.01. A sensitivity check on the rounding of the age summary shows that the inequality holds across the full rounding interval. The largest derived p-value across the interval is 0.0035, at the smallest mean difference and largest pooled SD combination. The smallest derived p-value is 0.00014. No value in this report was read off a figure image.

If the men-women age difference were 0.7 years rather than 0.8, with SD 7.3 and the same group sizes, the derived t would be 2.94 and the two-tailed p-value 0.0033, which would still satisfy p < 0.01. The printed inequality therefore holds across the rounding range stated above.

## Falsification Checks & Alternative Explanations

The alternative explanation for the age p-value is a different test, such as Welch's unequal-variance test or a model with covariates. The footnote specifies a univariate ANOVA, and the printed SDs are nearly identical (7.3 in both groups), so the unequal-variance alternative gives nearly the same t. No covariate-adjusted model is described, so the check does not test one.

Discrepancies seen but not counted:

- Printed percentages in Table 1 differ from recomputed values by 0.17 point (men and women totals, 33.4 and 66.6) and by 0.002 point (women with superior education, 73.3). These are under the 0.2-point threshold.
- The text states that 70 percent of participants have advanced studies. The table gives 2,999 of 4,206, which is 71.3 percent. The stated figure is consistent with rounding to the nearest ten percent, and it is not counted.
- The text states that the cohort is 66 percent women. The recomputed share is 66.38 percent, consistent with rounding.
- The percentages for the education rows with counts of 1 (0.1 printed for 1 of 1,414 men, 0.0 for 1 of 4,206 total) reproduce under the rounding used.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to two checks: the contingency reconciliation of Table 1 counts and totals, and the derived age-difference p-value. The verdict covers arithmetic consistency only. It does not assess sampling, selection, the representativeness claim, the Phase II and Phase III designs, or any outcome. The age test uses a derived statistic and is not a reproduction of a printed test statistic. The percentages were not used as a formal check, because the differences are under the threshold and were recorded as discrepancies only. The supplementary material and the figures were not analyzed. Data availability was not verified against any external source, because the precheck found no linked code repositories.
