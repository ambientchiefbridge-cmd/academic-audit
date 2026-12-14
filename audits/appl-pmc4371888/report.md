# Audit Report: Broad blockade antibody responses in human volunteers after immunization with a multivalent norovirus VLP candidate vaccine: immunological analyses from a phase I clinical trial.

- Work ID: `appl-pmc4371888`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1001807`
- PMCID: `PMC4371888`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

This audit covers Table 2 of a PLoS Medicine report (2015) on immunological analyses from a phase I trial of a multivalent norovirus virus-like particle vaccine. The canonical source is the PMC JATS XML record listed below. The trial registration NCT01168401 was retrieved as a second snapshot source. Only its dates were used, in the registration review.

- `pmc_pmc4371888` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4371888&retmode=xml` (SHA-256: `52f9c9e7eb6b7e9ccee7d987ddbf702c0aebee53f5162af09f27c3d91f52f226`)
- `ctgov_nct01168401` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01168401` (SHA-256: `9ec6951d6a8c876a2408566f27bebf38f48864428597549c70dd0f6e76dda094`)

The article contains two tables and twelve figures. Table 2 reports demographics for Cohort A by dose group. The printed group sizes are 10 (Group A1), 10 (Group A2), 10 (Group A3), 9 (Group A4) and 9 (Placebo), with an All Participants column of 48. The manuscript states that Group A3 (50/50 micrograms of VLP vaccine) was the group studied. The precheck scanner returned no statistical-test candidates for this paper, so the statistical sentences of the article text were read directly and not taken from the scanner output.

The registry record gives a first submission date of 2010-07-21 and a study start date of 2010-09-03, so the registration preceded enrollment on the dates shown. The record was last updated on 2018-11-23, which is 2,152 days after the printed primary completion date of 2013-01-01 (derived). This post-completion update is recorded here and is not counted as a finding.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, percentages, group sizes and summary statistics in Table 2. The table footnote states the convention used: "Data are given as n (percent), except for age data." The methods quote used for every check is: "50% of the mAb binding (EC 50 ) determined as described above for EIAs. Statistical Analysis Statistical analyses were done using GraphPad Prism 6.02 and SAS (version 9.3) unless otherwise noted. For serum IgG and blockade Ab titers, geometric mean"

The rows checked were the gender rows (Male and Female), the ethnicity rows, the saliva secretor status rows, the blood type rows, and the age row. The age row reads: "Age Mean (standard deviation) 33 (9) 31 (11) 31 (8) 32 (9) 33 (13) 32 (10)". Each check cites its own table locator in proof.json, and every locator was produced by `desk.py quote` against the cached XML.

## Deterministic Forensic Verification

Five checks were run and all five reproduced.

- chk-1 (gender, `contingency`): The Male row sums to 13 and the Female row sums to 35, matching the printed row totals of 13 and 35. The group column totals 10, 10, 10, 9 and 9 match the printed group sizes. Every printed group and All Participants percentage reproduces at zero decimals. Derived exact values include 13/48 = 27.08 (printed 27) and 35/48 = 72.92 (printed 73).
- chk-2 (ethnicity, `contingency`): The Non-Hispanic row sums to 46 and the Hispanic row sums to 2, matching the printed totals. Derived values: 46/48 = 95.83 (printed 96) and 2/48 = 4.17 (printed 4).
- chk-3 (saliva secretor status, `contingency`): The Positive row sums to 38 and the Negative row sums to 10, matching the printed totals. Derived values: 38/48 = 79.17 (printed 79) and 10/48 = 20.83 (printed 21).
- chk-4 (blood type, `contingency`): The A, B, O and AB row totals of 16, 3, 25 and 4 sum to 48 and match the printed totals. Derived values: 16/48 = 33.33 (printed 33), 3/48 = 6.25 (printed 6), 25/48 = 52.08 (printed 52) and 4/48 = 8.33 (printed 8).
- chk-5 (age, `table_ratio_and_subgroup`, subgroup weighted-mean and pooled SD conservation): The n-weighted mean of the five subgroup means is 1535/48 = 31.979 (derived), which rounds to the printed 32. Treating the printed subgroup means and standard deviations as exact, the pooled standard deviation is 9.71 (derived), which rounds to the printed 10. The kernel's feasible range for the total standard deviation, allowing for the integer rounding of the subgroup inputs, is 9.1985 to 10.2344, and it contains the printed 10.

Printed values are the counts, percentages, group sizes, row totals and age summaries in Table 2 as they appear in the XML table. Derived values are the sums, exact ratios, weighted means and standard deviations recomputed for this audit. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the stages of the audit: the source anchors, the kernel checks, and the verdict. It does not encode any result beyond the verdict stated above.

Percentage resolution depends on group size. In a group of 10, one person is 10.0 percentage points (derived). In a group of 9, one person is 11.1 percentage points (derived). Each printed group percentage therefore fixes its count to one value at the printed precision, and every printed percentage in chk-1 through chk-4 is consistent with exactly the count printed beside it.

For each printed integer percentage, the exact value from the count and denominator lies within half a unit of the printed value. The kernel's rounding variants accepted every printed percentage in the four contingency checks, and it reported no anomalies.

For the age row, the printed subgroup means are integers, so each could lie up to 0.5 units above or below its printed value. Shifting one group mean by 0.5 moves the n-weighted total mean by 0.104 points for a group of 10 and by 0.094 points for a group of 9 (derived). The feasible range for the weighted total mean is 31.479 to 32.479 (derived, from the integer rounding of all five subgroup means together). Intersecting this with the values that round to the printed 32 (31.5 up to but not including 32.5) leaves 31.5 to 32.479. The reproduced value of 31.979 lies inside that range.

The unweighted mean of the five subgroup means is exactly 32.0 (derived). The printed all-participant mean of 32 therefore does not distinguish a weighted mean from an unweighted mean of the group means in this table.

## Falsification Checks & Alternative Explanations

Alternative explanation one is that the percentages use a different denominator than the printed group sizes. The printed group sizes reproduce every printed group column total, and the printed percentages reproduce at those denominators. A different denominator would change the percentages, for example 3 of 9 gives 33.3 rather than the printed 30 for a group of 10 (derived). The footnote convention of n (percent) is consistent with the denominators used.

Alternative explanation two is that the All Participants column comes from a larger or different sample than the group columns. The five group sizes sum to 48 (derived), which matches the printed All Participants n of 48. The row totals for each variable also sum to 48 in every contingency check, so the table does not imply any additional participants.

Alternative explanation three is that the printed age summary was computed from group means instead of individual ages. The weighted and unweighted means of the group means coincide at 32.0 in this table, so the mean check cannot separate the two. The pooled standard deviation check uses the within-group and between-group components and is consistent with the printed value of 10. The table alone cannot determine how the all-participant summary was computed.

Discrepancies seen but not counted:

- Results text, GI.1 comparison: "t25 = 4.795, p = 0.038". Read as a t statistic, the two-sided p for 4.795 with 25 degrees of freedom is about 6.3 x 10^-5 (derived). Read as an F statistic with 1 and 25 degrees of freedom, the upper-tail p is 0.0381 (derived), which matches the printed 0.038. The same pattern holds for the other cartography statistics in the Results: "t43 = 9.327, p = 0.0039" gives F(1, 43) p = 0.0039, and "t22 = 7.517, p = 0.011" gives F(1, 22) p = 0.0119 (derived), consistent with a truncated 0.011. The printed values are therefore internally consistent if the label t denotes an F (squared t) statistic. The Methods state an ad hoc Bonferroni threshold of 0.05 divided by the number of tests within a time point, and the text gives a cutoff of 0.0166 for one family, so the statement that p = 0.038 does not reach corrected significance is consistent with the printed p. This is recorded as a labelling issue and not counted.
- Results text, day 180 subgroup comparison: "t43 = 4.277, p = 0.045". Read as F(1, 43), the p is 0.0447 (derived), matching the printed 0.045. It is recorded with the item above and not counted.
- Results text: "51 out of 57 (89.5%)". The derived ratio is 51/57 = 89.47, which prints as 89.5. This reproduces. No table of these counts is printed, so it is not used as a check.
- Results text: the generalized estimating equation relative-risk values of about 2.6 and 3.1 are not recomputable from printed values, because the model outputs are not printed in a table.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers five table-level arithmetic checks on Table 2 and nothing else. It does not assess the immunological assays, the geometric mean titers and fold rises shown in the figures, the generalized estimating equation models, the multidimensional scaling analyses, or the conclusions of the paper.

No figure image was read, so no value in this report was taken from a figure. The six supplementary files were not retrieved, including the S1 Table of cartography distances, so the pairwise distance analyses could not be rebuilt. The citation-level check for the references returned an HTTP 429 response and was not run. The registration record was used only for its dates.

The subfield metadata inherited from the scaffold reads "Economics," which does not match the clinical virology subject of this article. The metadata was not changed in this bundle and is noted here for the maintainers.
