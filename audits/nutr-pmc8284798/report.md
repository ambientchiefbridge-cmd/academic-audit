# Audit Report: Evaluation of neighborhood deprivation and store characteristics in relation to tobacco retail outlet sales violations.

- Work ID: `nutr-pmc8284798`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0254443`
- PMCID: `PMC8284798`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a 2021 PLoS One study of tobacco retail outlets (TROs) in Virginia, linking compliance-check sales-to-minor violations to store type and to census-tract deprivation through Bayesian index regression. The canonical source is the PMC JATS XML, retrieved from the NCBI efetch endpoint and pinned by SHA-256 in `source_snapshot.json`. The cached XML contains three tables and three figures and no supplement files. Precheck found no retraction, no expression of concern, no NCT identifier and no linked code repository. The citation-integrity lookup returned HTTP 429 and the external registry lookup returned HTTP 504, so neither external check was completed.

Rows run: four conservation checks drawn from Tables 1 and 2. Rows sealed: four. Rows released: none. Table 3 is a Bayesian regression table without test statistics and was not scored as a substantive check.

## Audited Claims & Verbatim Quotes

The primary cohort claim appears in the Results: "There were 15,766 compliance check visits to TROs in the time period 2012-2021." The same passage reports 1,535 violations and an overall violation percent of 9.74%. Table 1 is captioned "Counts of compliance check visits, sales to minor violations, and percent of visits with a sales violation by year and overall in 2012-2021." Table 1 has ten yearly rows, 2012 to 2021, and a Total row. Table 2 gives the same three quantities by store type across eleven rows, including a Missing row of 2,944 visits, and also ends in a Total row.

The methods section states the data sources as the Virginia Counter Tools database, Synar inspection data and the FDA Tobacco Retail Compliance Check Program. These sources define the counts in the two tables.

## Deterministic Forensic Verification

Printed values are the visit, violation and total counts and the printed percentages in Tables 1 and 2. Derived values are the row sums and the percentages recomputed as violations divided by visits.

- C01, Table 1 visits: 90 + 1,553 + 1,523 + 2,801 + 3,295 + 3,521 + 2,004 + 712 + 133 + 134 = 15,766, equal to the printed total. Pass.
- C02, Table 1 violations: 1 + 82 + 112 + 239 + 356 + 335 + 299 + 93 + 18 + 0 = 1,535, equal to the printed total. Pass.
- C03, Table 2 visits, Missing row included: 15,766, equal to the printed total. Pass.
- C04, Table 2 violations, Missing row included: 1,535, equal to the printed total. Pass.

Sibling variables: both count columns of both tables were run, so every partition in the two tables was checked. No sibling failed.

Percentages: all 23 printed percentages (ten yearly values and a total in Table 1, eleven store-type values and a total in Table 2) were recomputed outside the kernel. Every value agrees with its printed two-decimal figure within the half-unit tolerance of 0.005 points. The largest gaps are 0.0047 points (Convenience Store: derived 10.3347, printed 10.33), 0.0046 points (Bar or Restaurant: derived 8.4746, printed 8.47), 0.0043 points (2017: derived 9.5143, printed 9.51) and 0.0042 points (2016: derived 10.8042, printed 10.80). These sit near the rounding bound and are not discrepancies. Using twice the half-unit (0.01 points) as the flag threshold, no row would flag.

Text agreement: the text says 2016 and 2018 to 2020 exceed the overall rate. Table 1 agrees (10.80, 14.92, 13.06, 13.53 against 9.74). The text names convenience stores, tobacco shops, vape shops and other stores as above average. Table 2 agrees (10.33, 11.32, 10.56, 15.03). The Hookah Lounge row (1 violation in 10 visits, 10.00%) is also above the overall rate, but the text does not name it. This is an omission and is not counted as a numeric discrepancy.

Table 3, not counted: the odds ratios and 95% credible intervals carry no test statistic or p value. Log-scale midpoints of the intervals fall within 2.5 percent of the printed estimates, the largest gap being the crude Vape Shop estimate (printed 1.00, midpoint 0.975). The estimate type (posterior mean or median) is not stated, so these were not scored. The spatial column is missing for twelve terms in the cached JATS, so those rows could not be checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the same 15,766 visits and 1,535 violations partitioned two ways, by year and by store type. Each partition sums to its printed total, so no counterfactual change is needed to reconcile the tables. Changing any single printed count would break the sum of its own partition.

Rounding sensitivity: counts are integers and carry no rounding bound. For the percentages, the derived value lies within 0.005 points of each printed value. The kernel flag threshold of twice the half-unit is 0.01 points, which no row exceeds.

Derived bounds for the text claims (not counted): a printed OR of 1.03 has rounding bounds of 1.025 to 1.035. Its 4-unit power lies between 1.104 and 1.148, which contains the stated 1.12. Its 9-unit power lies between 1.249 and 1.363, which contains the stated 30 percent increase. The crude-model weights for the deprivation index (0.17, 0.30, 0.20, 0.12, 0.21) sum to 1.00.

## Falsification Checks & Alternative Explanations

The methods quote in the bundle records the data sources, as above.

Alternative one: the Missing store-type row is outside the denominator. Excluding it would leave 12,822 visits and 1,246 violations, which do not match the printed totals of 15,766 and 1,535. The printed totals therefore include the Missing row, and the checks are stated that way.

Alternative two: the totals of 15,766 and 1,535 appear in both tables, so C01 and C03 both test the visit total, and C02 and C04 both test the violation total. Each table is a separate partition, so each was counted separately. If a reader counts the partitions by printed statistic instead, two distinct statistics remain, visits and violations, which still satisfies the two-check minimum for REPRODUCED_CLEAN.

Alternative three: the regression results are not consistent with the counts. This is not tested here. Bayesian intervals lack the test statistics needed for a deterministic recomputation, so no inference about the models is made.

Discrepancies seen but not counted: the spatial column absence in Table 3 and the unnamed Hookah Lounge row described above. Neither is a numeric mismatch in a checked partition.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers only the arithmetic of the count partitions in Tables 1 and 2 and the printed percentages in those tables. It does not test the Bayesian models, the credible intervals, the DIC and pD values, the spatial random-effects specification, the MCMC settings or the Geweke convergence statements. No supplement was available, and the TRO-level records are not in the cache, so the printed counts cannot be traced to source records. The three figures were not read, so no value in this report was read off a figure image. The citation-integrity and registry lookups did not complete. The verdict says nothing about whether the regression findings are correct.
