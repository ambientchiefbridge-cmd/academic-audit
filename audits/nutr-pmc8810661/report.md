# Audit Report: Long-term aircraft noise exposure and risk of hypertension in the Nurses' Health Studies.

- Work ID: `nutr-pmc8810661`
- Track: `nutrition-epi`
- DOI: `10.1016/j.envres.2021.112195`
- PMCID: `PMC8810661`
- Journal: Environmental research

## Target Work & Canonical Source Anchors

- `pmc_pmc8810661` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8810661&retmode=xml` (SHA-256: `dc7bdb9aa3032ad2a7f82d761e5c8935eebdfb85e3fc8455b81b17e381e29ae0`)

The target study pools two prospective U.S. nurse cohorts, the Nurses' Health Study (NHS) and NHS II. The authors assigned modeled aircraft noise, expressed as day-night average sound level (DNL), to geocoded residential addresses for 90 airports, then estimated hypertension hazard ratios (HR) with time-varying Cox models. Table 1 reports baseline characteristics for 63,245 NHS participants and 98,938 NHS II participants, overall and by DNL below and at or above 55 dB(A). The high-exposure groups contain 577 NHS and 1,114 NHS II participants. The Table 2 case counts sum to 33,190 NHS and 28,256 NHS II hypertension cases. Table 3 reports effect modification at the 55 dB(A) cut-point. The canonical source is the PMC JATS XML file identified by the hash above. The paper has two figure images; no value in this report was read from a figure image. The cache holds no supplement files.

## Audited Claims & Verbatim Quotes

The audited printed values are the age row of Table 1 and the hazard-ratio rows of Table 2. Table 1 footnote c states that the age row is not age adjusted. Footnote a states that the other continuous rows and the percentages are standardized to the study age distribution. The NHS age row prints "59.1 ± 7.1" overall, "59.1 ± 7.1" below 55 dB(A), and "59.2 ± 6.9" at or above 55 dB(A). The NHS II age row prints "40.3 ± 4.8", "40.3 ± 4.7", and "40.3 ± 4.9" in the same order.

Table 2 prints "1.09 (0.97, 1.21)" for NHS, DNL 55 dB(A), basic model. It prints "1.07 (0.98, 1.15)" for the meta-analysis, DNL 55 dB(A), full model. It prints "1.05 (1.00, 1.09)" for NHS, DNL 45 dB(A), full model. I compared six hazard-ratio sentences in the Results text with their Table 2 rows, including the fully adjusted NHS estimate of 1.05 with interval 1.00 to 1.09, and each matched its table cell.

## Deterministic Forensic Verification

Five checks were run with the repository kernels in tools/forensics/table_ratio_and_subgroup.py and tools/forensics/regression_consistency.py. All five returned REPRODUCED_CLEAN.

1. chk-t1-age-nhs-subgroup-conservation. Two subgroups (n = 62,668 at 59.1 ± 7.1; n = 577 at 59.2 ± 6.9) were tested against the total (n = 63,245, mean 59.1, SD 7.1). The N sums exactly. The implied weighted mean is 59.101 (computed). The kernel's rounding-feasible pooled SD range is 7.048 to 7.148 (computed), and the point estimate from the printed subgroup values is 7.098 (computed).
2. chk-t1-age-nhs-ii-subgroup-conservation. Two subgroups (n = 97,824 at 40.3 ± 4.7; n = 1,114 at 40.3 ± 4.9) were tested against the total (n = 98,938, mean 40.3, SD 4.8). The N sums exactly and the weighted mean is 40.300 (computed). The kernel's feasible pooled SD range is 4.652 to 4.753 (computed). The point estimate from the printed subgroup values is 4.702 (computed). The printed 4.8 has a rounding interval of 4.75 to 4.85, which overlaps the kernel range only between 4.750 and 4.753, as discussed below.
3. chk-t2-nhs-ge55-basic-hr-ci-midpoint. The printed HR 1.09 with interval 0.97 to 1.21 has a log-scale asymmetry statistic of 0.108 (computed), below the kernel threshold of 0.35.
4. chk-t2-meta-ge55-full-hr-ci-midpoint. The printed HR 1.07 with interval 0.98 to 1.15 has an asymmetry statistic of 0.193 (computed), below the same threshold.
5. chk-t2-nhs-ge45-full-hr-ci-containment. The log-scale estimate ln(1.05) = 0.0488 (computed) lies inside the printed log-scale interval from 0.0 to 0.0862 (computed). This test checks containment only, because the paper prints no standard error or test statistic for this row.

The log-scale midpoint test was also run on all 18 hazard-ratio cells of Table 2 (three models for each of six cohort, exposure, and meta-analysis rows). All 18 were clean. The largest asymmetry statistic was 0.312, for the meta-analysis DNL 45 dB(A) parsimonious model. The case counts and person-years in Table 2 add to the cohort totals stated in the text, except for a one-unit difference described below. The Table 3 race rows add exactly to the Table 2 totals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the printed hazard ratios are arranged. The sensitivity analysis concerns rounding and the printed values. For the NHS DNL 55 dB(A) basic estimate, the geometric midpoint of the printed interval is 1.083 (computed). Allowing plus or minus 0.005 on each printed bound gives midpoints from 1.078 to 1.088 (computed). The printed point estimate of 1.09 has its own rounding interval of 1.085 to 1.095, and the two ranges overlap. The same test for the meta-analysis full model gives a midpoint of 1.062, with rounding-bound range 1.057 to 1.067, which overlaps the printed point's interval of 1.065 to 1.075.

For the NHS II age SD, the printed total of 4.8 is the only printed value that does not match the point estimate. The point estimate from the subgroup values is 4.702 (computed). The subgroup SDs must both sit near the top of their rounding bounds to reach the printed total. With subgroup SDs at 4.75 and 4.95, the pooled SD is 4.752 (computed), which rounds to 4.8 only at its lower edge. The kernel's tolerance pad allowed the check to pass, so the check is reported as clean but near its limit.

The Table 1 DNL row is not a full-cohort mean. Footnote b states that the DNL means were obtained for modeled noise above 45 dB(A). Its overall NHS value of 49.4 cannot be a weighted mean of the printed 48.3 and 57.7 subgroup means over all 63,245 participants, which would give about 48.4 (computed). That row was therefore excluded from the conservation check.

## Falsification Checks & Alternative Explanations

The age row is the only row footnoted as not age adjusted, so the conservation identity was tested only on that row. Age-standardized rows could break the identity under direct standardization, so they were not used for conservation tests.

The DNL row mismatch, described above, has a stated explanation in footnote b. It is not counted as a discrepancy.

The Table 3 subgroup counts do not sum to the cohort totals. The gaps are as follows (computed as cohort total minus the sum of printed subgroup cases, with person-year gaps in parentheses). NHS menopausal status: 61 cases (1,730 person-years). NHS II menopausal status: 2,522 cases (81,820 person-years). NHS hearing loss: 6,670 cases (137,034 person-years). NHS II hearing loss: 5,414 cases (253,405 person-years). NHS smoking: 60 cases (1,350 person-years). NHS II smoking: 42 cases (1,596 person-years). NHS II region: 5 cases (360 person-years). The most likely alternative explanation is covariate missingness, but the printed Table 3 footnotes and the Methods text do not describe any missing-data handling. The gaps are reported here and are not counted as a finding, because the kernel's subgroup conservation mode requires a mean for each subgroup, and Table 3 prints only hazard ratios.

Table 3 interaction p-values were compared with approximate Wald p-values computed from the printed subgroup intervals. For NHS II hearing loss the printed p is 0.03 and the approximation is about 0.44. For NHS II race the printed p is 0.21 and the approximation is about 0.04. For NHS smoking the printed p is below 0.01 and the approximation is about 0.03. The printed p-values come from a model-based multiplicative term that the paper does not print, so the approximations are not a reproduction and are not counted.

The NHS II person-years from the DNL 45 dB(A) rows sum to 1,267,844, while the DNL 55 dB(A) rows and the Results text give 1,267,845. This one-unit difference is treated as rounding.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the five checks described above, each of which passed its kernel. It does not assess the exposure model, the confounder set, the choice of cut-points, or whether the hazard ratios are correct. It also does not assess Figure 2 or any value read from a figure image, none of which were used.

The citation-integrity lookup returned HTTP 429 (too many requests) during precheck and checked zero references. No supplement, code repository, or registry record was available in the cache. The registry, code, and citation-integrity checks were not run.

The discrepancies listed under falsification are open for independent review. The NHS II age SD check is clean by the kernel tolerance but sits at the edge of its rounding range. The Table 3 subgroup gaps and the interaction p-value comparison are reported without a verdict because the kernel modes cannot represent those comparisons from printed values alone.
