# Audit Report: Time trends, factors associated with, and reasons for COVID-19 vaccine hesitancy

- Work ID: `nutr-pmc8691631`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0260731`
- PMCID: `PMC8691631`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8691631, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8691631&retmode=xml` (SHA-256 `41f2fb6503c15388f6d211390cdf93f06352dd2bfbde10f6be2aad1f622f33f3`). The paper reports responses to an online survey of US adults, the COVID-19 Trends and Impact Survey, run in collaboration with Facebook Data for Good. This audit covers the May 2021 wave, which Tables 1 and 2 report as N = 525,644. The JATS metadata gives received 2021-08-24, accepted 2021-11-15, and published 2021-12-21. The precheck computes a turnaround of 83 days from these dates. The precheck found three printed tables, three figures, eleven supplement files, and no retracted references. Only the printed main-text tables and the methods sentences were examined. Supplement files and the linked data and code deposit were not opened.

## Audited Claims & Verbatim Quotes

The Table 1 caption reads "COVID-19 vaccine hesitancy in May 2021 by demographics among US adults (N = 525,644)." The Table 2 caption carries the same N. The methods section states that percentages were calculated "by all covariates" and that risk ratios came from weighted Poisson regression models. The audited claims are the following printed statements. First, each demographic and political partition in Tables 1 and 2 sums to the printed N. Second, each printed sample percentage (the "%" column) equals its own count divided by N, rounded to one decimal. Third, the Table 3 denominators reconcile, with 73,362 respondents who were hesitant and 14,622 who were probably willing, summing to 87,984. Fourth, the sample sentence gives 5,088,772 after excluding 365,426 incomplete responses and 31,664 self-described gender responses from 5,485,862. The sealed checks use the Table 1 gender partition (159,427, 294,983, 3,232 and 68,002) and the Table 2 governor-party partition (280,671, 228,790 and 16,183). Both are checked against N.

## Deterministic Forensic Verification

Sixteen printed partitions were run: seven in Table 1 (gender, age group, race/ethnicity, education, employment status, US region, county urban classification) and nine in Table 2 (governor party, county Trump-margin quartile, county death-rate quartile, ever tested positive, high-risk condition, worry, household or age 65 and over, past-year flu vaccine, contact avoidance). Each partition's counts were summed and compared with N. All sixteen sum to 525,644 with zero difference. This is the sibling run required before any conservation count: no sibling partition failed.

Two of the sixteen partitions were sealed as substantive checks: C01 (Table 1 gender) and C02 (Table 2 governor party). Both are raw, unweighted counts, so both are substantive. Overall verdict is REPRODUCED_CLEAN, resting on those two checks. The verdict covers denominator reconciliation only.

Percentage reproduction: all 79 printed sample-percent cells (45 in Table 1 and 34 in Table 2) were recomputed as count divided by 525,644 and rounded half-up to one decimal. All 79 match. The largest absolute gap between exact and printed values is 0.0497 percentage points. This value is derived and is not sealed as a check.

Other reconciliations: the Table 3 denominators match (46,576 + 26,786 = 73,362 and 73,362 + 14,622 = 87,984). Table 3 percentages cannot be recomputed from printed counts, so this line is not counted. The sample sentence arithmetic is exact (5,485,862 - 365,426 - 31,664 = 5,088,772). The response rate 5,485,862 / 476,648,117 is 1.1509 percent, which rounds to the printed 1.2 percent. That value sits just above the 1.15 boundary and is noted for that reason.

Rows run: 16 partitions plus 79 percentage cells, the Table 3 denominators, and two text sums. Rows sealed: 2. Printed values are the table counts, N, and printed percentages. Derived values are the sums, differences, and exact percentages.

Discrepancies seen but not counted: the Results text reports weighted shares (for example 45.7 percent male) that differ from the Table 1 raw shares (30.3 percent male). The text describes its figures as weighted and excluding missing values, while Table 1 is unweighted and includes missing values, so the two are on different bases. The female risk ratio of 0.79 in Table 1 compares with 13.2 divided by 16.6, which is 0.795 on the rounded prevalences. The value 0.79 lies inside the rounding bounds of the printed prevalences, so it is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two sealed partitions with bar widths proportional to count over N. Sensitivity uses the one-decimal rounding of the printed percentages. The half unit is 0.05 percentage points, so the tolerance band that a percentage row is compared against is 2 times the half unit, or 0.1 percentage points. A percentage row would be flagged only if its derived and printed values differed by more than 0.1 points. No percentage row exceeds that band, and the largest gap is 0.0497 points.

For counts, a partition is flagged only if its sum differs from N. Every partition has a zero difference, so no counterfactual count is needed. N is printed exactly as 525,644 in two captions, so no rounding bound applies to it. The response rate is the one value that sits near a threshold, at 1.1509 percent against the 1.15 boundary. No value in this report depends on figure images, and none was read from a figure.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed percentages are survey-weighted. If they were, the raw-count recomputation would not match, and it does match for all 79 cells. The printed sample percentages are therefore unweighted shares. The methods text states that all estimates used survey weights. The hesitancy percentages, the confidence intervals, and the risk ratios are weighted estimates. Their values cannot be recomputed from printed counts, so they are not tested here.

The second alternative is that missing responses were dropped from the denominators. The partitions sum to N only when the Missing and No response rows are included, so the printed denominator includes them. A third alternative is that the text and the tables use different bases. The text's weighted, missing-excluded shares differ from the Table 1 raw shares, and this difference is explained by the stated bases rather than by an arithmetic failure.

The methods sentence used for both checks is the statement that percentages were calculated by all covariates with weighted Poisson regression models. That sentence supports reading the printed counts as the basis of the sample columns, but it does not state that the denominators themselves were weighted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers denominator conservation for two printed partitions, with the remaining fourteen partitions and the percentage cells also reconciled but not sealed. It does not verify the weighted hesitancy prevalences, confidence intervals, unadjusted risk ratios, adjusted risk ratios, the regression models, the subgroup analyses by race and age, or the Table 3 reasons. The supplement files reported by the precheck and the linked data and code deposit were not examined. The verdict does not address survey sampling, response rates, or the validity of the questionnaire, which the paper discusses in its own limitations section.
