# Audit Report: Hospital response to a new case-based payment system in China: the patient selection effect.

- Work ID: `appl-pmc11095269`
- Track: `applied-econ`
- DOI: `10.1093/heapol/czae022`
- PMCID: `PMC11095269`
- Journal: Health policy and planning

## Target Work & Canonical Source Anchors

The audited work is a difference-in-differences study of the Diagnosis-Intervention Packet (DIP) payment reform in one Tier-1 Chinese city. The comparison uses discharge records for two cohorts: total hip or knee arthroplasty (THA/TKA) and arteriosclerotic heart disease (AHD). The paper reports 13 DIP pilot hospitals and 27 non-DIP pilot hospitals in Table 1 (the table note defines N as the number of hospitals). The source anchor is the PubMed Central JATS XML for PMC11095269, retrieved through the NCBI efetch endpoint and cached by the desk tool (see the `source_snapshot.json` in this bundle for the SHA-256 digest).

Discharge counts were taken from Table 1 and summed by the audit. The four THA/TKA discharge counts (2,782; 3,357; 2,901; 3,805) sum to 12,845, which matches the total printed in the Results text. The four AHD counts (21,678; 29,780; 16,000; 22,888) sum to 90,346, which matches the printed AHD cohort size. Both sums are derived values. The text states that more than 85 percent of THA/TKA discharges occurred in tertiary hospitals. Summing the printed tertiary counts (2,393; 2,912; 2,474; 3,252) gives 11,031 of 12,845, or 85.88 percent, a derived value that agrees with the text.

No values were read from figure images. Figure 1 (unadjusted monthly trends) was not used for any number in this report.

## Audited Claims & Verbatim Quotes

The audit tested four groups of printed numbers. First, the hospital-level and sex composition of the THA/TKA cohort in Table 1 was tested with the chi-square statistic and its p-value. The printed hospital-level row reads "Tertiary ( N = 10) 2393 (86.02) 2912 (86.74) 2474 (85.28) 3252 (85.47)" and the printed sex row reads "Male sex, No. (%) 746 (26.82) 958 (28.54) 2.250 0.134". Second, the incidence rate ratios (IRR) and 95 percent intervals in the heterogeneity analysis were tested for internal consistency. The text reads "IRR = 1.150; 95% CI, 1.046 to 1.264; P = 0.004" for the tertiary-versus-secondary effect on AHD severity, and Table 2 reads "1.201 (1.012, 1.426) | 0.036" for the THA/TKA treatment-by-post term. Third, the linear coefficients for treatment intensity (RW) in Table 2 were tested for consistency between point estimate, interval, and p-value. Table 2 reads "−34.181 (−90.220, 21.858) | 0.232" for THA/TKA and "0.054 (0.011, 0.097) | 0.015" for AHD. Fourth, the methods statement that identifies the model families was used as the methods reference for every check: "We reported coefficients in the GLM model for age and RW and incident rate ratio (IRR) in the Poisson model for CCI."

Each quoted string above was retrieved with `python tools/desk.py quote` and its source locator is recorded in the corresponding check in `proof.json`. The Table 1 caption ("Sample characteristics of hospitalized patients with THA/TKA or AHD before and after the DIP reform") is recorded as the methods reference for the three Table 1 count checks. The paper does not name the test used for Table 1, which is discussed under the falsification section.

## Deterministic Forensic Verification

Seven checks were sealed. Each recomputed value is listed with its status.

Check 1 (contingency, THA/TKA hospital level, pre-reform). The table [[2393, 2912], [389, 445]] has column totals 2,782 and 3,357. The Pearson chi-square without continuity correction is 0.6846 (printed 0.685) and the p-value is 0.4080 (printed 0.408). Both are derived values that match the printed values.

Check 2 (contingency, THA/TKA sex, pre-reform). The table [[746, 958], [2036, 2399]] gives a chi-square of 2.2500 (printed 2.250) and p of 0.1336 (printed 0.134). The printed percentages were recomputed as 746/2,782 = 26.82 percent and 958/3,357 = 28.54 percent (derived; both match).

Check 3 (contingency, THA/TKA sex, post-reform). The table [[772, 1052], [2129, 2753]] gives a chi-square of 0.8927 (printed 0.893) and p of 0.3447 (printed 0.345). The printed percentages 26.61 and 27.65 were recomputed as 772/2,901 and 1,052/3,805 (derived; both match).

Check 4 (IRR log-scale midpoint, AHD severity, tertiary effect). The printed IRR 1.150 with interval 1.046 to 1.264 has a log-scale midpoint of 0.1396 against log(1.150) = 0.1398, within the rounding bounds. The Wald p-value implied by the interval is 0.0038 (rounding range 0.0035 to 0.0041), which agrees with the printed 0.004.

Check 5 (IRR log-scale midpoint, THA/TKA treatment-by-post term). The printed IRR 1.201 with interval 1.012 to 1.426 implies a p-value of 0.0363 (rounding range 0.0354 to 0.0372), which agrees with the printed 0.036.

Check 6 (linear consistency, THA/TKA RW treatment-by-post). The printed coefficient −34.181 with interval −90.220 to 21.858 implies a standard error of 28.59 and a two-sided p-value of 0.2319, which agrees with the printed 0.232.

Check 7 (linear consistency, AHD RW treatment-by-post, log-link gamma model). The printed coefficient 0.054 with interval 0.011 to 0.097 implies a standard error of 0.02194 and a p-value of 0.0138, with a rounding range of 0.0120 to 0.0159. The printed p of 0.015 falls inside that range.

Table 1 continuous-variable statistics were also recomputed, but they are not counted as checks. Under a pooled-variance two-sample t-test computed from the printed means, SDs, and n, the THA/TKA pre-reform age statistic has a rounding range of 0.443 to 0.512 in absolute value (printed 0.460), the THA/TKA pre-reform CCI statistic has a range of 3.308 to 4.711 (printed 3.728), and the AHD pre-reform age statistic has a range of 64.574 to 64.823 (printed 64.603). These three printed statistics are consistent with the pooled test within rounding. The THA/TKA pre-reform RW statistic does not reproduce: the printed value is −4.659 with the sign convention used by the paper, while the pooled recomputation gives a magnitude of 5.302 to 5.304 and the Welch recomputation gives 5.344 to 5.345. No rounding bound on the printed means and SDs reaches 4.659. This is recorded as an unresolved discrepancy and is not treated as a finding.

Regression coefficients (age, CCI, and RW models in Table 2) could not be re-estimated because only summary tables were available. The precheck GRIM leads on Table 1 were not counted: the GRIM tool was given n = 13 and n = 27, which are hospital counts, not discharge counts, so those leads do not test the reported means.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two channels the paper describes: a selection channel (admitting younger or less severe patients) and an intensity channel (admitting more severe patients who carry higher RW). The audit does not test the mechanism itself. The checks address only whether the printed numbers are arithmetically consistent.

The one sensitivity value that can be computed from the printed table is for the AHD RW coefficient in check 7. With the printed interval, the standard error is 0.02194 and the z-statistic is 2.461. The coefficient would have to fall to 0.043 (20.4 percent below 0.054), holding the standard error fixed, for the two-sided p-value to reach 0.05. Alternatively, the standard error would have to rise to 0.02755 (25.6 percent above the printed value), holding the coefficient fixed. The printed effect of 0.054 on the log scale corresponds to a 5.55 percent increase (exp(0.054) − 1), which agrees with the 5.5 percent stated in the abstract.

No counterfactual value was needed to reproduce any printed p-value. The rounding-bound ranges given in the verification section are the only sensitivity bounds reported.

## Falsification Checks & Alternative Explanations

The falsification fields for the REPRODUCED_CLEAN verdict require a methods reference for every check. The methods reference used for the Table 1 count checks is the table caption. The methods reference used for Table 2 checks is the statement that identifies the GLM and Poisson model families. Neither reference states the test used for the Table 1 continuous-variable comparisons, so the pooled-variance test was assumed only as a comparison basis for the recomputation and was not confirmed by the paper.

Alternative explanations for the unresolved RW discrepancy were considered. Rounding of the printed means and SDs cannot account for it. The other Table 1 statistics are consistent with a pooled test, so the RW difference may reflect a different test for that row, a different denominator, or a transcription error in the printed value. Table 2 notes state that the RW sample for THA/TKA is 11,490 because 2017 lacks RW data, but the Table 1 RW rows do not state their denominators, so the discrepancy cannot be assigned to one of these causes from the printed material.

Alternative explanations for the Table 2 p-value agreement were also considered. Because the p-values were computed from printed intervals, a match tests only the internal consistency of the printed interval and p-value, not the underlying regression. A match would also be expected if the authors used clustered standard errors, which the notes state they did.

## Limitations & Scope of Verdict

The verdict covers seven deterministic checks on the printed summary tables and reported effect estimates. It does not cover the regression models, the parallel-trends tests, the robustness analyses, the controlled interrupted time series, or the supplementary item referenced in the JATS record (`czae022_Supp`), which was not examined. Those items require the discharge-level data, which were not available.

The Table 1 pre-reform RW statistic for THA/TKA does not reproduce from the printed means, SDs, and sample sizes, and this is recorded as an unresolved discrepancy. It does not change the seven checks, but a reader should not treat the Table 1 continuous-variable comparisons as fully reproduced. The REPRODUCED_CLEAN verdict applies to the seven sealed checks only.

The audit did not use figure images. The study covers one city, two selected diseases, and a difference-in-differences design whose parallel-trends assumption the paper reports as unmet for several THA/TKA outcomes. These are design limitations stated by the authors. The audit does not assess them, and the verdict is not a statement about the policy or about the authors' conclusions.
