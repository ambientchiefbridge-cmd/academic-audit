# Audit Report: A national cohort study (2000-2018) of long-term air pollution exposure and incident dementia in older adults in the United States.

- Work ID: `ml-pmc8604909`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-021-27049-2`
- PMCID: `PMC8604909`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc8604909` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8604909&retmode=xml` (SHA-256: `8dacbf8e1de6bfe63349bbe3687c41ee2536e2e304c73c9910596d3a1ac576ad`)

The target is a 2021 cohort study that built two US Medicare cohorts of people aged 65 and older from 2000 to 2018. The dementia cohort has N = 12,233,371 people and 2,025,130 events. The Alzheimer's disease (AD) cohort has N = 12,456,447 people and 804,668 events. Both cohorts were drawn from the Medicare denominator file and the Medicare Chronic Conditions Warehouse, with a 5-year clean period before follow-up began. The main exposures are annual PM2.5, NO2 and warm-season O3, and the reported outcomes are hazard ratios from stratified Cox models.

The cached JATS XML contains one table (Table 1, descriptive statistics), four figures and three supplement files. The precheck found no retraction, no expression of concern, no PubPeer or public-scrutiny notice, and no retracted references. A preprint exists at `10.21203/rs.3.rs-514522/v1`, and no newer published version was found. The precheck citation lookup returned an HTTP 400 error, so the reference-integrity lead is unresolved and was not used for any finding. The supplement files and the Source Data file were not opened.

## Audited Claims & Verbatim Quotes

The only tabular data in the source is Table 1. The verbatim table block used as the source locator for every check reads, in part: "Number of the total population 12,233,371 100 12,456,447 100" followed by the age, sex, race and Medicaid rows, each with a count and a printed percentage per cohort. The full block was extracted with `desk.py quote` and is the `verbatim_quote` for checks chk-1 through chk-8.

The methods sentence that identifies the source of the partition variables reads: "Individual-level age at entry, sex, race, and Medicaid eligibility were obtained from the Medicare denominator file." It is the `methods_quote` for each check.

The results text states that there were 12.2 and 12.4 million people in the dementia and AD cohorts, and that 16.6% of the dementia cohort developed dementia. These claims were recomputed from the table counts in the Deterministic Forensic Verification section below.

## Deterministic Forensic Verification

Rows run: 8 (`supplement_conservation`, mode `denominator_conservation`). Rows sealed: 8 (chk-1 through chk-8). Each row tests whether the printed subgroup counts for one variable sum exactly to the printed cohort total, and whether each printed percentage reproduces within the half-unit of its printed rounding (0.05 percentage points at one decimal). Every printed count and percentage below is taken from Table 1. Every derived sum, difference and percentage was computed by the auditor from those counts.

| Check | Cohort (printed N) | Variable | Subgroup counts (printed) | Sum minus N (derived) | Derived % vs printed % |
|---|---|---|---|---|---|
| chk-1 | Dementia (12,233,371) | Age at entry | 9,597,788 + 2,635,583 | 0 | 78.46 vs 78.5; 21.54 vs 21.5 |
| chk-2 | Dementia (12,233,371) | Sex | 5,023,879 + 7,209,492 | 0 | 41.07 vs 41.1; 58.93 vs 58.9 |
| chk-3 | Dementia (12,233,371) | Race | 11,023,202 + 649,081 + 561,088 | 0 | 90.11 vs 90.1; 5.31 vs 5.3; 4.59 vs 4.6 |
| chk-4 | Dementia (12,233,371) | Medicaid | 800,139 + 11,433,232 | 0 | 6.54 vs 6.5; 93.46 vs 93.5 |
| chk-5 | AD (12,456,447) | Age at entry | 9,734,481 + 2,721,966 | 0 | 78.15 vs 78.1; 21.85 vs 21.9 |
| chk-6 | AD (12,456,447) | Sex | 5,107,942 + 7,348,505 | 0 | 41.01 vs 41.0; 58.99 vs 59.0 |
| chk-7 | AD (12,456,447) | Race | 11,214,287 + 666,619 + 575,541 | 0 | 90.03 vs 90.0; 5.35 vs 5.4; 4.62 vs 4.6 |
| chk-8 | AD (12,456,447) | Medicaid | 852,499 + 11,603,948 | 0 | 6.84 vs 6.8; 93.16 vs 93.2 |

Sibling-variable coverage: for each cohort, all four Table 1 partitions (age, sex, race, Medicaid eligibility) were run, so no split was counted while a sibling split was left out. No sibling failed. Every partition sums exactly to its printed total, and every printed percentage lies within 0.05 of its derived value. The comorbidity rows (diabetes, hypertension, stroke, heart failure, no comorbidities) were not run as partitions because the table does not print their overlap, so they cannot be summed to a total. The air-pollutant rows are means with interquartile ranges, not counts, and were not used.

Rows that sit near a threshold: chk-7 (AD, Black) derived 5.3516% against the printed 5.4, a gap of 0.0484 points, which is inside the 0.05 half-unit but close to its edge. chk-5 (AD, age 65-74) derived 78.1481% against the printed 78.1, a gap of 0.0481 points, also close to the edge. No row exceeds 0.05 points. Under the kernel tolerance a row would be flagged only when the derived and printed values differ by more than 2 x 0.05 = 0.10 points, so none of the eight rows reaches the flag threshold.

Printed, derived and figure values: all counts and percentages above are printed in Table 1. All sums, differences, percentages, ratios and rounding windows are derived by the auditor. No value was read off a figure image.

Other derived values used in the report (not used as checks): the dementia events percentage reproduces, since 2,025,130 / 12,233,371 = 16.55% (printed 16.6). The AD events percentage reproduces, since 804,668 / 12,456,447 = 6.46% (printed 6.5). The AD-to-dementia event ratio is 804,668 / 2,025,130 = 39.7%, which matches the text's "~40%".

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Counts are exact integers, so a partition check has no rounding tolerance. If any one subgroup count changed by a nonzero integer, the sum would stop matching the total. The partitions as printed sum exactly, so no counterfactual count change is needed to reproduce the table.

For each printed percentage, the rounding window implies a range of counts that would print the same value. Those ranges were derived as N x (printed - 0.05) / 100 to N x (printed + 0.05) / 100. For example, the dementia age 65-74 row printed at 78.5% implies between 9,597,080 and 9,609,312 people, and the printed count of 9,597,788 lies inside, near the lower edge. The dementia race row for Other (printed 4.6%) implies 556,619 to 568,851, and the printed 561,088 lies inside. The AD race row for Other (printed 4.6%) implies 566,769 to 579,224, and the printed 575,541 lies inside. The range width is about 12,232 people for the dementia cohort and about 12,456 for the AD cohort, so a printed percentage alone cannot pin down a count within a few thousand people. These windows are derived values, not findings.

The sensitivity question for these checks is whether any alternative denominator would reproduce the printed percentages with a different total. The printed totals are stated in the table and in the text, and both agree (12.2 million and 12.5 million to one decimal, with the text's AD figure discussed below). No alternative total was needed.

The hazard-ratio results were not recomputed. The printed hazard ratios carry 95% confidence intervals but no standard errors, t statistics or p values, so a CI-containment test on them is not substantive under the runbook. For the record, the geometric midpoint of the printed AD PM2.5 interval (1.071 to 1.086) is 1.07847, and its rounding window is 1.07797 to 1.07897, which contains the printed 1.078. The dementia PM2.5 midpoint (1.056 to 1.067) is 1.06149, which contains the printed 1.061. These midpoint results were not counted.

## Falsification Checks & Alternative Explanations

Missing-data and footnote rules were checked for every row. The table footnote states that "Other" includes Asian, Hispanic, American Indian or Alaskan Native, and unknown race. Because "Other" is defined to include unknown race, the race partition is complete without a separate missing category, and the declared missing or excluded count is 0 for all eight rows. The Medicaid partition is complete with two categories.

Duplicated-row check: the dementia and AD rows differ in every count and percentage, so there is no whole-row duplication or cloned value tuple in Table 1.

Alternative explanation for a partition mismatch: none was needed, because every partition sums exactly. An alternative denominator or an undisclosed exclusion would only matter for a row that failed, and none did.

Discrepancies seen but not counted. (1) The results text says there were "12.2 and 12.4 million people" in the dementia and AD cohorts. The AD count is 12,456,447, which rounds to 12.5 at one decimal place. The text's 12.4 matches truncation rather than rounding. This is a printed-truncation pattern and is not a finding under the runbook. (2) The AD PM2.5 hazard ratio midpoint (1.07847) sits inside the rounding window of the printed 1.078, so it is not a discrepancy. (3) The comorbidity rows are overlapping categories and cannot be checked as a partition from the printed figures.

Prior scrutiny: none was flagged by the precheck (kinds empty, retracted references 0), so no `prior_scrutiny` object was added. The reference-integrity lookup returned HTTP 400 and was not relied on.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the internal arithmetic of Table 1: 8 partition sums and 8 associated percentage reproductions. It does not test the hazard ratios, the Cox model, the GEE estimation, the exposure surfaces, the outcome definitions, the sensitivity analyses, the subgroup interaction results or the supplement tables. The three supplement files and the Source Data file were not opened, so no supplement-based conservation check was run. Figure values were not read.

The eight checks are the substantive basis for the verdict, and the runbook minimum of two substantive checks is met. The verdict is a statement about these checks only and does not extend to the paper's causal or epidemiological conclusions.
