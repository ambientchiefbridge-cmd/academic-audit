# Audit Report: Association between the COVID-19 outbreak and opioid prescribing by U.S. dentists.

- Work ID: `appl-pmc10621808`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0293621`
- PMCID: `PMC10621808`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc10621808` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10621808&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The target is a cross-sectional analysis of IQVIA Longitudinal Prescription Database dispensing records from 2016 to 2022. It reports monthly dental opioid dispensing rates per 100,000 U.S. individuals and fits linear segmented regression models with a break at June 2020, using Newey-West standard errors. The main sample after exclusions contains 81,189,605 prescriptions for 53,182,495 patients. Table 1 gives yearly patient counts and percentages by age group, sex, method of payment and census region. Table 2 gives segmented-regression coefficients with 95 percent intervals for the overall series and for subgroups, along with cumulative excess prescriptions. The text states that the database is not projected to national totals and covers 92 percent of retail prescriptions.

The cached JATS XML contained Tables 1 and 2, one main figure and the supplementary figure and table captions. The supplementary files (S1 Fig to S7 Fig and S1 Table to S3 Table) were not in the cache and were not audited. Figure 1 is an image and no value was read from it.

## Audited Claims & Verbatim Quotes

The audit covered four checks, each tied to a printed count or interval that can be recomputed without the underlying prescription data:

1. Table 1, sex rows: male, female and unknown patient counts for each year, with the printed yearly totals.
2. Table 1, census-region rows: Northeast, Midwest, South and West patient counts for each year, with the printed yearly totals.
3. Table 2, all-prescriptions level change in June 2020: printed 31.4 with 95 percent interval 19.3 to 43.5. The text reports the same interval.
4. Table 2, all-prescriptions change per month after June 2020: printed -2.1 with 95 percent interval -2.6 to -1.6. The text reports the same interval.

The methods sentence used for the regression checks reads: "Using an interrupted time series design, the authors fitted linear segmented regression models assessing for abrupt slope or level changes in the monthly dental opioid dispensing rate." The sentence used for the count checks describes the database as "a prescription-level database representing 92% of prescriptions dispensed from U.S. retail pharmacies across all payers, including cash." Each source locator was generated with the quote tool against the cached JATS XML.

## Deterministic Forensic Verification

Values are labelled as printed (taken from the paper), or derived (computed by the audit). The regression checks use the printed interval as given, and derived values are the interval midpoint and the inferred standard error (interval width divided by 3.92). The count checks sum the printed cells within each year and compare the sums with the printed yearly totals.

All four checks returned REPRODUCED_CLEAN. The sex rows sum exactly to the printed patient totals in each of the seven years; for 2016 the derived sum is 12,314,344, matching the printed total. The census-region rows sum exactly to the same totals in each year. For the all-prescriptions level change, the printed interval 19.3 to 43.5 has a derived midpoint of 31.40, matching the printed 31.4. For the post-June-2020 slope, the printed interval -2.6 to -1.6 has a derived midpoint of -2.10, matching the printed -2.1.

Additional arithmetic was verified but not counted as checks. The post-June-2020 slope equals the pre-period slope plus the printed slope change, within rounding bounds, for all 18 rows of Table 2 (overall, age groups, sex, census regions, payment methods and prescriber types). For the overall series, -3.9 plus 1.8 equals -2.1. The cumulative excess of 6,050,918 with a printed 32.0 percent implies an expected count of 18.88 to 18.94 million and an observed count of 24.93 to 24.99 million, consistent with the text's 18.9 million, 25.0 million and 6.1 million.

Discrepancies that were seen but not counted:

- Table 1, age-group rows. In each year the five age groups sum to less than the printed patient total, by 198,351 in 2016 (1.61 percent of the total) and by 99,215 in 2020 (1.49 percent). Across all seven years the shortfall ranges from 1.45 to 1.68 percent of the total. The table has no unknown-age row, although the sex rows include one. The gap is therefore an undisclosed exclusion or a missing category, which the rules place outside the counted findings, and it is reported here for the record.
- Table 2, prescriber-type rows and the subgroup cumulative-excess percentages (for example 1430.3 percent for ages 0 to 11) cannot be checked, because the expected counts for each subgroup are not printed.
- Table 2, female post-period slope. The identity gives -2.6 against a printed -2.5. The rounding range covers both values, so this is not a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed overall coefficients and the identity linking them. The pre-period slope of -3.9 per month, plus the printed slope change of 1.8, gives the post-period slope of -2.1 per month. This identity holds within the rounding range of each printed value.

For the counts, a counterfactual was computed for the age-group gap. The printed shares of the named age groups use the printed yearly total as denominator, so a separate unknown-age category of 198,351 patients in 2016 would account for the gap in the age rows without altering any printed share. Without such a category, the five age rows account for 98.39 percent of the 2016 patient total.

For the interval checks, a counterfactual was computed for the inferred standard error. A standard error of 6.17 would reproduce the printed interval for the level change. No standard error is printed, so this value is derived and not verified against a printed value. The Newey-West lag count is not reported, so the interval width cannot be matched to a specific standard error, and the checks test only the internal consistency of each printed interval.

## Falsification Checks & Alternative Explanations

The methods sentence used for the regression checks is quoted above. The sentence used for the count checks describes the 92 percent coverage of the prescription database. Alternative explanations were considered for the age-group shortfall. It could reflect patients with missing or invalid age that the paper does not disclose, a category dropped in table preparation, or a denominator that differs from the printed total. The paper states the exclusions for missing dosing data and for March to May 2020, but it does not state an age exclusion, so the cause cannot be determined from the printed values. The sex and census-region rows reconcile exactly, which makes an error in the printed total less likely than a missing age category.

For the interval checks, the alternative is that the printed intervals were computed with a different variance estimator or a different degrees-of-freedom convention. This would change the width of the interval, not its symmetry about the point estimate, and the symmetry checks above are consistent with the printed values. The checks do not test the Newey-West standard errors, whose lag selection is not reported.

## Limitations & Scope of Verdict

The verdict covers four printed-value checks: two count-margin checks on Table 1 and two interval-containment checks on Table 2. It does not cover the supplementary tables, the supplementary figures, the figure images, the subgroup cumulative-excess expected counts, or the MME and days-supplied models. The prescription data were not available, so no model was re-estimated. The REPRODUCED_CLEAN verdict means that the four checks agree with the printed values. It does not assess the interpretation of the post-June-2020 slowdown, which the paper itself treats as warranting further investigation, and it does not assess the causal reading of the COVID-19 association, which is a segmented-regression association with no comparison series.
