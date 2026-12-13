# Audit Report: Salary delays among public sector primary care workers: evidence from facility surveys across 16 low- and middle-income countries.

- Work ID: `appl-pmc12699552`
- Track: `applied-econ`
- DOI: `10.1136/bmjgh-2024-017742`
- PMCID: `PMC12699552`
- Journal: BMJ global health

## Target Work & Canonical Source Anchors

- `pmc_pmc12699552` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12699552&retmode=xml` (SHA-256: `6c608883791cfb32b9cf9cfa0b2e487b69d3709feb26263533b1f5e181fa5bbc`)

The target is a 2025 article in BMJ Global Health that pools World Bank Service Delivery Indicators and Health Results-Based Financing facility surveys from 16 low- and middle-income countries, fielded between 2010 and 2018. The abstract reports 22,003 primary care workers from 8,301 public facilities. The audited source is the JATS XML full text for PMC12699552, cached as anchor `pmc_pmc12699552`.

Precheck found two tables, three figures and one supplemental file. It found no trial registration identifiers and no retracted references. The reference-level citation lookup returned HTTP 429, so citation integrity was not assessed.

The scope of this audit is Table 2 (self-reported reasons for salary delay across five RBF rounds) and the four coefficients with printed 95% confidence intervals in the RBF subsample results: salary satisfaction, motivation, unauthorised absenteeism and outside employment. Table 1 (demographics) was read, and its row sums were recomputed by arithmetic, but no forensic check type in the kernel accepts percentage-only rows. Those arithmetic results are recorded below as notes and are not counted as checks.

Each value is labelled as printed (read from the table or text), derived (computed from printed values by arithmetic), or read off a figure image. No figure image was used.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the Table 2 block, which prints the lack-of-funds and administrative-issue percentages and the survey sizes (printed) for CAR 2012, Cameroon 2012, Gambia 2014, Nigeria 2017 and Tajikistan 2014. The source locator is the table block `table-wrap[@id='T2']` in the JATS XML. The survey sizes printed in the table's Total row are 257, 57, 9, 1,662 and 216.

Claim 2 is the methods statement on how reasons were coded. The methods say that one main reason was typically recorded per worker, and that multiple reasons were recorded in two survey rounds when cited. The paper does not name those two rounds.

Claim 3 is the methods statement on units. The linear probability coefficients are absolute differences on a 0-1 scale, and the paper says to multiply by 100 to interpret them in percentage points. The standard errors are clustered at the facility level.

Claim 4 is the set of four RBF-subsample coefficients, as printed in the results and abstract (section s3 of the XML):

| Outcome | Estimate (pp, printed) | 95% CI (pp, printed) |
| --- | --- | --- |
| Salary satisfaction | -3.1 | -5.7 to -0.5 |
| Motivation | -4.6 | -7.0 to -2.3 |
| Unauthorised absenteeism | +1.9 | +0.3 to +3.5 |
| Outside employment | +5.6 | +2.5 to +8.6 |

## Deterministic Forensic Verification

Check chk-1 (`contingency`) covers Table 2 for the three RBF rounds that report a single reason per worker: CAR 2012, Cameroon 2012 and Gambia 2014. Each printed percentage was converted to an integer count out of the printed survey size. Exactly one integer count reproduces each of the 18 printed cells at one decimal place with half-up rounding (derived). The counts are CAR 2012: 157, 33, 0, 14, 24 and 29 (sum 257); Cameroon 2012: 7, 25, 0, 0, 2 and 23 (sum 57); Gambia 2014: 1, 3, 0, 0, 0 and 5 (sum 9). The three columns therefore reconcile exactly to the printed survey sizes (derived). The three columns together total 323 (derived).

Checks chk-2 to chk-5 (`regression_consistency`) test each printed estimate against its printed 95% interval. Each printed estimate lies inside its interval. The midpoint of each printed interval was compared with the printed estimate, allowing for rounding of the interval endpoints (derived). For salary satisfaction the midpoint is -3.1, which equals the estimate. For unauthorised absenteeism the midpoint is 1.9, which equals the estimate. For motivation the midpoint is -4.65, and the range of midpoints allowed by endpoint rounding (-4.70 to -4.60) overlaps the range allowed for the printed estimate (-4.65 to -4.55) over -4.65 to -4.60. For outside employment the midpoint is 5.55, and the allowed range (5.50 to 5.60) overlaps the estimate range (5.55 to 5.65) over 5.55 to 5.60. No standard error, t-statistic, degrees of freedom or p-value is printed for these four coefficients, so these checks do not test significance levels.

Two columns of Table 2 were not counted as checks. For Nigeria 2017 the printed percentages sum to 117.2 (derived), and the integer counts that reproduce each printed value sum to between 1,946 and 1,949 against a printed size of 1,662 (derived). For Tajikistan 2014 the printed percentages sum to 117.6 (derived), and the counts sum to 254 against a printed size of 216 (derived). Both columns exceed 100 percent. This pattern matches the methods statement about multiple reasons in two survey rounds, but the paper does not identify which rounds those are.

Table 1 row arithmetic (derived): for every country-year row with all categories printed, the age, education and cadre blocks each sum to between 99.9 and 100.1. The exception is the Senegal 2010 education row, which sums to 69.8. The Total row sums to 100.0 in each block.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No finding is claimed, so no counterfactual summary is produced. The diagram shows the path used for chk-1 (printed percentages, then integer counts that sum to the printed sizes) and the path used for chk-2 to chk-5 (printed estimate, printed interval, midpoint comparison).

The sensitivity bounds that were computed are the rounding bounds given above. For Table 2, each printed percentage in the three single-reason rounds admits exactly one integer count, so no alternative count reproduces the printed values. For the four coefficients, the rounding bounds on the midpoints are as stated. The bounds for the Nigeria and Tajikistan columns were computed only to show the size of the excess over 100 percent. They are not used to support a verdict.

## Falsification Checks & Alternative Explanations

The first alternative considered is multi-response coding. The methods state that multiple reasons were recorded in two survey rounds. This would explain the Nigeria and Tajikistan columns, which exceed 100 percent, and it is consistent with the rest of the table. It is not counted as a finding.

The second alternative is the denominator. The printed survey sizes reconcile exactly to integer counts for the three single-reason rounds. That supports the consistency of the printed percentages and sizes. It does not establish which population the denominator refers to, and that population was not verified.

Discrepancies seen but not counted:

1. Senegal 2010 education (Table 1). The three printed education categories sum to 69.8 (derived), leaving 30.2 points unassigned. The table notes list missing education for Kenya 2012 and Uganda 2013 but not for Senegal. This may reflect a category omitted from the printed table or undisclosed missingness. The cause cannot be established from the printed material, so this is not counted.
2. Unexplained reasons (text versus Table 2). The text says that nearly 40 percent of workers in Gambia and Nigeria did not know the reason. Table 2 prints 55.6 percent (Gambia) and 51.0 percent (Nigeria) in the unexplained row. The 39.7 percent figure in the delay-over-one-month column matches the 40 percent wording more closely. This is a text-to-table mismatch that is not counted.
3. Performance and withheld salary (text versus Table 2). The text says that over 85 percent of workers citing these reasons had delays under one month. The printed over-one-month value for performance is 15.8 percent, which implies 84.2 percent under one month (derived). The difference is 0.8 points and is not counted.

## Limitations & Scope of Verdict

Only printed values from the JATS XML were used. The supplemental appendix, including tables A5 to A8 and the model specifications in appendix 2.1, was not read. The precheck counted one supplemental file, which was not opened.

The regression checks test whether each printed estimate lies in its printed interval and whether the interval midpoint agrees with the estimate within rounding. They do not refit the models, which requires the microdata. The Table 2 reconciliation uses the printed survey sizes, and the population behind each percentage was not verified.

Figures 1 and 2 were not used. Table 1 arithmetic is recorded as a note and not as a check. Citation integrity was not assessed because the reference lookup returned HTTP 429.

The verdict REPRODUCED_CLEAN covers the five checks listed in proof.json and applies to the printed values only. It does not address the pooled prevalence of 37 percent, the causal interpretation, or the fixed-effects specification, because those cannot be recomputed from the printed values.
