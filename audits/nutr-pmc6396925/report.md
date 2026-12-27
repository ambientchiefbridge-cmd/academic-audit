# Audit Report: Time to initial cancer treatment in the United States and association with survival over time: An observational study.

- Work ID: `nutr-pmc6396925`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0213209`
- PMCID: `PMC6396925`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6396925` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6396925&retmode=xml` (SHA-256: `4b90f4893fd341d37a3cb8e2d44f670a6df1b7c0ab115220ff920104e66ebaa1`)

The paper analyses 3,672,561 adults in the National Cancer Database diagnosed in 2004-2013 with early-stage breast, prostate, lung, colorectal, renal or pancreas cancer. It reports time from diagnosis to first treatment (TTI), multivariable models of TTI by cancer type, and Cox models of overall survival. The audited tables are Table 1 and Table 2 (patient characteristics by cancer type), Tables 3 and 4 (negative binomial models of TTI), Table 5 (Cox models of survival) and Table 6 (surgery-only subgroup). The supplementary files were not retrieved. The canonical source is the JATS full text cached from PMC. Precheck found six tables, two figures and eight supplementary items, and a published correction dated 2019-04-04 that is recorded in `prior_scrutiny`.

## Audited Claims & Verbatim Quotes

The primary result is that the median TTI rose from 21 to 29 days over the study period, a relative increase of 38 percent. The abstract reports hazard ratios per week of TTI from 1.005 to 1.030. The results state that 60.0 percent of patients were treated at community programmes, 32.6 percent at academic programmes and 51.9 percent had government insurance. Each of these printed values was matched to Table 2 by inspection.

The audited quotations used in the sealed checks are the printed rows of Table 1 and Table 2. For example, Table 2 prints `Academic/Research 32.6% 20.2% 36.6% 34.7% 26.9% 41.9% 53.4%`, and the same row carries the all-patients value of 32.6 percent followed by the six cancer-specific values. Each row's verbatim quotation was extracted from the cached JATS XML with the verification helper and is stored in the `source_locator` of its check. The methods quotation used for the passing checks is "Categorical factors were summarized as percentages and continuous factors were summarized as medians and interquartile ranges (IQR)." The methods also state that facility type was censored for patients under 40 and excluded from that calculation.

## Deterministic Forensic Verification

Each row of Table 1 and Table 2 that reports percentages of a categorical variable was tested with the weighted-mean conservation mode. The all-patients percentage was compared with the sum over the six cancers of each cancer's printed percentage multiplied by its printed n, divided by 3,672,561. The printed n values were taken from the table headers and sum exactly to 3,672,561. The tolerance was two half-units of the printed one-decimal precision, which is 0.10 percentage points. Missing data are not disclosed for these rows except facility type, which is discussed below.

Rows run: 49 (20 in Table 1, 29 in Table 2). Rows that miss the tolerance: 7. Percentage rows sealed: 27, comprising the 7 failing rows and 20 passing rows (10 from each table, the per-table limit). The remaining 22 passing rows were run by hand and reproduce within tolerance, but they are not sealed.

Failing rows, with the implied total from the printed cancer values and the gap from the printed all-patients value (all values derived except the printed inputs):

- Table 1, Sex, Male: implied 45.218 against printed 45.1 (gap +0.118). Lung column sums to 101.0 (Female 51.1, Male 49.9).
- Table 1, Race, White: implied 85.930 against printed 85.6 (gap +0.330). Prostate column sums to 101.3 (White 85.5, Black 13.3, Other 2.5).
- Table 2, Income, 63K or more: implied 33.765 against printed 33.5 (gap +0.265). Prostate column sums to 101.0.
- Table 2, Facility, Academic/Research: implied 29.260 against printed 32.6 (gap -3.340). Breast column sums to 91.1 (Academic 20.2, Community 63.1, Integrated 7.8).
- Table 2, First cancer, Yes: implied 84.593 against printed 84.2 (gap +0.393). Breast column sums to 101.0 (No 16.1, Yes 84.9).
- Table 2, Stage, II: implied 44.290 against printed 44.4 (gap -0.110), just outside the 0.10 tolerance. The colorectal stage column sums to 99.8.
- Table 2, Diagnosis year, 2012-2013: implied 20.182 against printed 20.3 (gap -0.118). Pancreas column sums to 96.0 across the five periods.

Every failing row is sealed as a separate check. Because the lowest-precision failure (stage II) lies only 0.010 outside the tolerance, it is recorded at the minor rounding tier.

Near-threshold rows that passed: Table 1, Race, Black and Other (gaps +0.048 and +0.024); Table 1, Insurance, Private (gap -0.050); Table 1, Age, under 50 (gap -0.042); Table 2, Education, 7 to 12 percent and under 7 percent (gaps -0.020 and +0.065); Table 2, Distance, 10 to 20 miles (gap -0.056), and Table 2, Income, 48 to under 63K (gap +0.041).

Table 2, Distance from facility: the six bins sum to 100.1 for the all-patients column, which is inside the rounding tolerance for six one-decimal values and is not a finding.

Three further checks fail outside the percentage tables:

- Table 3, Distance from Facility, breast column, prints a relative effect of 1.01 with the interval 0.01-1.01. The log midpoint of those bounds is 0.10 (derived), not 1.01.
- Table 4, Cancer History (No), pancreas column, prints 1.07 with the interval 0.03-1.10. The log midpoint is 0.18 (derived), not 1.07.
- The abstract gives hazard ratios "ranging from 1.005" to 1.030 for the cancers with worsened survival, a list that includes stage I lung cancer. Table 5 prints 1.032 (1.031-1.034) for stage I NSCLC. The gap of 0.002 is larger than the 0.001 that rounding allows.

Every other interval in Tables 3 to 6 was run through the same log-midpoint rule by hand and is consistent with its point estimate at the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing row the closure was tested by changing one printed cancer-specific value so that its column sums to 100.0 and the implied total moves inside tolerance. The closures that work with a single digit are: Table 1 lung male 49.9 to 48.9 (implied total 45.119, gap +0.019); Table 2 prostate income 63K or more 35.8 to 34.8 (implied total 33.508); Table 2 breast academic 20.2 to 29.2 (implied total 32.613, which also restores the breast column sum to 100.1); Table 2 breast first-cancer yes 84.9 to 83.9 (implied total 84.221); Table 2 pancreas 2012-2013 22.1 to 26.1 (implied total 20.260). The race row needs two digits (prostate White 85.5 to 84.2, implied total 85.596), and the stage II row has no single-digit closure. All implied totals, gaps and sums in this paragraph are derived from the printed values. The printed values themselves are not changed in the bundle.

Denominator alternatives were tested for the facility row, because the paper states that facility type was censored for patients under 40, who make up 2.2 percent of the population. Removing all about 80,796 such patients (derived) from the breast subset, which has the lowest printed academic share, gives 29.464. Removing them proportionally gives 29.260. Shrinking the breast denominator to 91.1 percent gives 29.571. None reaches 32.6, so the stated exclusion does not account for the gap. For the diagnosis-year row, excluding the pancreas subset entirely gives 20.144 (gap -0.156), so a pancreas denominator does not account for that gap either. For the sex, race, income and first-cancer rows the column sums exceed 100 percent, which unknown or omitted categories cannot produce.

## Falsification Checks & Alternative Explanations

The stated methods do not disclose missing data for the rows other than facility type, so the weighted-mean check was run with missing data flagged as not disclosed. The facility row was checked against the exclusion described in the methods, as summarised above. The check does not depend on the paper's model, because it uses only the printed percentages and the printed cancer-specific sample sizes.

Benign alternatives considered: a denominator restricted to known values (covered by the breast-subset rerun above); a different all-patients denominator (the printed value 3,672,561 is the sum of the six cancer-specific n values, so no other total is printed); and rounding of the printed one-decimal values (covered by the bound analysis for the stage II row, which shows that the printed total and the cancer values cannot all be exact at one decimal). None of these explains the failing rows.

Table 2 also gives five-year survival by cancer. That value is a Kaplan-Meier estimate rather than a raw mean, so the weighted-mean rule does not apply and it was not sealed.

## Limitations & Scope of Verdict

The verdict covers the printed percentages in Tables 1 and 2 and the arithmetic that links them to the printed cancer-specific sample sizes. The regression models in Tables 3 and 4 and the Cox models in Tables 5 and 6 were not refitted, and the supplementary tables were not retrieved. Tables 3 to 6 were tested only for agreement between each point estimate and its printed interval; the printed p values have no test statistic from which they could be recomputed.

The text states that the hazard ratio for stage I renal cancer implies a 1.2 percent increase per week. Table 5 prints 1.013, which implies 1.3 percent (derived). This comparison is between a derived percentage and a printed ratio, so it was not sealed. The text also gives a median TTI of 21 days in 2004-2005 and 29 days in 2013-2014, while the study period ends in 2013, which is a labelling difference rather than a numerical one.

The overall verdict is FINDING_CONFIRMED on the basis of seven failing weighted-mean rows, two confidence intervals and one abstract-to-table mismatch. The headline impact is recorded as does not affect the headline, because the failing table rows do not feed a hazard ratio, a survival estimate or the median TTI, and the abstract mismatch of 0.002 leaves the direction and significance of the association unchanged. The verdict is provisional until the source tables are checked against the published article.
