# Audit Report: Hesitancy in the time of coronavirus: Temporal, spatial, and sociodemographic variations in COVID-19 vaccine hesitancy.

- Work ID: `psyc-pmc8363184`
- Track: `psych-behavior`
- DOI: `10.1016/j.ssmph.2021.100896`
- PMCID: `PMC8363184`
- Journal: SSM - population health

## Target Work & Canonical Source Anchors

- `pmc_pmc8363184` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8363184&retmode=xml` (SHA-256: `47897013a1e795b48ce5cff9d0a7d3b3654895828842de8762efd1fd02c5fed2`)

The paper analyzes public microdata from the U.S. Census Bureau Household Pulse Survey (HPS) for data collection weeks 22 to 27 (January to March 2021). The abstract reports "443,680 respondents." The methods section (Section 3.1) describes an average of about 76,540 valid respondents per collection period, "resulting in 459,235 respondents across these six periods," followed by removal of "3% of cases that have missing data in the main outcome variables and covariates, resulting in 443,680 cases." The main text contains five tables and eleven figures. Table 1 is labeled as unweighted descriptive statistics with a header of N = 443,680. Tables 2 to 5 report multilevel logistic regression output with standard errors and significance stars.

The precheck found one supplement file, which was not retrieved and is not used by any check in this bundle. It found no trial registration identifiers, no retracted references, no linked code repositories, and no Crossref update notices for the target DOI. The reference-level citation check returned an HTTP 429 error, so reference integrity was not assessed.

## Audited Claims & Verbatim Quotes

The audited quantities are the analytic sample size and the Table 1 count and percentage distributions. The sample-size statements are quoted from the methods section: "further remove 3% of cases that have missing data in the main outcome variables and covariates, resulting in 443,680 cases." The Table 1 header reads "N = 443,680." The Table 1 gender and week rows read "Female 265,359 (60%)" and "Week 22 66,562 (15%)" in the extracted table text.

Each check uses the same methods quote as its falsification field, and the source locator for each check is the Table 1 table-wrap (`tbl1`) or the methods section containing the sample-size sentence. Every quote was produced by `python tools/desk.py quote`.

Values below are labeled by origin. Counts and percentages are printed in Table 1. Percentage-of-N values, sums, and rounding intervals are derived by the auditor from the printed counts and N. No value was read off a figure image.

## Deterministic Forensic Verification

Four Table 1 distributions were tested. Each was checked two ways: (a) the subgroup counts sum to the printed N with zero declared exclusions (`supplement_conservation`, `denominator_conservation`), and (b) each printed percentage reproduces from its count and N at its printed precision (`contingency`, `reported_percentages`). Eight checks were sealed, all with claimed verdict REPRODUCED_CLEAN.

| Distribution | Printed categories | Sum of counts (derived) | Gap to N = 443,680 | Printed percentages reproduced |
|---|---|---|---|---|
| Gender | Female 265,359; Male 178,321 | 443,680 | 0 | Yes (60, 40) |
| Race | White 332,449; Asian 20,956; Black 31,944; Hispanic 42,830; Other/Mixed 15,501 | 443,680 | 0 | Yes (75, 4.7, 7.2, 9.7, 3.5) |
| Education | Less than HS 9,582; HS 51,287; Associate/some college 143,655; Bachelor 128,062; Graduate 111,094 | 443,680 | 0 | Yes (2.2, 12, 32, 29, 25) |
| Week | 22 to 27: 66,562; 78,251; 74,586; 75,106; 75,335; 73,840 | 443,680 | 0 | Yes (15, 18, 17, 17, 17, 17) |

Rounding intervals were computed for each printed value. A printed value with d decimals implies an exact value in [printed minus 0.5 x 10^-d, printed plus 0.5 x 10^-d). For example, the printed Female share of 60% implies an exact share in [59.5, 60.5), and the derived share is 59.81%. The printed Hispanic share of 9.7% implies [9.65, 9.75), and the derived share is 9.653%, which is inside the interval. Every printed Table 1 percentage in the four distributions falls inside its interval. The printed hesitancy percentages (overall 13%, confidence 6.6%, complacency 2.6%, had COVID 11%, married 59%) also fall inside their intervals (derived: 13.499%, 6.574%, 2.558%, 11.230%, 58.987%).

Because each check is a denominator reconciliation with printed percentages that reproduce, the four distributions together satisfy the two-substantive-check minimum for REPRODUCED_CLEAN. No regression coefficient, interaction term, or R-squared value was recomputed. Table 2 through Table 5 print standard errors and stars only, without confidence intervals or t statistics, so those entries are not substantive under the runbook and were not sealed as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The one printed value that does not reproduce at its printed precision is the circumspection hesitancy share in Table 1, printed as 10.0% for 44,806 cases. The derived share is 44,806 / 443,680 = 10.0987%. The one-decimal rounding interval for the printed 10.0 is [9.95, 10.05), which corresponds to counts in [44,146, 44,590). The count 44,806 lies 216 cases above the upper end of that range, and the derived share misses the rounding interval by 0.0487 percentage points.

Using the kernel tolerance for one-decimal printing (a row flags only when derived and printed values differ by more than 2 x half-unit, which is 0.10 points), the derived and printed values differ by 0.0987 points, which does not exceed the tolerance. A row would flag only if the derived share exceeded 10.10%, which requires a count of at least 44,812 under this N. The count of 44,806 is six cases below that threshold. This discrepancy is therefore recorded here and is not counted as a finding.

Two alternative denominators were tested. With the pre-exclusion total of 459,235 respondents as the denominator, the same count gives 9.757%, which rounds to 9.8 and does not reproduce the printed 10.0. For the count of 44,806 to round to the printed 10.0 at one decimal, the denominator would have to lie in (445,831, 450,312]. No N in the paper falls in that range. The sensitivity analysis therefore does not identify a denominator under which the printed value reproduces.

Sample-size sensitivity: the methods describe removal of "3%" of 459,235 cases. The implied removal from the printed figures is 15,555 cases, or 3.387% (derived). Under integer rounding of 3%, the implied removal interval is [2.5%, 3.5%), which gives a retained N in (443,162, 447,754]. The printed N of 443,680 lies inside that interval. A literal removal of exactly 3% would instead give 445,458 cases, which differs from the printed N by 1,778 cases. This difference is recorded as a discrepancy and is not counted, because the printed "3%" is a rounded figure.

## Falsification Checks & Alternative Explanations

The denominator checks were tested against two benign explanations. First, a subgroup gap could arise from a small number of cases excluded from one variable only. The paper declares no such exclusion in Table 1, and the declared removal in the methods applies to the whole analytic sample. The check therefore used a declared exclusion of zero, and the zero gap indicates no unexplained difference. Second, a percentage mismatch could arise from a different rounding convention. Each printed percentage was tested against round-half-up at its printed precision and fell inside its interval, so no alternative convention is needed.

The Table 2 coefficients were not used as a check. Their significance stars are consistent with the printed standard errors across the entries inspected, but the rounding of both coefficients and standard errors to two decimals leaves the star levels compatible with more than one exact value, so the star-to-SE relation is not a substantive test. The Table 2 Overall column for Male shows a stray degree-sign glyph ("-0.13 degree ***"). This is a typesetting artifact and is recorded as a discrepancy only.

The marginal and conditional R-squared values in Table 2 satisfy conditional >= marginal in all four columns (for example 0.192 and 0.197 in the Overall column). This descriptive ordering was checked and is consistent, but it is not a forensic test and was not counted. Table 1 and Table 2 both print N = 443,680, which is consistent.

Reference integrity was not assessed because the citation-integrity lookup returned HTTP 429 (too many requests), and no retraction or registry lookup was completed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers eight denominator and percentage checks on the four Table 1 demographic and week distributions. It applies only to the printed counts and percentages, the printed N, and the rounding conventions of the printed precision. It does not cover the regression models in Tables 2 to 5, the interaction tests, the reported R-squared values, the weighting scheme of the Household Pulse Survey (Table 1 is labeled unweighted), the supplement file, or the reference list.

The circumspection share in Table 1 is recorded as a discrepancy that falls outside the printed rounding interval by 0.0487 points and within the kernel tolerance of 0.10 points. It is not a finding. The "3%" removal statement is recorded as a rounded figure consistent with the printed N under integer rounding. Neither item changes the verdict.

No intent or motive is inferred from any value in this bundle. The statements above describe only printed numbers, verbatim source text, and deterministic recomputation.
