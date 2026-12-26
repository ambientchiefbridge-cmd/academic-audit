# Audit Report: Use of Telehealth Among Racial and Ethnic Minority Groups in the United States Before and During the COVID-19 Pandemic.

- Work ID: `nutr-pmc9482875`
- Track: `nutrition-epi`
- DOI: `10.1177/00333549221123575`
- PMCID: `PMC9482875`
- Journal: Public health reports (Washington, D.C. : 1974)

## Target Work & Canonical Source Anchors

Canonical source: the PMC JATS full text for the article, cached from the NCBI efetch endpoint and hashed as listed here.

- `pmc_pmc9482875` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9482875&retmode=xml` (SHA-256: `3b65c66a0b629a0ef0989d7f90559d8bed3b2817e7add41465cbbadcd24077c3`)

The study is a retrospective analysis of electronic health record visits for privately insured patients in one data platform, the Healthjump database within the COVID-19 Research Database. It compares telehealth use among non-Hispanic White, non-Hispanic Black and Hispanic patients over March to December 2019 and March to December 2020. Table 1 reports 17,983,700 visits from 2,934,389 patients in 2019 and 22,165,474 visits from 3,549,838 patients in 2020. Table 2 reports pooled logistic regression odds ratios, and Table 3 reports odds ratios within four age groups. The article's supplement was not downloaded; the PMC record flags no supplement file. The image content of Figures 1 and 2 was not retrieved, so no value read from those figures is used in any check below.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 counts and percentages, the Table 2 and Table 3 odds ratios and confidence intervals, and the numbers stated in the abstract and results text that restate them or derive from them. Quotes below are short fragments, taken from the cached source.

- Abstract and Results: "Telehealth visits accounted for 8.3% of all visits" before the pandemic and "10.9% of all visits" during it. Both match Table 1 at printed precision.
- Results, visits per patient: "approximately 6.6 for non-Hispanic White, 6.5 for non-Hispanic Black, and 4.1 for Hispanic patients" in 2019. Recomputed from the printed counts these are 6.62, 6.50 and 4.13.
- Results, change in visits per patient: "approximately 2.0% higher among non-Hispanic White patients" and "0.1% lower among non-Hispanic Black patients", with "0.1% lower among Hispanic patients (4.1 visits)".
- Discussion: "Non-Hispanic Black patients had fewer visits per patient in 2019 than in 2020".
- Results, Table 2: "(OR = 1.59; 95% CI, 1.58-1.60)" for non-Hispanic Black patients before COVID-19, against Table 2 printed "1.59 (1.58-1.61)".
- Results, Table 2: Hispanic "OR = 0.48; 95% CI, 0.47-0.48" and "OR = 0.59 (95% CI, 0.58-0.59)", and the statement that Hispanic patients were "41% less likely" in 2020.
- Table 3 footnote: "P = .16" for male sex in the group under 18 years.

## Deterministic Forensic Verification

Sixteen kernel checks were run and sealed as passing, using the Table 1 table locator for every check. Eight are count-weighted subgroup mean checks (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`), one for each combination of visits or patients, 2019 or 2020, and sex or race and ethnicity. Eight are denominator conservation checks (`supplement_conservation`, mode `denominator_conservation`) that test whether the printed subgroup counts sum to the printed total. Both families were run on every sibling split (sex and race and ethnicity) of each table row set. All sixteen pass.

Weighted-mean results, recomputed from the printed counts and percentages (printed value in brackets): 2019 visits by sex 8.337 [8.3]; by race 8.341 [8.3]; 2020 visits by sex 10.915 [10.9]; by race 10.912 [10.9]; 2019 patients by sex 12.598 [12.6]; by race 12.632 [12.6]; 2020 patients by sex 18.940 [18.9]; by race 18.888 [18.9]. Each gap is at most 0.041, inside the two-half-unit tolerance of 0.10 at one decimal. Rounding each printed subgroup percentage by plus or minus 0.05 gives bounds that contain every printed total.

Count sums: each set of subgroup counts equals its printed total exactly, with no declared missing or excluded count. These are derived counts, not estimates.

Odds ratios: all 28 printed odds ratios in Tables 2 and 3 lie inside their printed 95% confidence intervals. The smallest Wald |z| implied by any printed interval other than the one flagged below is 5.8, so every such odds ratio is far from the 0.05 threshold. The Table 2 and Table 3 p values are printed only as "P < .01", which the intervals support.

Row reviewed under rounding: Table 3, male sex, under 18 years, OR 1.01 (1.00-1.02) with printed P = .16. The Wald p from the printed values is about 0.05, because the interval is only 0.02 wide. Across the rounding bounds of the printed odds ratio and interval, the implied two-sided p ranges from far below .01 to about 0.50, so the printed .16 lies inside that range. No standard error or t statistic is printed, so no regression check can test it beyond interval containment. The printed value is consistent with the printed interval under rounding, so no discrepancy is reported for this row.

Text figures derived from the counts, not sealed because no kernel mode tests a derived quantity against a printed value: visits per patient in 2020 for Hispanic patients change by -0.52% (4.13 to 4.10), against the text's "0.1% lower". The Discussion sentence that Black patients had fewer visits per patient in 2019 than in 2020 reverses the printed counts, which give 6.50 in 2019 and 6.49 in 2020; the Results sentence on the same quantity states the 2020 value is lower. The White change of +1.99% and the Black change of -0.14% agree with the text at one decimal.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is whether the printed Table 1 percentages can be reproduced from the printed counts. A visit percentage for a group is its telehealth visits over its visits, so the overall percentage must equal the count-weighted average of the group percentages. The printed group percentages are rounded to one decimal, so each can be off by up to 0.05. Under that rounding alone, the overall value can move by the weighted average of those offsets, which gives the bounds reported above, for example 8.287 to 8.387 for 2019 visits by sex against the printed 8.3.

No other denominator was needed to reproduce the printed totals. The subgroup counts in each split sum exactly to the printed total, so the printed counts are the complete denominators for the printed percentages. No value needed for the reproduction is missing from the paper, so no counterfactual value is derived here.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the monthly percentages in the Results text (10.4%, 5.3%, 8.4%, 11.1%, 9.2%, 10.9% and 13.6%) are unweighted means of monthly percentages. They are not printed as counts, so they cannot be reproduced from Table 1, and they were not treated as the same quantity as the pooled Table 1 percentages. The paper states them as "overall mean percentage ... per month", which is a different average from the pooled visit share. For this reason no claim-matching check was run against them.

Alternative explanation two: the 0.01 gap between the text upper limit 1.60 and the Table 2 upper limit 1.61 for non-Hispanic Black patients in 2019 equals the sum of the two half-units of rounding, so the two values are consistent. The paper's pooled interval and point estimate agree at printed precision.

Alternative explanation three: the difference of the monthly mean percentages for Hispanic and non-Hispanic White patients, reported as "mean of differences: 3.0% in 2019", equals the difference of the means for paired data. The printed means 8.4 and 5.3 allow a difference from 3.0 to 3.2, so the stated value lies at the edge of the rounding range and is consistent with the printed means.

Alternative explanation four: the Table 3 p value of .16 for male sex under 18 years could reflect a different model or a clustered standard error. The paper states it used clustered standard errors, which the printed values do not allow the audit to recompute, so the value is not tested beyond rounding.

No missing data are disclosed, and no subgroup denominators are footnoted, so no denominator other than the printed one was needed.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 counts and percentages, the containment of every printed odds ratio in its interval, and the printed Table 3 p value under rounding. It does not cover the monthly figures, which are in figures or in unweighted means, and it does not cover the figure images, which were not retrieved. The supplement was not downloaded because the PMC record flags none.

The verdict REPRODUCED_CLEAN reflects that all sixteen sealed checks pass. Two text statements about visits per patient, and one flagged p value, are listed above as unsealed. They are derived or non-kernel items, and the report does not treat them as confirmed findings. The sixteen checks are not a test of the regression model, which the paper does not describe in enough detail to recompute, nor of the monthly paired t tests, which need the monthly values.
