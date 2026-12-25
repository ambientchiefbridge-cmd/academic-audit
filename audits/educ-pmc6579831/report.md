# Audit Report: Can Sense of Opportunity Identification Efficacy Play a Mediating Role? Relationship Between Network Embeddedness and Social Entrepreneurial Intention of University Students

- Work ID: `educ-pmc6579831`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.01342`
- PMCID: `PMC6579831`
- Journal: Frontiers in psychology (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6579831` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6579831&retmode=xml` (SHA-256 recorded in `source_snapshot.json`).

The paper reports a survey of 466 university students, described in the abstract as "466 pieces of valid survey data". It fits multiple linear regression models in Stata 14 for network embeddedness, sense of opportunity identification efficacy and social entrepreneurial intention. The printed tables are Table 1 to Table 9. Table 4 is the sample description. Table 6 is a correlation matrix, and Tables 7 to 9 are regression tables.

## Audited Claims & Verbatim Quotes

Claims checked against printed tables:

- Sample size: the abstract prints "466 pieces of valid survey data", and Tables 7 to 9 print "Number 466".
- Sample composition: Table 4 prints counts and percentages for gender, education background and specialty.
- Sample restriction: the methods text says "this sample limited the percentage of business course students to around 60%".

The Pedagogy row of Table 4 is quoted by the sealed check `chk-t4-pedagogy`. The methods sentence is quoted in the check falsification field for the Table 4 specialty checks.

## Deterministic Forensic Verification

Rows run: 4 `contingency` checks on Table 4 (gender, education background, specialty with eight passing rows, and the Pedagogy row). Rows sealed: 4. Three returned REPRODUCED_CLEAN. One (`chk-t4-pedagogy`) is a FINDING_CONFIRMED discrepancy with severity tier3_minor_rounding.

The Table 4 blocks each partition the 466 respondents exactly. The printed counts add to 466 in every block: gender 102 + 364, education 14 + 446 + 5 + 1, and specialty 12 + 116 + 292 + 4 + 11 + 14 + 13 + 3 + 1.

Rows that miss: the Pedagogy row. The count 11 gives 2.3605 percent, which rounds to 2.4 at one decimal. The printed value is 2.3.

Rows near a threshold: the Education row for College prints 3 at integer precision (14/466 = 3.004 percent). The Specialty rows 3 (0.6) and 1 (0.2) sit within rounding.

Table 7 to Table 9 adjusted R-squared: all seven models were recomputed from the printed R-squared, n = 466 and the number of predictors. Each printed adjusted value lies in the range that rounding of R-squared allows. For example, R-squared 0.036 with three predictors gives 0.0292 to 0.0302 against a printed 0.029. As a further check, regressions rebuilt from the Table 6 correlations give R-squared values of 0.036, 0.424, 0.027, 0.313, 0.248 and 0.453, which match the printed values.

Table 6 correlation matrix: the precheck flagged this matrix as not positive semi-definite. That flag came from reading the printed lower-triangular layout as a full matrix. With the entries placed in their printed positions, the matrix has minimum eigenvalue 0.330 and is positive semi-definite. No check is sealed on it. One star is missing under the table's own footnote: Gender with Specialty is r = 0.0865, which at n = 466 gives a two-sided p of 0.062, below the footnote level of p < 0.1. The table prints no p-value and no sample size for the correlations, and no kernel mode tests a star without a printed p, so this is reported and not sealed.

Significance stars in Table 9, Model 2, Network intensity: the printed coefficient 0.126 has t = 1.649 with no star. At the residual df of an OLS fit with six estimated parameters (df = 460), the two-sided p is 0.0998, which is below the footnote threshold of p < 0.1 for one star. At df 300 the p is 0.1002 and at df 100 it is 0.1023, so the star decision depends on the degrees of freedom. The paper states that robust regression was used and does not state its degrees of freedom. Not sealed: the decision is not deterministic from the printed values, and no kernel mode takes a star-level decision without a printed p-value. The stars for the other coefficients in Tables 7 to 9 agree with the printed t values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Pedagogy row, the printed value implies no integer count. With denominator 466, a printed 2.3 percent requires a count between 10.49 and 10.95. The printed count 11 gives 2.36 percent. The printed count and the printed percentage therefore disagree, and the sum of the Specialty block (466) is unaffected.

Sensitivity: the one-decimal rounding interval for 2.3 is 2.25 to 2.35. The exact value 2.3605 lies 0.0105 above the upper edge. Under truncation the value would print 2.3, but truncation does not reproduce the other rows of the same table: Economics 116/466 = 24.8927 percent is printed 24.9, and Management 292/466 = 62.6609 percent is printed 62.7. Rounding is the convention the table otherwise follows.

Printed values: all counts, n = 466 and the percentages in Table 4. Derived values: sums, the exact percentages, the p-values from t statistics, the eigenvalues of the correlation matrix, and the adjusted R-squared bounds. Values read from figure images: none.

## Falsification Checks & Alternative Explanations

Alternative denominators: the Specialty counts add exactly to 466, so 466 is the only denominator consistent with the partition. No alternative denominator reproduces 2.3 for count 11.

Alternative rounding: truncation (discussed above) is ruled out by sibling rows. Half-even rounding does not change 2.3605.

Correlation matrix: the flagged non-positive-semidefinite result is a reading artifact of the lower-triangular print. It does not count as a finding.

Regression stars: the Network intensity star is the only star disagreement found in Tables 7 to 9. The missing star in Table 6 is described above. It is not sealed, for the reasons given above. The star decision does change with the degrees of freedom: p is 0.0998 at df 460 and 0.1002 at df 300, so it sits on the 0.1 threshold. This is the unstated-df case and is reported, not sealed.

Text claim on model fit: the discussion of Table 9 says "the correction R2 increased from 0.248 to 0.453". Those are the table's plain R-squared values; its adjusted values are 0.240 and 0.445. For Tables 7 and 8 the text quotes the adjusted values and calls them "revised R2". The paper does not define "correction R2", so the two labels cannot be shown to name the same quantity, and this is reported, not sealed. The increase is 0.205 either way.

Text claim on business courses: the methods say the sample limited business-course students to "around 60%". Table 4 prints Management at 62.7 percent and Economics at 24.9 percent, so business-course share depends on which specialties are counted. Management alone is 62.7 percent and Management plus Economics is 87.6 percent. The paper does not define which specialties count, so this is not sealed.

## Limitations & Scope of Verdict

Scope: the sealed checks cover the Table 4 sample-composition blocks only. Regression coefficients in Tables 7 to 9 were checked for star levels and for adjusted R-squared, not for full re-estimation, because the raw survey data are not public. The Cronbach alpha and KMO values in Tables 1 to 3 were not recomputable from the printed information. The mediation effect is not recomputed.

Verdict: FINDING_CONFIRMED on one tier3 minor rounding discrepancy in a sample-composition cell, which does not affect the headline regression findings. The overall verdict is a finding of rounding, not of a change in any reported regression result.
