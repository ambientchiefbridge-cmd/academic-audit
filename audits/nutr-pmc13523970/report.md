# Audit Report: Association of prenatal exposure to opioids, cannabis, and polysubstance use with cord blood DNA methylation patterns in a multiancestry cohort.

- Work ID: `nutr-pmc13523970`
- Track: `nutrition-epi`
- DOI: `10.1080/15592294.2026.2670885`
- PMCID: `PMC13523970`
- Journal: Epigenetics

## Target Work & Canonical Source Anchors

- `pmc_pmc13523970` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13523970&retmode=xml` (SHA-256: `5644e9fcbeb373903639f630f03342c77efc74e9c2ae6a1ce1be0bba5a951453`)

The target is a cohort study of cord blood DNA methylation and self-reported prenatal exposure to opioids, cannabis and polysubstance use, drawn from the Boston Birth Cohort. Every quote and table value in this audit comes from the cached JATS XML at the anchor above. The article states that after sample- and probe-level filters, "a total of 865,859 CpG sites and 932 samples were included in our analytic sample." It reports two tables: Table 1 gives maternal and child characteristics for five exposure columns, and Table 2 gives odds ratios with 95% intervals for two methylation exposure scores. The article's twelve figures are hosted as S3 images and the supplementary files are not in the cache. No number in this report was read from a figure image or a supplement.

## Audited Claims & Verbatim Quotes

The text states the analytic denominator and the exposed count: "Of these, 251 (26.9%) had prenatal exposure to any one substance (opioid, cannabis, polysubstance, alcohol, or tobacco; Table 1 )." The Table 1 header reads "Exposed to any substances N = 251" and "Not exposed to substances N = 681."

The race/ethnicity and parity rows of Table 1 are audited through the printed cells, for example "(66.7%) n < 5 11 (16.9%) 31 (12.4%) 20 (2.9%) Black n < 5 26 (78.8%) 42 (64.6%) 180 (71.7%) 480 (70.5%) Hispanic n < 5 5 (15.2%) 12 (18.5%) 40 (15.9%) 181 (26.6%)". The income rows of the not-exposed column are audited through "Don’t Know 0 n < 5 n < 5 26 (10.4%) 84 (12.3%)". The claims tested are that each printed group of counts sums to its column N and that the printed percentages reproduce from those counts.

## Deterministic Forensic Verification

Six checks were run, and all six reproduce within rounding bounds. Each is a count-sum reconciliation with printed percentages, checked with the `supplement_conservation` denominator_conservation mode.

1. Text denominator: 251 + 681 = 932 (derived), equal to the printed analytic sample of 932. The printed 26.9% matches 251 / 932 = 26.93% (derived).
2. Race/ethnicity, not-exposed column: 20 + 480 + 181 = 681 (derived), equal to the column N. Derived percentages 2.94, 70.48 and 26.58 are within 0.05 of the printed 2.9, 70.5 and 26.6.
3. Race/ethnicity, any-substance column: 31 + 180 + 40 = 251 (derived), equal to the column N. Derived percentages 12.35, 71.71 and 15.94 are within 0.05 of the printed 12.4, 71.7 and 15.9. The White share is 12.3506% against a printed 12.4, a margin of 0.0494.
4. Parity, not-exposed column: 307 + 374 = 681 (derived). Derived percentages 45.08 and 54.92 match the printed 45.1 and 54.9.
5. Parity, any-substance column: 112 + 139 = 251 (derived). Derived percentages 44.62 and 55.38 match the printed 44.6 and 55.4.
6. Yearly income, not-exposed column: 314 + 283 + 84 = 681 (derived). Derived percentages 46.11, 41.56 and 12.33 match the printed 46.1, 41.6 and 12.3.

The Table 2 entries were not counted as checks. The table prints only odds ratios and intervals, with no standard errors or p-values, so the intervals support only containment and midpoint comparisons, and those are not substantive on their own.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the partition of the analytic sample into the printed any-substance and not-exposed groups. Their sum, 251 + 681 = 932 (derived), reproduces the printed sample size.

Four discrepancies were seen and are not counted. First, the child-sex row does not reconcile with the column headers. The any-substance counts are 122 male and 91 female, summing to 213 against N = 251. The not-exposed counts are 371 male and 348 female, summing to 719 against N = 681. The printed percentages reproduce on the row sums: 122 / 213 = 57.28% and 91 / 213 = 42.72%, and 371 / 719 = 51.60% and 348 / 719 = 48.40%. On the header denominators the same counts give 48.61% and 54.48% for the male share in the two columns. The two row sums total 932, which matches the analytic sample. The text says child sex was recorded at delivery and reports no missing values. The not-exposed sum of 719 exceeds its header N of 681, so missing data cannot explain that column; 38 participants appear in the not-exposed column of this row but in the exposed column of the header. The tobacco and alcohol rows of the any-substance column also use the 213 base: 93 / 213 = 43.66% and 77 / 213 = 36.15% reproduce the printed 43.7% and 36.2%, while 93 / 251 = 37.05% and 77 / 251 = 30.68% do not. These rows therefore appear to have been tabulated under a different exposure grouping (213 exposed, 719 not exposed, still totalling 932). The mismatch disappears under these alternative denominators, and the paper does not describe the grouping, so it is recorded here for the authors to clarify and not counted.

Second, the not-exposed cell for completed high school reads "251 (26.9%)." The counts in that row sum to 681 with the other cells, and 251 / 681 = 36.86%. The printed 26.9% equals 251 / 932 (26.93%), the any-substance share, so this is a single-cell percentage that the rest of the row contradicts. Third, the preterm row for the not-exposed column sums to 112 + 568 = 680 against N = 681. The printed 16.5% and 83.5% reproduce on 680 (16.47% and 83.53%). No missing-data statement covers the one-person difference.

Fourth, the log-scale midpoints of the Table 2 intervals differ from the printed odds ratios. For the unadjusted opioid estimate, 5.78 (1.68, 27.72), the geometric midpoint is 6.82 (derived), a difference of 0.166 on the log scale, or 0.23 of the implied standard error. The other nine entries lie within 0.12 implied standard errors of their midpoints. The methods name only "generalized regression models" and do not name the interval method. Asymmetric intervals are consistent with a non-Wald method the paper does not rule out, so this is not counted.

No counterfactual is needed for the six counted checks, all of which reproduce within rounding bounds.

## Falsification Checks & Alternative Explanations

For each counted check the methods sentence "After applying sample- and probe-level filters, a total of 865,859 CpG sites and 932 samples were included in our analytic sample" anchors the sample definition. Rounding does not account for any gap: each printed percentage in the six checks lies within 0.05 of its derived value, and the printed counts are used as given.

Table 1 suppresses cells below five ("n < 5"). The six counted checks use only printed cells and therefore do not depend on suppressed counts. The suppressed cells in other rows were not reconstructed.

For the child-sex row and the preterm row, the alternative explanation is that a subset of children has a missing or unassigned sex or gestational-age value. The paper does not disclose such missing data, so this explanation cannot be confirmed from the article. For the completed high school cell, the alternative explanation is a transcription slip, which is consistent with the row's other cells. For Table 2, the alternative explanation is a non-Wald interval method.

## Limitations & Scope of Verdict

The verdict covers six count-sum reconciliations in the text and in Table 1. It does not cover the methylation association statistics, the EWAS p-values or inflation factors, the cross-validation and receiver operating characteristic results, the eFORGE enrichment output, or the supplementary tables. Those supplements were listed as present by the precheck but are not in the cache, so none of their values were used.

The Table 2 odds ratios were not recomputed, because the article prints no standard errors or p-values for them. The four discrepancies in the counterfactual section are reported and not counted. The child-sex row in particular needs the authors' clarification, and the verdict does not depend on it.
