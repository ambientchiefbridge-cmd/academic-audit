# Audit Report: The prevalence and mortality risks of PRISm and COPD in the United States from NHANES 2007-2012.

- Work ID: `nutr-pmc11096119`
- Track: `nutrition-epi`
- DOI: `10.1186/s12931-024-02841-y`
- PMCID: `PMC11096119`
- Journal: Respiratory research

## Target Work & Canonical Source Anchors

- `pmc_pmc11096119` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11096119&retmode=xml` (SHA-256: `4a8a1ab0177cb2012a39a4b74cf0ccd391a754b6121ec402bc53a8386e1809ea`)

The paper, published in 2024, analyses pre-bronchodilator spirometry from three NHANES waves (2007-2008, 2009-2010 and 2011-2012) linked to the National Death Index. Table 1 gives weighted prevalence of GOLD stages and PRISm by wave, with unweighted analytic counts in parentheses: N = 4,237, 4,783 and 4,308, a total of 13,328. Table 2 gives Cox hazard ratios with 95% confidence intervals for all-cause, cancer, cardiovascular and chronic lower respiratory mortality in a sample of N = 13,307 with 1,079 deaths. Supplementary Material 1 and Appendices 1 to 12 were not retrieved.

## Audited Claims & Verbatim Quotes

The audit covers three groups of claims. The first is the count arithmetic in Table 1, where every block or row that should partition the analytic sample must sum to its printed total. The Methods state the sample: "included those with complete spirometry values and no-missing data for the lung function predictive equation or covariates (age, sex, height, BMI, race/ethnicity, and smoking status". The second is the sample-flow percentage, printed as "N = 6,722 excluded (33%)" beside "respondents with pre-bronchodilator N = 20,050". The third is the set of hazard ratios in Table 2, each with its printed confidence interval. Text claims were also compared with the tables: the prevalence of COPD (13.8%, 95% CI 12.8%-14.9%) and of PRISm (9.8%, 95% CI 8.9%-10.8%), and the abstract's PRISm all-cause hazard ratio "2.3 95% CI: 1.9-2.9", agree with Table 1 and Table 2 respectively.

## Deterministic Forensic Verification

Count partitions. Forty-four count-sum checks were run with the denominator conservation kernel, covering the age, gender, smoking, race/ethnicity and COPD stage blocks by wave and overall, the wave-by-row sums, and the overall N. Thirty-six pass and eight fail. The eight failing checks are:

- Age 40-64, 2011-2012: the three age counts 1,693, 156 and 659 sum to 2,508 against N = 4,308 (gap 1,800).
- Age 40-64, overall row: 6,071 printed; the wave counts 1,935, 2,180 and 156 sum to 4,271 (gap 1,800).
- Race/ethnicity, 2007-2008: the five counts sum to 4,187 against N = 4,237 (gap 50, the "Other" count 116).
- Race/ethnicity "Other", overall row: 1,175 printed; the wave counts 116, 249 and 760 sum to 1,125 (gap 50).
- Race/ethnicity, 2009-2010: the five counts sum to 4,782 against N = 4,783 (gap 1, the Mexican American count 905).
- Mexican American, overall row: 2,108 printed; the wave counts 768, 905 and 434 sum to 2,107 (gap 1).
- COPD GOLD 1-4, 2009-2010: the printed 624 against GOLD 1 + GOLD 2 + GOLD 3-4 = 299 + 277 + 49 = 625 (gap 1).
- COPD GOLD 1-4, overall row: 1,789 printed; the wave counts 629, 624 and 535 sum to 1,788 (gap 1).

Sample-flow percentage. 6,722 / 20,050 = 33.53%. The printed value is 33%, which rounds from 33.53% to 34% at whole percentages. The contingency kernel reports the exact value as 33.53 against the printed 33, a miss outside the half-unit tolerance. This check is sealed as a finding.

Hazard ratios. Sixty ratios are printed in Table 2. Fifty-six were run through the log-scale midpoint kernel at one decimal, with rounding bounds on the ratio and both confidence limits. All fifty-six are feasible. Four were not run because the printed lower limit is 0.0 and the log is undefined. Nine passing rows are sealed, which is the per-table limit for passing rows.

Percentage intervals. Seventy-six Table 1 percentage cells, each with its printed 95% interval, were tested by script for containment of the estimate. All seventy-six contain their estimate.

Counts of checks. Count-sum checks run: 44 (8 failed, 36 passed, 9 passing sealed). Hazard-ratio checks run: 56 (0 failed, 56 passed, 9 passing sealed). Percentage checks sealed: 1 failing. Sealed checks in total: 27.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each count gap closes with a single printed value changed, and those closing values are derived by subtraction, not printed. If the age 40-64 count for 2011-2012 were 1,956 (a digit inserted into the printed 156), that block would sum to 4,308 and the overall row would sum to 6,071. If the 2007-2008 "Other" count were 166 (the middle digit changed from 1 to 6), the block would sum to 4,237 and the overall Other row to 1,175. If the 2009-2010 Mexican American count were 906 (the last digit changed from 5 to 6), the block would sum to 4,783 and the overall row to 2,108. If the 2009-2010 GOLD 1-4 subtotal were 625 (printed 624), both the wave block and the across-wave row would close, since 629 + 625 + 535 = 1,789.

For the sample-flow percentage, the only denominator consistent with the printed figures is 20,050, which is 13,328 plus 6,722. The exact value is 33.53%, so a printed whole-percent value of 33 would require truncation rather than rounding. The kernel tolerance is one half unit, and 0.53 is outside it, so this is sealed.

Hazard-ratio sensitivity: every printed hazard ratio lies inside its interval and inside the rounding-consistent log-scale midpoint range. Four rows sit at the edge of that range: chronic lower respiratory Obese (0.9, interval 0.2-3.3), cancer GOLD 1 (1.4, interval 0.9-2.4), chronic lower respiratory Overweight (0.5, interval 0.2-1.8) and cardiovascular Male (2.1, interval 1.5-3.1). Each is feasible only when the interval limits are at one end of their rounding bounds. None is a finding.

Values used in this report are printed in the paper, derived by the arithmetic stated here, or recomputed by the kernel. No figure image was read, and no value was taken from a figure.

## Falsification Checks & Alternative Explanations

Missing data. The Methods state that the analytic sample had complete data for age, sex, height, BMI, race/ethnicity and smoking status. Under that statement the counts within each block must sum to the wave N, so missing values do not explain the gaps. Table 1 prints no footnote and no "missing" row.

Survey weights. The Table 1 percentages are weighted, but the parenthetical counts match the unweighted sample sizes given in the Methods. The counts are not stated to be weighted, so a half-unit rounding allowance for weighted counts is not applied.

Alternative denominators. No other plausible denominator reproduces the 33% figure. The Methods' exclusion count and the pre-bronchodilator total together give 20,050.

Alternative rounding. Truncation would print 33% for 33.53%. That convention is not one of the listed non-findings because the difference lies outside the half-unit tolerance, so the check stays sealed.

Unsealed items. Four items were examined but not sealed, with reasons:

- Deaths, 1,079 (8.15%) of 13,307. Unweighted, 1,079 / 13,307 = 8.11%, and 8.15% would require about 1,085 deaths. The Results do not say whether this percentage is weighted, so the result depends on an unstated basis.
- Bold marking, chronic lower respiratory, NH Black, hazard ratio 0.4 (0.2-0.9). The table footnote says bold marks significance, but this row is not bold. Its interval excludes 1, and the derived two-sided p is about 0.017 under a Wald log-scale assumption. No printed p value is available, so no kernel check applies.
- Mortality sample, 13,307, against the prevalence sample, 13,328. The Methods define the mortality sample as the prevalence sample with vital status ascertained, which explains a gap of 21 without a printed count.
- Table 1 weighted percentages. These cannot be recomputed from unweighted counts. Their intervals were tested for containment only.

## Limitations & Scope of Verdict

The verdict covers the main text, Table 1 and Table 2 of the cached source. Supplementary Material 1 and Appendices 1 to 12 were not retrieved, so claims that rest on them are not checked, including the self-reported COPD comparison of 5.9% and the race-neutral equation results. The count findings concern printed arithmetic only. They do not show how the counts were produced, and no intent is inferred. Neither the headline prevalence nor the hazard ratios are recomputed from these counts, so the headline impact is recorded as not affected. The sealed findings are arithmetic mismatches in printed counts and one printed percentage; the remaining sealed checks are passing recomputations.
