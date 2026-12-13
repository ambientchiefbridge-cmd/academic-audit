# Audit Report: Integrating evolutionary dynamics into treatment of metastatic castrate-resistant prostate cancer.

- Work ID: `clin-pmc5703947`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-017-01968-5`
- PMCID: `PMC5703947`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc5703947` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5703947&retmode=xml` (SHA-256: `7112c974b63dc55b7d33ac9a4072581f53c8a03e99d6efbfd4089946735ec1c8`)
- `ctgov_nct02415621` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02415621` (SHA-256: `3da72ca57ccb640d4eb61c278198b23aea453c27deeec928ae79a4ed60adb0db`)

The target work is a 2017 Nature Communications article by Zhang, Cunningham, Brown and Gatenby. It pairs a Lotka-Volterra competition model of three prostate tumor cell types with an interim report of a single-institution pilot trial of adaptive abiraterone therapy, registered as NCT02415621. The pilot cohort has 11 patients, summarized in Table 2. The paper compares these patients with a contemporaneous standard-of-care group of 16 patients and with published Phase 3 summary figures.

The three printed tables were parsed from the JATS XML: Table 1 (simulated times to competitive release), Table 2 (patient summary for the 11 trial patients), and Table 3 (competition coefficients for two representative simulated patients). The registry record shows a first-submission date four days before the trial start date, so no retrospective-registration flag was raised. Figure images were not read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

Three statistical statements in the Results were selected because each prints enough inputs to recompute the reported value without the underlying individual-level records.

The first statement compares radiographic progression between the standard-of-care group and the trial cohort. The text reads: "In this cohort, 14 of 16 (as opposed to 1 of 11 in our trial cohort) have shown both PSA and radiographic progression." The same paragraph reads: "A Fisher’s exact test on the 2 × 2 contingency table (therapy group × radiographic progression status) is highly significant ( p < 0.001)."

The second statement compares mean time to radiographic progression. The text reads: "Performing a t -test (two sample, unequal variances) on time to radiographic progression, the 16 contemporaneous control (mean 13.2 months) and the 11 adaptive therapy patients (mean of 24) shows a significant difference ( t 24 = 3.38, p < 0.005)."

The third statement concerns a Poisson comparison against a published mean. The text reads: "The Poisson exact test comparing the 11 patients to a mean of 17.2 gives p < 0.001 ( z = 4.10)."

A fourth statement, that cumulative abiraterone was 47% of the standard-of-care dose, was checked arithmetically against Table 2 rather than as a formal check. The text reads: "Cumulative dose of abiraterone in the adaptive therapy patients was 47% of SOC."

## Deterministic Forensic Verification

Three checks were run in `proof.json`, all with the verdict REPRODUCED_CLEAN.

Check chk-1 (contingency). The 2 × 2 table [[14, 2], [1, 10]] was built from the printed counts 14 of 16 and 1 of 11. The two-sided Fisher exact p recomputed to 0.0000769 (7.685 × 10⁻⁵). The reported bound p < 0.001 holds. The table counts are printed in the text. The cell arrangement is derived from the printed group sizes and event counts.

Check chk-2 (t test). The printed statistic t = 3.38 with 24 degrees of freedom gives a two-sided p of 0.00248. The printed bound p < 0.005 holds. Both the statistic and the degrees of freedom are printed. Across the rounding interval of the statistic (3.375 to 3.385), the recomputed p ranges from 0.00245 to 0.00251, which stays below 0.005.

Check chk-3 (z statistic). The printed z = 4.10 gives a two-sided normal-tail p of 4.13 × 10⁻⁵. The printed bound p < 0.001 holds, and across the rounding interval of z (4.095 to 4.105) the p ranges from 4.04 × 10⁻⁵ to 4.22 × 10⁻⁵. The paper names an exact Poisson test, and its procedure and inputs are not printed. This check therefore confirms only that the printed z and printed p agree with each other.

Derived values, not counted as checks. Table 2 lists 11 integer abiraterone dose percentages: 62, 55, 42, 87, 23, 21, 53, 45, 53, 21, and 52. Their sum is 514 and their mean is 46.73 (derived). Each printed integer carries rounding of up to ±0.5, so the unrounded mean lies between 46.23 and 47.23. The printed value 47% has a rounding interval of 46.5 to 47.5, and the two intervals overlap, so the printed value is consistent under any rounding combination. Three patients fall below 25% (23, 21, and 21), which matches the text. The six inequalities on the competition coefficients described in the Methods hold for both rows of Table 3 under the column convention used there (derived by inspection).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the audit path from printed counts to recomputed statistics. The sensitivity of chk-1 was tested by moving one or two counts in the 2 × 2 table, recomputing the two-sided Fisher p each time (derived). Moving the adaptive-arm progression count from 1 to 0 gives p = 5.98 × 10⁻⁶. Moving the standard-of-care count from 14 to 13 gives p = 0.000341. Moving the adaptive-arm progression count from 1 to 2 gives p = 0.000855, which still satisfies p < 0.001. Moving the standard-of-care count from 14 to 12 gives p = 0.00134, which does not. In that variant the bound would fail, so the printed bound depends on at least 13 of 16 standard-of-care patients progressing. The printed 14 of 16 satisfies this condition.

For chk-2, the rounding interval of the printed t statistic moves the p value only between 0.00245 and 0.00251, so the bound p < 0.005 is not sensitive to rounding. For chk-3, the rounding interval of z moves the p value between 4.0 × 10⁻⁵ and 4.2 × 10⁻⁵, so the bound p < 0.001 is not sensitive to rounding.

## Falsification Checks & Alternative Explanations

Several reported p values were not counted, for the reasons below.

The statement "Fisher exact test p = 0.006" in the Phase 3 comparison does not print a 2 × 2 table. The paper states that one of 11 trial patients has PSA progression before 11.1 months, but it does not print the Phase 3 cell counts. A table of 1 of 11 against 273 of 546 would assume that half of the Phase 3 patients fall below the median, which the paper does not state. Under that assumed table the one-sided Fisher p is 0.0064 and the two-sided p is 0.011. The printed 0.006 therefore matches only under an undisclosed one-sided test with an assumed reference count. This is recorded as a discrepancy and not counted.

The Welch t test was checked only through its printed statistic and degrees of freedom. The standard deviations of the two groups are not printed, so the group means of 13.2 and 24 months cannot be turned into a statistic. The adaptive-arm mean of 24 months rests on an explicitly conservative assumption that all patients had progressed, which the paper states.

The two Poisson-related p values, p < 0.001 and p = 0.98, depend on inputs not printed in the paper. The statement that mean time to progression "cannot be shorter than 24 months" is a bound derived from an assumption and was not recomputed.

Alternative explanations were considered. The contingency comparison uses a standard-of-care group that the paper describes as drawn from patients who were eligible but treated before the trial opened or chose not to participate. The test does not adjust for differences between these groups, and the paper states that its test is conservative because the comparison group had shorter times on therapy. The 11-patient trial cohort is small, so a change in one or two outcomes moves the p value substantially, as the sensitivity analysis shows.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the three recomputations listed above. It says nothing about the mathematical model, its parameter choices, the simulated treatment comparisons in Table 1, or the clinical interpretation of the pilot trial. Those would need the full model code and trial data, which were not analyzed here.

The paper refers to supplementary Tables 1 to 3 and to a GitHub repository for the model. The supplementary tables were not accessed, and the repository was not fetched. The reference-level citation integrity check returned an HTTP 429 error and checked zero references, so no reference-level result is reported. Figure images were not read.

Each reported value is labeled above as printed, derived, or recomputed. All recomputed p values were computed with SciPy from the printed statistics and the printed or derived table counts. Rounding intervals were computed from the printed precision. No intent or character is inferred from any statistic.
