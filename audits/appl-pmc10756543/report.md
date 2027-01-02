# Audit Report: Analysis of economic and educational spillover effects in PEPFAR countries.

- Work ID: `appl-pmc10756543`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0289909`
- PMCID: `PMC10756543`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The article reports difference-in-differences (DID) estimates of the effect of the US President's Emergency Plan for AIDS Relief (PEPFAR) on five outcomes: GDP per capita growth, primary school disengagement for girls and for boys, and female and male employment rates. The panel covers 157 low- and middle-income countries from 1990 to 2018: 90 PEPFAR countries (31 with Country Operational Plans, COP) and a comparison group of 67 countries. The canonical source is the full-text JATS XML of PMC10756543, retrieved from the NCBI efetch service. The article has seven tables and five figures. Table 1 lists data sources and has no numeric values. Table 2 gives descriptive statistics. Tables 3 to 7 report DID regressions with coefficients, parenthesised standard errors and star levels. The five figures are trend plots with no printed values. The supporting S1 Appendix (DOCX) was not retrieved, so its sensitivity analyses and country lists were not checked.

## Audited Claims & Verbatim Quotes

The audit covered the comparison-group counts in the Abstract and Methods, the country counts in Table 2, the regression star levels in Tables 3 to 7, the numerical statements in the Results and Discussion that restate table values, and the descriptive per capita rows in Table 2.

Two claims are sealed. The first is the comparison-group count. The Methods state: "The comparison group of LMICs includes 46 unfunded countries and 18 minimally funded countries." The Abstract and Methods both give the group as 67: "Our comparison group included 67 low- and middle-income countries that had not received any PEPFAR support or had received minimal PEPFAR support". The two subgroups sum to 64.

The second is the sign of a trend. The Results state that levels of female disengagement in the comparison group "trended upward by approximately 4–5 percentage points across the unadjusted and adjusted PEPFAR ALL and COP models". Table 4 prints the Time coefficient as -4.915, -4.551, -4.915 and -4.113.

Text-against-table comparisons: 24 run by script with half-unit tolerance, 24 passed. Examples: adjusted GDP interactions "2.50" and "2.07" against printed 2.504 and 2.072; adjusted female interactions "-9.18" and "-12.58" against printed -9.185 and -12.58; male interactions "-7.96" and "-12.51" against printed -7.962 and -12.51; R-squared ranges "0.67 to 0.61" and "0.60 to 0.58" against printed 0.669, 0.609, 0.598 and 0.577; baseline differences "19 percent" and "18 percent" for female school disengagement against printed 19.37 and 18.31.

Regression star levels: 80 coefficient cells with a printed parenthesised value were run. For each, the two-sided normal p from coefficient divided by the printed value falls in the star band of the footnote in all 80 cases. The values behave as standard errors. The column header reads "Coefficient (t-statistic)", so the header label does not match the values. The tables print no t statistics and no p values.

## Deterministic Forensic Verification

Sealed: two checks, both failing. Check 1 is the comparison-group sum. Printed: 67 in the Abstract and Methods; 46 and 18 in the Methods. Derived: 46 + 18 = 64, a shortfall of 3 countries, or 4.5 percent of 67. The kernel's denominator-conservation rule was applied with zero declared missing or excluded countries, since the main text declares none.

Check 2 compares the stated rise (upper end of the range, 5 points) with the unadjusted PEPFAR ALL Time coefficient in Table 4 (-4.915). The size agrees within rounding and the sign is opposite. All four Time coefficients are negative, so the same conflict holds in every model the sentence names.

Counts run in this audit: 1 count-sum check sealed (comparison group); 2 Table 2 count and population checks run and passing (90 + 67 = 157; the derived means 62.3 million and 12.84 million match the text); 80 regression star cells run and all 80 consistent; 24 text-against-table comparisons run, 24 passing.

Table 2 per capita rows, run by hand: cumulative PEPFAR disbursements divided by 2018 population give 7.30 (all PEPFAR; printed 3,094.20), 14.84 (COP; printed 2,974.10) and 0.0093 (comparison; printed 0.40). The three printed values imply unit factors of about 424, 200 and 43, so no single stated definition reproduces them. These three rows were not sealed because the definition is not stated and no kernel mode applies a unit factor.

Not sealed, with reasons. The Table 2 health spending row (2000 to 2016) has no stated units or averaging rule and was not recomputed. The Discussion statement that the positive effects on GDP growth and school engagement were largest in COP countries holds in Tables 3 to 5, in both unadjusted and adjusted models; it does not cover employment. The column-header label in Tables 3 to 7 is listed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Counterfactual: if the comparison group were the 64 countries implied by the two subgroups, the Abstract, Methods and Table 2 count of 67 would be wrong by 3. If the 67 is correct, 3 countries belong to a group that the Methods do not name. No regression coefficient can be recomputed from the printed tables, because the regression sample sizes (for example 4,192 and 3,865 for GDP) are not broken down by country, so the effect of a 3-country change on the reported coefficients cannot be tested. For that reason the headline impact is listed as unclear rather than does-not-affect.

The sensitivity analyses reported in the S1 Appendix were not retrieved, so no sensitivity values are used in this report.

## Falsification Checks & Alternative Explanations

Alternative 1: a third comparison-group category exists that the Methods do not describe. The definition in the Abstract and Methods names only countries with no PEPFAR support and countries with minimal support. A third category would conflict with that definition, so the gap is not explained by the text.

Alternative 2: three countries were excluded for data reasons. The main text states that some covariate values were filled from the Global Burden of Disease network, but it states no country exclusion and gives no missing-country count. The S1 Appendix Exhibit B (country list by groups) and Exhibit D (missingness) could settle this, and they were not retrieved. This alternative is therefore open, and the finding should be read with that limit.

Alternative 3: a typographical error in one printed number. The 67 appears in both the Abstract and the Methods, so a typo in 67 alone is unlikely. The 46 and the 18 each appear once, so a typo in either cannot be excluded from the text. The two subgroup counts were not checked against the supplement.

For the trend sign, a reversed outcome scale was tested and does not fit: the same paragraph reads the positive PEPFAR coefficient (19.37) as higher disengagement, and the Table 5 text reads the negative Time coefficient for boys (-3.010) as a decrease. The word "approximately" covers the size and not the sign.

The required falsification fields are recorded in the checks. For the count: the supplement footnotes were not retrieved; the missing-data rule in the main text was checked and does not cover country exclusion; the methods quote is the sentence above.

## Limitations & Scope of Verdict

The verdict covers the cached full text and the seven tables in the JATS XML. The raw country-year panel, the regression code and the S1 Appendix were not available. Because the tables print standard errors and star levels only, no regression coefficient gives a substantive test. The star-level check tests thresholds, not printed p values. The Table 2 per capita rows and the Table 2 health spending row are listed as not sealed. The verdict rests on two sealed checks. The S1 Appendix is unavailable, which limits how far the country-count finding can be confirmed; the sign finding does not depend on it. The findings concern the count of comparison-group countries and the wording of one trend, and do not address the econometric design, the parallel-trends assumption the authors report violating in some cases, or whether the outcomes are causally attributable to PEPFAR.
