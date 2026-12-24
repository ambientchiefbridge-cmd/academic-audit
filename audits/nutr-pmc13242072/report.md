# Audit Report: New-Onset Atrial Fibrillation as an Early Marker of Anthracycline-Associated Cardiotoxicity and Mortality: A Retrospective Study

- Work ID: `nutr-pmc13242072`
- Track: `nutrition-epi`
- DOI: `10.7759/cureus.108414`
- PMCID: `PMC13242072`
- Journal: Cureus

## Target Work & Canonical Source Anchors

- `pmc_pmc13242072` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13242072&retmode=xml` (SHA-256: `cda459adc707c23de8a568cca44c96372e0f4f2711c72cec8ba9ce6fa2f6a0ab`)

The target is a retrospective cohort study in Cureus (volume 18, issue 5, article e108414). The article was accepted and electronically published on 7 May 2026. The snapshot used here was retrieved on 2026-12-24. The analysis uses aggregated outputs of the TriNetX Global Collaborative Network, which the Methods describe as 152 contributing healthcare organizations.

Adults with documented anthracycline exposure were split into two mutually exclusive cohorts that both had a 30-day readmission. Cohort 1 had no atrial fibrillation (66,580 patients before matching). Cohort 2 had new-onset atrial fibrillation (2,608 patients before matching). After 1:1 propensity score matching on age, sex, race and ethnicity, each cohort contains 2,540 patients, or 5,080 in total. The primary outcomes are heart failure hospitalization and all-cause mortality. The PMC record lists no supplement, and the data are available only on request from the corresponding author.

## Audited Claims & Verbatim Quotes

The audit covered the abstract sample-size statement, the Methods cohort construction, the Results counts and risks in Tables 2 to 5, the printed ratios and confidence intervals, the hazard ratios, and the Table 1 percentages and standardized differences.

The abstract states that "The final matched cohort included 2,540 patients." The Results state that "5,080 patients were included (2,540 per cohort)." The Methods state that "Two mutually exclusive cohorts were constructed." These three statements are the subject of the one sealed discrepancy in this audit.

Table 2 and the Results give 302 heart failure events (11.9%) in Cohort 1 and 784 (30.9%) in Cohort 2. Table 4 and the Results give 1,041 deaths (41.0%) and 1,469 deaths (57.8%). The text states an absolute risk increase of 19.0% for heart failure and 16.8% for mortality.

## Deterministic Forensic Verification

Seven kernel checks were run and all seven were sealed. Three are FINDING_CONFIRMED. The first is a claim-consistency flow check, `chk_abstract_total_n_flow`, which compares the abstract's total of 2,540 with the two mutually exclusive cohorts of 2,540 each (sum 5,080). The second and third, `chk_age_at_index_cohort1` and `chk_age_at_index_cohort2`, compare the Table 1 row "Age at index, mean ± SD (years)" (70.2 and 70.4) with the Results text, which prints "mean age at index 64.1 vs 64.4 years". The gaps are 6.1 and 6.0 years, against a rounding tolerance of 0.1. The other four are REPRODUCED_CLEAN log-scale ratio interval checks, run with the kernel's `log_ratio_ci_midpoint` mode: `chk_hf_rr_log_midpoint` (risk ratio 0.385, 0.341 to 0.435), `chk_hf_or_log_midpoint` (odds ratio 0.302, 0.261 to 0.350), `chk_mort_rr_log_midpoint` (risk ratio 0.709, 0.669 to 0.750) and `chk_mort_or_log_midpoint` (odds ratio 0.506, 0.453 to 0.566). All four intervals are wider than 0.05 on the ratio scale. The four clean checks test symmetry of each printed interval about its point estimate, and they are not the basis of the verdict. The verdict rests on the flow check and the two age checks.

The auditor also recomputed the following values from the printed counts. These are derived values, not kernel outputs, and they were not sealed. Heart failure risks of 11.89% and 30.87% and mortality risks of 40.98% and 57.83% reproduce the printed percentages. A contingency check could not be bound, because the non-event counts (2,238, 1,756, 1,499, 1,071) are not printed. The Wald risk-difference intervals (-0.190, -0.212 to -0.168; and -0.169, -0.196 to -0.141) reproduce. All ten Table 1 standardized differences reproduce from the printed percentages, and all 18 Table 1 percentages reproduce from the counts over 2,540.

Rows run: 7 kernel checks, plus 20 inventory items in the proof file. Rows sealed: 7 (three FINDING_CONFIRMED, four REPRODUCED_CLEAN). Values recomputed by hand and not sealed: the two risk-difference intervals, the Table 1 percentages and standardized differences, and the two risk percentages in Tables 2 and 4. The Kaplan-Meier figure was not read, and no value was taken from it. Survival values are taken from the text only.

Sibling-variable requirement: the only conservation-type sum examined is the Table 1 race block (see below). No conservation check was counted, so no sibling split was required.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the flagged statement is simple. If the abstract's 2,540 were the total of the matched sample, each cohort would have to contain 1,270 patients. That would contradict the 2,540 per cohort printed in the Results and in both Table 1 headers. The value that reproduces the flow check is 5,080, the sum of the two cohorts. No other value in the paper's own tables is consistent with the abstract's wording.

Rounding bounds were computed for the printed text values. For the all-cause mortality absolute increase, the printed risks 41.0% and 57.8% are each rounded to 0.1 point. Their exact values from the counts are 40.98% and 57.83%, so the printed-risk difference lies in the range 16.70 to 16.90 points. The text value of 16.8 lies inside that range. The exact count-based difference is 16.85 points. The kernel's tolerance for a rounded value is two half-units of the printed precision, which is 0.10 point here. The derived difference differs from 16.8 by 0.05 point, so it falls within tolerance and is not sealed.

For the heart failure hazard ratio, the printed bounds of 0.238 and 0.311 have a geometric midpoint of 0.272 from the printed values. Each printed bound is rounded to three decimals, so the true geometric midpoint can reach about 0.2726. The printed point estimate 0.273 is reachable only at the upper edge of that range. It is recorded as inside rounding tolerance and is not sealed.

## Falsification Checks & Alternative Explanations

The abstract discrepancy was tested against a per-cohort reading. Under that reading, the abstract figure would refer to one cohort, and the flow check on 2,540 alone would not flag. The abstract sentence does not say "per cohort". It says the final matched cohort included 2,540 patients, and the Results state the total as 5,080. The discrepancy therefore remains. The check is provisional under the rule for FINDING_CONFIRMED.

The age mismatch has a likely source. The Methods and Results both print 70.2 and 70.4 as mean current age, so the Table 1 row label appears to name the wrong age variable. The label and the text still disagree as printed, so both rows are sealed.

Missing-data and omitted-item explanations do not apply to the sample size. Table 1 prints exact integer counts, and the cohort sizes are given as 2,540 in the Results and in both table headers. The unit is patients in both the abstract and the Results.

The Table 1 race block was examined. Excluding the Hispanic row, the race rows sum to 2,547 in Cohort 1 and 2,547 in Cohort 2, against a stated 2,540 per cohort. The paper does not state that these race rows are mutually exclusive, and the block can contain multiple race codes. A sum above the total is therefore not a finding, and the rows cannot serve as a conservation check. This row was not scored.

The hazard-ratio test statistics were compared with the printed intervals. For heart failure, the Wald chi-square implied by the printed hazard ratio interval is about 362, while the reported log-rank chi-square is 417.93. For mortality, the implied value is about 238, against a reported 244.48. The paper does not state which test produced the interval, so no deterministic check applies. The heart failure gap is recorded here and is not sealed.

The end-of-follow-up survival values in the text do not match the cumulative risks in Tables 2 and 4. Heart failure survival of 65.70% and 21.80% implies cumulative incidence of 34.3% and 78.2%, against printed risks of 11.9% and 30.9%. Mortality survival of 33.97% and 16.55% implies 66.0% and 83.5%, against printed risks of 41.0% and 57.8%. The end-of-follow-up time and the risk window are not stated, so this comparison depends on something the paper does not state and was not scored.

The Discussion describes "nearly a threefold higher cumulative incidence" of heart failure hospitalization. The printed risk ratio gives a factor of 2.60. This is a characterization of a printed ratio and was not scored. The mean heart failure event instances (14.80 vs 7.92) have no dispersion or denominator printed, so no check was possible.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency of the printed text and tables in the cached JATS record. It does not assess the clinical question, the propensity model, or confounding. The analysis is based on aggregated TriNetX outputs. Raw data and analytic code were not available for this audit. The Kaplan-Meier figure and the supplement were not read.

The verdict is FINDING_CONFIRMED on two provisional discrepancies: the abstract's total sample size and the Table 1 age-at-index row (one check per cohort). They are classed as tier2_table_arithmetic and assessed as not affecting the headline finding. The association estimates, their intervals, and the risk tables reproduced within printed precision. The hazard-ratio and survival comparisons could not be scored because the test and the follow-up window are not stated.
