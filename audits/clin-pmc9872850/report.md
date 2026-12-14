# Audit Report: Association between healthy lifestyle and memory decline in older adults: 10 year, population based, prospective cohort study.

- Work ID: `clin-pmc9872850`
- Track: `clinical-trials`
- DOI: `10.1136/bmj-2022-072691`
- PMCID: `PMC9872850`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc9872850` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9872850&retmode=xml` (SHA-256: `12142466841f59895b76ebe54e676163576c8e89e0c8138e20323d3b4dc25c66`)
- `ctgov_nct03653156` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03653156` (SHA-256: `a737aa5c08b13fbe57a3c0c6633c867baee4287f1e82ebbe2aebc8fc4c234a89`)

The target is a population based prospective cohort study (the China Cognition and Ageing Study, registered as NCT03653156) reporting how a six-factor healthy lifestyle profile relates to the rate of memory decline in cognitively normal adults aged 60 years or older. The baseline enrolment began on 8 May 2009 and the follow-up ended on 26 December 2019. The study profile printed in the Results text gives 56 894 individuals screened, 17 148 excluded in phase 1, 39 746 assessed, 7 814 excluded for mild cognitive impairment and 2 860 excluded for dementia, leaving 29 072 participants. The subtraction 56 894 minus 17 148 gives 39 746, and the subtraction 39 746 minus 7 814 minus 2 860 gives 29 072; both are derived here and both agree with the printed values. The analysed baseline sample is split into 6 967 participants in the unfavourable group, 16 549 in the average group and 5 556 in the favourable group, as printed in the Results text and in the column headers of Table 1.

Publication dates in the bundle metadata are left null because the JATS record carries only the publication year (2023). The source snapshot pins the JATS full text and the ClinicalTrials.gov record by SHA-256, so every quoted number below can be traced to the cached source.

## Audited Claims & Verbatim Quotes

The audited material is the baseline Table 1 (`tbl1`) and the group sizes stated in the Results text. The Results text states: "Additionally, 6967 participants were enrolled in the unfavourable lifestyle group, 16 549 in the average group, and 5556 in the favourable group." The Table 1 header row prints "Total (n=29 072)" and the three group columns with the same sizes. The Table 1 rows used in the checks are the region rows (North, West, South), the marital status rows (Widowed, Divorced, separated or single, Married), the years of education rows (<1, 1-6, 7-12, >12), and the continuous rows "Mean (SD) age (years)", "Mean (SD) BMI" and "Mean (SD) MMSE score".

Each count-and-percentage row of Table 1 prints the count and then a percentage in parentheses, for example "Region: North 8670 (29.82) 2000 (28.71) 4983 (30.11) 1687 (30.36)". The methods paragraph states the summary convention: "Baseline characteristics of the analytical sample were summarised across three lifestyle groups as a percentage for categorical variables and mean and standard deviation for continuous variables." This sentence is used as the methods quote for every check.

The claims audited are therefore arithmetic claims about the printed baseline summary: that the group columns add to the printed totals, that each printed percentage equals its count divided by its group size at the printed precision, and that the printed group means and standard deviations combine to the printed overall mean and standard deviation. No hazard ratio, mixed-model coefficient or p-value is audited as a check (see the limitations section).

## Deterministic Forensic Verification

All six checks were run through the forensic kernel. The printed values are the counts, percentages, means and standard deviations in Table 1. The derived values are the sums, percentages, weighted means and pooled standard deviations computed from those printed values. No value was read from a figure image.

Check chk-1 (contingency, region by lifestyle group) takes the 3 by 3 count table of region counts within each lifestyle group. The derived group column sums are 6 967, 16 549 and 5 556, and they sum to 29 072. The derived row sums are 8 670, 9 585 and 10 817, which match the printed Total column and also sum to 29 072. All twelve printed cell percentages (three regions across the three groups plus the Total column) reproduce at two decimal places from their counts and denominators. For example, 2 000 divided by 6 967 is 28.71 percent, and 8 670 divided by 29 072 is 29.82 percent.

Check chk-2 (contingency, marital status by lifestyle group) takes the 3 by 3 table of widowed, divorced or separated or single, and married counts. The derived row sums are 2 593, 3 670 and 22 809 and the column sums match the group sizes. All twelve printed percentages reproduce at two decimal places. The married row, for example, gives 5 483 divided by 6 967 as 78.70 percent, matching the printed value.

Check chk-3 (contingency, years of education by lifestyle group) takes the 4 by 3 table of education categories. The derived row sums are 4 242, 9 618, 12 182 and 3 030, which sum to 29 072, and the column sums match the group sizes. All sixteen printed percentages reproduce at two decimal places.

Check chk-4 (subgroup weighted-mean conservation, age) combines the three group means and standard deviations. The derived weighted mean is 72.2259, against a printed overall mean of 72.23. The allowed gap under the kernel tolerance is twice the half-unit of the two-decimal mean, which is 0.01, and the derived gap is 0.0041. The derived pooled standard deviation under the ANOVA identity is 6.6109, against a printed 6.61, which lies inside the tolerance band.

Check chk-5 (subgroup weighted-mean conservation, BMI) gives a derived weighted mean of 23.2932 against a printed 23.30. The derived gap is 0.0068, inside the allowed 0.01. The derived pooled standard deviation is 4.0759, against a printed 4.08.

Check chk-6 (subgroup weighted-mean conservation, MMSE) gives a derived weighted mean of 27.5253 against a printed 27.52, a gap of 0.0053, inside the allowed 0.01. The derived pooled standard deviation is 1.2996 against a printed 1.30.

Additional arithmetic that was computed but not sealed as checks also reconciles. The number-of-factors counts (1 095, 5 872, 9 128, 7 421, 4 293 and 1 263) combine into the group sizes: 1 095 plus 5 872 is 6 967, 9 128 plus 7 421 is 16 549, and 4 293 plus 1 263 is 5 556. The printed mean follow-up of 6.65 years also reproduces as a weighted mean of the group means (derived 6.6480).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is the path from counts to printed summaries: each percentage is a count divided by a group size and printed to two decimals, and each overall mean is a group-size-weighted average of the group means. If a printed cell were altered, the derived percentage would move away from the printed value. The sensitivity threshold for a two-decimal percentage is set by the kernel tolerance: a cell is flagged only when the derived and printed values differ by more than two half-units, which is 0.01 percentage points. For a two-decimal mean, the same rule gives 0.01 on the weighted-mean scale. No cell in chk-1 through chk-3 differs from its printed value by more than 0.005 points, and no weighted mean in chk-4 through chk-6 differs from its printed value by more than 0.0068.

Under these bounds, the printed values are the values that reproduce. No counterfactual change is needed to reproduce any printed figure in the six checks, so the counterfactual summary is that the printed table is internally consistent at the stated precision.

One discrepancy was seen and not counted. The Cox model hazard ratio for an average lifestyle is printed as 0.71 with a 95 percent interval of 0.68 to 0.73. The geometric midpoint of the printed interval is derived as 0.7046. The largest geometric midpoint that the rounded interval bounds allow is 0.7047, while the printed 0.71 requires at least 0.705. The shortfall is about 0.0003 on the ratio scale, which is below the 0.2-point threshold for discrepancies that are not counted. The interval may also be computed on a scale that is not symmetric on the log scale, which the Methods do not state. This is recorded here and not as a finding.

The overall and stratified memory slopes were also compared for consistency, without sealing. The favourable-group contrast is printed as 0.028 overall, and the APOE stratified contrasts are printed as 0.027 and 0.029. A pooled model contrast and a stratum-weighted average need not coincide, so this comparison is descriptive only.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a percentage mismatch is a different denominator, such as the number of participants with complete data. The Methods state that missing values were imputed by multiple imputation (five datasets), so the baseline group sizes in Table 1 are the full analysed sizes. Every printed percentage in chk-1 through chk-3 reproduces with the full group sizes, so no alternative denominator is needed, and none was introduced.

A second alternative is that the printed group means were computed on a subset. If so, the group-size-weighted combination would not reproduce the printed total mean. The weighted combinations in chk-4 through chk-6 reproduce within tolerance, which argues against a subset that differs from the printed group sizes.

Whole-row duplication was checked before any repeated-value argument. The Table 1 rows differ from one another on every count and percentage, so no row is duplicated across the table. The check for cloned tuples therefore did not apply.

The methods quote supports the summary convention used in the checks. The percentages are described as summaries of categorical variables and the means and standard deviations as summaries of continuous variables, which is the form audited here.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic of the baseline Table 1, the group sizes stated in the Results text, and the study-profile counts. It does not evaluate the mixed-effects model, the time-dependent Cox model, the cross-lagged analysis, the interaction P value of 0.52, or any confidence interval for a regression coefficient, because the source snapshot does not contain the model output tables or the individual-level data. The Data availability statement reads "No additional data available", and the supplementary tables and figures are not in the cached full text, so no supplement was checked.

Six checks were counted as substantive. Each is a count-sum or weighted-summary reconciliation whose printed values reproduce within rounding tolerance. The verdict therefore reports that the printed baseline arithmetic is internally consistent at the printed precision. It is not an assessment of the cohort design, of the self-reported lifestyle measures, of the dementia diagnostic procedure, or of the conclusions drawn from the regression models.

The hazard ratio interval discrepancy described above is below the threshold for a counted finding and is reported only for transparency. No value in this bundle was read from a figure image.
