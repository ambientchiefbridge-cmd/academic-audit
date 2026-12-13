# Audit Report: Validation of the Sleep Regularity Index in Older Adults and Associations with Cardiometabolic Risk.

- Work ID: `psyc-pmc6154967`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-018-32402-5`
- PMCID: `PMC6154967`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The target is Lunsford-Avery, Engelhard, Navar, and Kollins (2018), published in Scientific Reports. The study evaluates the Sleep Regularity Index (SRI) in 1,978 older adults from the Multi-Ethnic Study of Atherosclerosis (MESA) Sleep Ancillary Study, using seven days of actigraphy and self-report measures, and relates the SRI to sleep timing, light exposure, and cardiometabolic risk.

The canonical source is the PMC JATS XML record, `pmc_pmc6154967`, retrieved for this bundle and fingerprinted in `source_snapshot.json` with SHA-256 `27110a544cf1f016560b594fa42a846259fc4cc292b2e5499acd3fdc9909c25e`. All quotations below are copied from that XML through `desk.py quote`. The XML records a 2020 amendment and a 2021 correction to Table 2 and the Results. This audit covers the text of the cached XML and does not compare it with the correction notice.

Table 1 compares irregular sleepers (first SRI quintile, printed n = 396) with regular sleepers (fifth quintile, printed n = 396). The supplementary figures and tables are referenced in the text but were not analyzed.

## Audited Claims & Verbatim Quotes

Claim 1, Table 1 counts. The printed race/ethnicity, education, and employment counts for irregular sleepers are reported beside the printed group size. The Table 1 caption and group headers read: "All (n = 1978) Irregular (n = 396) Regular (n = 396) p-value". The race row reads "Caucasian 762 (39%) 92 (23%) 209 (53%)", and the irregular cells for the other three race categories are 36, 171, and 96.

Claim 2, CES-D odds ratio. The Results state: "irregular sleepers had 2.53 increased odds of exceeding the CES-D cutoff (95% CI 1.67-3.84) compared to regular sleepers."

Claim 3, sex-split SRI. The Results state: "SRI trended toward being higher in women (mean 72.4 ± 13.9) than in men (mean 70.7 ± 15.2)", and separately "SRI values ranged from 6.2 to 97.0 (mean 71.6 ± 14.5)".

Claim 4, sleep midpoint correlation. The Results state: "(r = -0.227, p < 10 -23 ; Supplementary Fig. S2 )".

The Methods state that correlations between actigraphy-derived values "have been reported as raw Pearson correlations", that categorical relationships "have been quantified by chi-square test", and that "the central tendency of non-normal and ordinal variables (including SRI) has been assessed using the median rather than the mean."

## Deterministic Forensic Verification

Three checks are counted in this bundle (`table_ratio_and_subgroup` twice and `nhst` once), and all three reproduced. Three Table 1 comparisons were examined but are not counted, for the reasons in the falsification section:

- Race (not counted): the printed irregular race cells sum to 395 against the printed n = 396. The regular cells sum to 396. The chi-square p on the printed table is 9.34e-20 (derived), consistent with the printed p < 10^-4.
- Education (not counted): the irregular education cells sum to 394 and the regular cells to 395, against a printed n of 396 each. The chi-square p on the printed cells is 0.529 (derived), against the printed 0.69.
- Employment (not counted): the irregular employment cells sum to 395 and the regular cells to 394. The chi-square p on the printed cells is 0.0260 (derived), against the printed 0.004.
- `chk_ces_d_cutoff_or_ci_midpoint` (table_ratio_and_subgroup, REPRODUCED_CLEAN): the log-scale midpoint of 1.67 and 3.84 is 2.532 (derived), and the printed 2.53 is contained in its rounding bounds.
- `chk_sex_split_sd_conservation` (table_ratio_and_subgroup, REPRODUCED_CLEAN): the weighted mean of the sex split is 71.61 (derived), and the pooled SD is 14.54 (derived), with a feasible range of 14.48 to 14.59 under the printed rounding. The derived male subgroup size of 915 is 1978 minus the printed 1063.
- `chk_sri_midpoint_r_bound` (nhst, REPRODUCED_CLEAN): for r = -0.227 with df = 1976, the two-sided p is about 1.5e-24 (derived), so the printed p < 10^-23 holds.

Discrepancies noted but not counted as checks are listed in the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the three uncounted Table 1 comparisons is arithmetic. The printed group sizes are 396, and each printed category row should sum to that value if every participant has a recorded category. Five of the six printed group rows across the three variables sum to 394 or 395 (derived), a gap of one or two participants per row; the regular race row sums to 396.

Completion sensitivity was computed by placing the missing counts in every possible cell. For race, adding the one missing irregular participant to each of the four cells gives chi-square p values from 6.66e-20 to 1.47e-19 (derived), so the printed bound p < 10^-4 is unaffected. For education, the 3 missing counts can be placed in 75 ways; the resulting p values range from 0.445 to 0.623 (derived), and none reproduces the printed 0.69 to two decimals. For employment, the 3 missing counts can be placed in 40 ways; the p values range from 0.0178 to 0.0598 (derived), and none reproduces the printed 0.004. Under the chi-square test the Methods describe, the printed education and employment p values therefore cannot be obtained from the printed cells with any placement of the missing counts.

Rounding bounds apply to the percentages, not the counts. The printed irregular race percentages (23%, 9%, 43%, 24%) sum to 99%, and the printed counts convert to those percentages (for example 92/396 = 23.2%) (derived). No count rounding bound closes the gaps, because the counts are integers.

For the odds ratio, the printed interval is consistent with a symmetric log-scale interval around 2.53. The Wald p implied by that interval is 1.24e-05 (derived), which is above the printed p < 10^-5 if the two are assumed to refer to the same test. The Methods do not name the test for the odds ratio, so this difference was not counted.

## Falsification Checks & Alternative Explanations

For the Table 1 comparisons, the cached XML was inspected for footnotes. It contains no table-wrap-foot element (count 0) for Table 1. A full-text search for "missing", "unknown", "not available", "excluded", and "did not report" returned no statement that race, education, or employment counts are missing or incomplete. The matches for "excluded" concern the sample-exclusion rules for the MESA Sleep Ancillary Study, and the matches for "unknown" concern research gaps. The missing-data field therefore records that no footnote was located.

Alternative explanations that fit the printed values are: (a) a small number of participants without recorded category data, not disclosed in the table; (b) transcription differences between the printed cells and the analysis file; (c) a different analysis sample for the categorical comparisons from the one used for the group sizes; (d) a test for the categorical p values other than the chi-square the Methods name. Alternative (a) explains the cell-sum gaps, but not the education and employment p values under any placement of the missing counts. The printed text cannot distinguish among the remaining alternatives, and the article has a 2020 amendment and a 2021 correction that this audit did not retrieve. Because benign alternatives remain open, the three Table 1 comparisons are reported here and not counted as findings.

Discrepancies seen but not counted: the Table 1 sex p of 0.022 gives 0.0190 (uncorrected), 0.0229 (Yates), and 0.0228 (Fisher) on the printed 2 x 2 cells (derived), which does not match to three decimals. The text reports that irregular sleepers slept "66.5 minutes more during the clock day" and "60.4 minutes less during the clock night", and had "48.4 fewer minutes of light". These values equal the differences between the printed Table 2 medians (74.5 minus 8.0, 467.3 minus 406.9, and 134.4 minus 86.0), although the text calls them averages. The Methods say the central tendency of SRI is assessed by the median, but the Results report SRI means. The printed correlation of SRI with total sleep time, r = -0.051 with p = 0.022, gives p = 0.0233 at the point estimate and reaches 0.022 only near r = -0.0515 (derived). Race, education, and employment totals across the whole sample sum to 1977, 1974, and 1972 against a printed n of 1978 (derived); these share the cell-sum pattern of the three uncounted comparisons.

Benign readings of the clean checks were also considered. The odds ratio check relies on a printed interval and does not depend on the test, and the sex-split check relies on printed means and SDs without any test. The midpoint check follows the Methods statement that actigraphy-derived pairs use raw Pearson correlations.

## Limitations & Scope of Verdict

The verdict covers three deterministic checks on the cached JATS XML text: the odds ratio, the sex-split summary, and one correlation bound. It does not cover the supplementary figures, the supplementary tables, the raw MESA data (restricted through BioLINCC), the 2020 amendment, the 2021 correction, or the conclusions of the study.

The overall verdict is REPRODUCED_CLEAN on the three counted checks. The Table 1 inconsistencies between printed group sizes and category counts, and between printed p values and a chi-square test on the printed cells, are reported but not counted, because undisclosed missing categories, a different test, or the unretrieved correction could explain them. The audit does not assess the validity of the SRI or the direction of any association, and it makes no claim about how the counts were produced.

All values labelled derived were computed in this audit with the repository kernels or with standard formulas. No value was read from a figure image.
