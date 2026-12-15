# Audit Report: An Integrated TCGA Pan-Cancer Clinical Data Resource to Drive High-Quality Survival Outcome Analytics.

- Work ID: `nutr-pmc6066282`
- Track: `nutrition-epi`
- DOI: `10.1016/j.cell.2018.02.052`
- PMCID: `PMC6066282`
- Journal: Cell

## Target Work & Canonical Source Anchors

- `pmc_pmc6066282` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6066282&retmode=xml` (SHA-256: `e052ec7ffc9082de7119a6d038f568e9452e51549ac18cbab14d68ae744749aa`)

This is a data-resource paper that describes the merged TCGA-CDR clinical dataset. Its printed tables are Table 1 (cohort characteristics, 33 cancer types, No. of cases summing to 11,160), Table 3 (median follow-up times), Table 4 (endpoint recommendations), Table 5 (new tumor event hazard ratios by disease-free status, with a pan-cancer row), and Table 6 (top-two tissue source site comparisons). The cached JATS full text was used as the sole source. The paper is not a trial with a registered protocol, so no registry comparison was run.

## Audited Claims & Verbatim Quotes

The methods state that "Twenty-nine cancer types in our TCGA-CDR had the information for addressing this question" and that "we included patients who survived at least 3 months from diagnosis". Table 5 reports the pan-cancer row as "Pan-cancer 11,160 5,232 1,060 1,123 672 4.47 4.06-4.93 *". The text reports the Lung squamous case as "289 disease-free cases and 41 never disease-free cases with a 21.8% and 68.2% NTE rate", and gives the hazard ratio as "HR = 6.68, 95% CI = 4.25-10.51".

Four checks were sealed. Two confirm that the disease-free (5,232 patients, 1,060 events) and never-disease-free (1,123 patients, 672 events) counts in the pan-cancer row equal the sums of the 29 per-type rows printed in Table 5. Two confirm that the pan-cancer hazard ratio (4.47, CI 4.06-4.93) and the lung squamous hazard ratio (6.68, CI 4.25-10.51) sit at the geometric midpoint of their confidence intervals.

## Deterministic Forensic Verification

Rows run and sealed: 4 checks were run and sealed. A local sweep applied the same log-scale midpoint arithmetic to all 30 rows of Table 5 (29 cancer types plus the pan-cancer row) and all 98 hazard-ratio cells of Table 6 (the first-site and second-site rows for 14 types, excluding NA cells). These sweep results were not sealed as checks.

Printed values: the counts, hazard ratios, and confidence bounds in Tables 1, 5 and 6, and the 11,160 total in the text. Derived values: the column sums of Table 5 (29 types: disease-free 5,232 and 1,060 events; never disease-free 1,123 and 672 events), the log-scale midpoints, and the rounding intervals. No value was read off a figure image.

Denominator checks: the disease-free counts of the 29 types sum to exactly 5,232, and the never-disease-free counts sum to exactly 1,123. Both pan-cancer printed values match, so the check reproduced. The disease-free and never-disease-free groups together contain 6,355 of the 11,160 patients; the remaining 4,805 are not assigned to either group in the table, and the paper does not print that partition directly.

Midpoint checks: the pan-cancer hazard ratio is printed as 4.47 with bounds 4.06 and 4.93. Rounding the printed values to two decimals gives a hazard-ratio interval of [4.465, 4.475] and a midpoint interval of [4.4689, 4.4789]. These intervals overlap, so the printed values are consistent within rounding. For the lung squamous ratio, the printed 6.68 gives [6.675, 6.685] and the midpoint interval is [6.6779, 6.6889]. These overlap as well.

Table 1 count sums: for all 33 rows, the gender, race, stage and grade counts sum exactly to the No. of cases, and the column totals reach 11,160. Table 1 prints no percentages, so under the rule for Table 1 count-sum checks this reconciliation was not counted as substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for each denominator check is a pooled count different from 5,232 or 1,123. Any value outside those totals would have produced a conservation failure. For the midpoint checks, holding the printed confidence bounds fixed, the pan-cancer ratio would have failed at 4.46 or lower, or at 4.49 or higher, and the lung squamous ratio would have failed at 6.67 or lower, or at 6.70 or higher. The printed values 4.47 and 6.68 sit inside those limits. The bounds were derived from the two-decimal rounding of the printed hazard ratio and both confidence bounds, not asserted from the paper.

Sensitivity thresholds for the midpoint arithmetic follow the kernel tolerance: a row flags only when derived and printed values differ by more than two half-units in the last printed place. Under that rule, none of the 30 Table 5 rows or 98 Table 6 cells flagged in the sweep.

## Falsification Checks & Alternative Explanations

Discrepancies seen and not counted:

- Lung squamous never-disease-free rate: the text prints 68.2%, while 28 events over 41 patients gives 68.29%. The gap is 0.09 point, below the 0.2-point threshold, so it is not counted.
- Table 5, GBM row: the marker "**" denotes a nominal log-rank p below 0.05, but the printed Wald-type interval (0.83-52.61) includes 1. The log-rank statistic is not printed, so the marker cannot be recomputed and was not counted.
- Table 6 top-two site totals: for OS, first + second + others falls short of the Table 1 count in 9 of the 14 listed types (for example OV 582 of 587, STAD 437 of 443, SKCM 455 of 470) and matches exactly in the other 5 (CESC, GBM, KIRC, PRAD, THCA). The PFI totals differ from the OS totals in several types. The captions do not explain these residuals, but the gaps are small and could reflect missing time-to-event data. They were not counted.
- Table 1, OV grade IV: one case appears in the grade 4 column. Footnote e discloses this, so it is not counted.
- Table 5 omits LAML, SKCM, THYM and uveal melanoma. The text states these types lack the required data, and the pan-cancer No. (11,160) still includes their 874 patients. This is disclosed and not counted.

Alternative explanations for the reproduced checks: the hazard ratios might have been computed from a different model than the one described, but the midpoint arithmetic is a property of any Wald-type log-scale interval, so it would hold regardless of model. The count conservation would fail if the pan-cancer row used a different subset, and it does not.

## Limitations & Scope of Verdict

The audit covers the printed numbers in the cached JATS full text only. Supplementary Table S1 was not available in the cache, so the record-level data, the Cox model inputs, and the proportional-hazards assumption test tabs could not be checked. Hazard ratios were checked for internal arithmetic only, not recomputed from record data. The verdict is REPRODUCED_CLEAN for four deterministic checks, all of which passed. Table 1 count sums and several residual denominator gaps are reported above but do not form part of the substantive count. The verdict makes no statement about the biological or clinical interpretation of the resource.
