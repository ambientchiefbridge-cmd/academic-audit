# Audit Report: Factors associated with COVID-19-related death using OpenSAFELY.

- Work ID: `nutr-pmc7611074`
- Track: `nutrition-epi`
- DOI: `10.1038/s41586-020-2521-4`
- PMCID: `PMC7611074`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc7611074` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7611074&retmode=xml` (SHA-256: `07f0cf7a3ac82daf8617a5290719adcd5719393f675cd96d821ab034f6618223`)

The paper is a cohort study of 17,278,392 adults with primary care electronic health records linked to death registration data, reporting 10,926 COVID-19 related deaths. The analysis reports hazard ratios. Table 1 (cohort description with death counts by risk factor) and Table 2 (fully adjusted and age-sex adjusted hazard ratios) are in the main text. Extended Data Tables 1 and 2 give detailed ethnicity hazard ratios and sensitivity analyses. The JATS source in the cache has four tables and five figures. The source of the paper data is the cached JATS XML only; no supplement file was present in the precheck output.

## Audited Claims & Verbatim Quotes

The audited claims are the denominators printed in Table 1. The abstract and results state the total cohort and death count. The verbatim anchor used for the total is: "Primary care records of 17,278,392 adults were pseudonymously linked to 10,926 COVID-19 related deaths." The Table 1 block is quoted through `desk.py quote` for the total row and for the first row of each category block, for example "Total 17,278,392 (100.0) 10,926 (0.06) Age 18-<40 5,914,384 (34.2) 54 (0.00)". The results section states: "10,926 of the study population had COVID-19 related death recorded in linked death registration data." That sentence is used as the methods anchor for every check.

## Deterministic Forensic Verification

Precheck found four tables and five figures, no retractions, and one PubPeer thread (four comments, last dated 2020-10-22) recorded in `prior_scrutiny`. The NHST, fragility, correlation and RNG sweeps scanned zero candidates each. The paper prints hazard ratios with 95% confidence intervals but no standard errors, test statistics or p-values, so regression and NHST kernels could not be applied to Table 2 or the Extended Data tables. Their confidence intervals were not used as substantive checks.

Substantive checks run: 14 `supplement_conservation` denominator checks, sealed as REPRODUCED_CLEAN. There are seven Table 1 blocks (age, sex, BMI, smoking, ethnicity, deprivation quintile, blood pressure), each run on the population column and on the deaths column. Every block sums to the printed total: population 17,278,392 and deaths 10,926. Every sibling block was run, and no block failed.

Printed percentages were recomputed separately and were not sealed as kernel checks. Across the 60 printed rows in Table 1, the population percentages reproduce to one decimal place, with a largest deviation of 0.0497 percentage points (80+ row: 1,131,680 / 17,278,392 = 6.5497%, printed 6.5). The death percentages reproduce to two decimal places, with a largest deviation of 0.00498 percentage points (organ transplant row: 69 / 20,001 = 0.34498%, printed 0.34). Both rows lie inside the half-unit rounding bound, close to its edge. They are recorded here and are not findings.

The Extended Data Table 2 primary-analysis column was compared by eye with the fully adjusted column of Table 2 for every row. The values match. The printed "N outcome events" of 10,926 matches the Table 1 death total. This was a printed-to-printed comparison and is not counted as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual test asks whether a different denominator would make a failing partition reconcile. No partition failed, so no alternative denominator was needed. For the integer counts in Table 1, the kernel's half-unit tolerance is 0.5 count per cell. A partition sum is flagged only when the derived and printed totals differ by more than twice that half-unit, which is more than 1 count. The observed differences are zero in all 14 partitions. Derived quantities are the sums and the recomputed percentages. Printed quantities are the counts and the printed percentages and totals. No value in this audit was read off a figure image; the five figures were not used.

## Falsification Checks & Alternative Explanations

Each sealed check uses the printed Table 1 total as the denominator and the printed block counts as the subgroup counts, with no declared missing or excluded count. The rows with a "Missing" category (BMI, smoking, ethnicity, blood pressure) are printed inside each block, so the partitions include them. If the "Missing" rows were excluded from the partition, the remaining rows would not reconcile to the printed total. They do reconcile with those rows included, so the printed partitions are internally consistent.

The hazard ratio tables were not recomputed. Table 2 and Extended Data Table 2 print confidence intervals without standard errors or test statistics, so no nhst or regression consistency check was run on them. The ratio midpoint check was not run on these intervals.

Discrepancies seen and not counted: Extended Data Table 2 prints the "Other" ethnicity row, final column (multiple imputation), as "1.34 (1.12 1.61)" with a missing hyphen, a typographical slip; the other cells of that row are not contradicted. The text extraction shows "Asplen ia" in Table 2, a flattening artifact of the source rather than a paper value. The two near-edge percentage rows above are within rounding and are not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the Table 1 denominator partitions, both columns, at 14 checks. It does not cover the hazard ratios in Table 2 or Extended Data Tables 1 and 2, which were not recomputable from the printed intervals. It does not cover the methods of the Cox models, the OpenSAFELY data pipeline, or the code repository linked in the paper, which was not fetched. The 2020 PubPeer thread was recorded from precheck and was not read. The scope is limited to the cached JATS source for PMC7611074.
