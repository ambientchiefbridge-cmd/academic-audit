# Audit Report: Impact of a health system's population health implementation of Medicare's "Kidney Care First" program: a retrospective cohort study.

- Work ID: `appl-pmc13760921`
- Track: `applied-econ`
- DOI: `10.1186/s12913-026-15323-2`
- PMCID: `PMC13760921`
- Journal: BMC health services research

## Target Work & Canonical Source Anchors

The target work is a retrospective cohort study of the Kidney Care Medical Home program, a population health implementation of Medicare's Kidney Care First model in a large urban academic health system. The paper is published in BMC Health Services Research (DOI `10.1186/s12913-026-15323-2`, PMCID `PMC13760921`).

The canonical source is the PMC JATS full text, listed here with its SHA-256 anchor:

- `pmc_pmc13760921` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13760921&retmode=xml` (SHA-256: `e9d8e9c793ae1038d9848d7fa67b2bc1e08e19e02b62ee5e999cfa3e24395e75`)

The Methods state that the study compared 926 Kidney Care First enrollees with 551 control beneficiaries from 2021 to 2023. The baseline characteristics table (Table 2) gives the treatment and control columns. The figure images were not used for any value in this audit. Every count below is either printed in the paper or derived here by the stated method, and the derived counts are labelled as such.

## Audited Claims & Verbatim Quotes

The Methods sentence is quoted verbatim from the cached JATS abstract: "We conducted a retrospective cohort study of 926 KCF-enrolled and 551 control beneficiaries from 2021 to 2023." The baseline table header is "Table 2 Demographic and clinical characteristics of treatment and control groups", with the printed population row "Population 551 926". The sex and race rows, as printed in the table, read "Sex (%) Male 53.67 52.7 Female 46.17 47.3 Race (%) White 47.92 48.81 Black/African-American 11.5 7.45 Hispanic 15.34 12.1 Asian 9.74 13.28". The remaining race categories and the comorbidity rows appear in the same table.

The audit tested only the printed percentages in the treatment column and the control column of the sex and race rows. The treatment-column values are the two checks counted for the verdict. The control column is reported under discrepancies, and the difference-in-differences effect estimates in the Results (quarterly ATET values) are not checked.

## Deterministic Forensic Verification

Two contingency checks were run on the treatment column, where the population is 926.

- chk-1 (sex): the printed percentages 52.7 and 47.3 are matched by the integer counts 488 and 438, which are derived as the only counts that reproduce each printed value at one decimal. The two counts sum to 926. Both printed percentages reproduce from the derived counts.
- chk-2 (race, nine categories): the printed percentages 48.81, 7.45, 12.1, 13.28, 2.05, 0.43, 0.54, 1.62 and 13.71 are matched by the integer counts 452, 69, 112, 123, 19, 4, 5, 15 and 127. These counts are derived in the same way. The nine counts sum to 926, the treatment population. All nine printed percentages reproduce at their printed precision.

The control column was recomputed against the stated population of 551. Only 2 of the 21 printed control percentages reproduce exactly from an integer count over 551. The control race categories printed as 47.92, 11.5, 15.34, 9.74, 1.12, 0.48, 0.32, 0.8 and 12.78 sum to 100.00, but no set of integer counts over 551 reproduces all nine values together. The control sex rows sum to 99.84 and are not counted as a finding, as explained below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity was assessed against the kernel tolerance. A printed value is flagged only when the derived and printed values differ by more than twice the half-unit of the printed precision. For two-decimal values that threshold is 0.02 points, and for one-decimal values it is 0.10 points. Under that rule, the two treatment-column checks raise no flag, because each printed value reproduces exactly.

The control column does raise differences. The largest gap between a printed control value and the nearest value attainable from an integer count over 551 is 0.086 points, for Hispanic (printed 15.34, nearest attainable 15.43). The largest amount by which a control value misses its own rounding bound is 0.081 points. That is below the 0.2-point threshold, so these values are discrepancies and are not counted as findings. No counterfactual denominator was asserted for the control column, because no single alternative denominator reproduced all nine control race categories in a scan from 480 to 620.

## Falsification Checks & Alternative Explanations

The treatment column reproduces without any exclusion. The derived counts sum exactly to 926 in both the sex and race partitions, so there is no sign of a missing-data denominator in those rows.

Two treatment-column values do not reproduce exactly and are reported as discrepancies. The dual-eligibility percentage of 29.1 is closest to 269 of 926, which gives 29.05, a gap of 0.05 points. The heart-failure percentage of 14.96 is closest to 139 of 926, which gives 15.01, a gap of 0.051 points. Both gaps are below the 0.2-point threshold and are not counted. A paper-stated missing-data rule for these rows was not found in the cached text.

The control sex rows sum to 99.84 rather than 100. The gap of 0.16 points is below the 0.2-point threshold, so it is not counted. The race rows in the treatment column sum to 99.99, which is consistent with rounding of nine one- and two-decimal values.

The control column may reflect a denominator other than 551 for some rows, for example a row with missing values. The paper does not state such a denominator, and the scan found no single alternative denominator for all race rows, so no alternative is asserted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two substantive checks, both on the treatment column of the baseline table. The verdict covers only the arithmetic consistency of those two printed distributions. It does not cover the control column, which is reported under discrepancies, and it does not cover the quarterly average treatment effects on the treated, which depend on individual-level claims data and a Callaway and Sant'Anna estimator that cannot be recomputed from the printed text. The one supplement file listed in the cache was not read in this pass.

The integer counts in both checks are derived from the printed percentages, not printed in the paper. The verdict therefore shows that the printed percentages are jointly consistent with the stated treatment population, and it does not establish the underlying counts. No finding is asserted, and the discrepancies above are disclosed for the reader without an intent or quality judgment.
