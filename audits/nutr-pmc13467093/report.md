# Audit Report: Postoperative Complications Following Total Knee Arthroplasty in Patients with Chronic Lymphocytic Leukemia.

- Work ID: `nutr-pmc13467093`
- Track: `nutrition-epi`
- DOI: `10.3390/jcm15156078`
- PMCID: `PMC13467093`
- Journal: Journal of Clinical Medicine

## Target Work & Canonical Source Anchors

The target is a retrospective cohort of adults who underwent primary total knee arthroplasty, drawn from the TriNetX research network. Patients with chronic lymphocytic leukemia (CLL) were matched 1:1 to non-CLL controls. The paper reports 1,027 patients per cohort (2,054 in total), printed in Table 1 and in the abstract. Outcomes are medical complications at 30 and 90 days and implant-related complications at 1 and 3 years, summarized as relative risks (RR) with 95% confidence intervals and p-values in Tables 2 and 3. Cox proportional hazards models in Tables 4 and 5 report hazard ratios.

The canonical source is the PMC JATS XML, `pmc_pmc13467093`, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13467093&retmode=xml` with SHA-256 `7492efa5e9f6b1c83f702bc2ae4e7a10c02b6b22bca9912d08854858732243e5`, as recorded in `source_snapshot.json`. The precheck found five tables and no figures. One supplementary file was listed in the metadata but was not used.

The methods state that matching used greedy nearest-neighbor propensity score matching without replacement and a caliper width of 0.10. They also state that all calculations were completed using the software included in the TriNetX program. The formula used for the relative risk confidence intervals is not written out.

## Audited Claims & Verbatim Quotes

The claims checked are the matched cohort sizes, the sex distribution after matching, the 30-day postoperative pain row, and the one-year periprosthetic joint infection row. The verbatim sources are the Table 1 row beginning "After Matching p -Value Age at Index 1027 71.9 ± 8.3 1027 71...", the Table 2 row "Postoperative Pain 121 12% 69 7% 1.75 (1.32, 2.33) <0.001", and the Table 3 row "Periprosthetic Joint Infection 45 4% 25 2% 1.80 (1.11, 2.91) 0.015". The methods sentence used as the falsification anchor is "(CIs), and p -values, with a p -value less than 0.05 demonstrating statistical significance. All calculations were completed using the software included in the TriNetX program."

## Deterministic Forensic Verification

Check chk-1 is a contingency test on the 30-day postoperative pain counts. The two groups are 121 of 1027 (11.78%) and 69 of 1027 (6.72%). The uncorrected chi-square is 15.68, with p = 0.000075. The printed p is below 0.001 and the printed RR of 1.75 is reproduced.

Check chk-2 is a contingency test on the one-year periprosthetic joint infection counts, 45 of 1027 (4.38%) against 25 of 1027 (2.43%). The uncorrected chi-square is 5.92 with p = 0.01500, matching the printed 0.015. The derived RR is 1.800 with a log-method 95% CI of 1.113 to 2.912, against the printed 1.80 (1.11, 2.91).

Check chk-3 is a contingency test on the post-match sex counts, 522 and 505 in the CLL cohort and 520 and 507 in controls. The uncorrected p is 0.9297, matching the printed 0.930. The Yates-corrected and Fisher values are both 0.9648.

Check chk-4 applies the log-scale midpoint test to the one-year RR. The geometric midpoint of 1.11 and 2.91 is 1.797, the log-scale asymmetry z is 0.0062, and the kernel records no anomaly. The Wald p implied by the rounded interval lies between 0.0156 and 0.0181, so the printed 0.015 is just below that range. The counts-based p in chk-2 matches exactly.

Outside the four checks, I recomputed all 27 RR rows in Tables 2 and 3 from the counts with the log method. Twenty-one agree with the printed RR, CI and p-value at printed rounding. Five printed CI bounds do not match the counts under that method (see the next section). The 30-day transfusion row agrees on RR and CI but has an uncorrected p of 0.0754 against a printed 0.076.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a fixed pair of counts per row, one for each group of 1027 patients. Those counts determine the RR, the log-method interval, and the chi-square p-value. The diagram shows this flow. Every value below is derived from the printed counts, not read from the figure, since the paper has no figures.

For the 90-day transfusion row, the counts 63 and 42 give RR 1.500 with CI 1.025 to 2.195. The printed interval is 1.03 to 2.29. The printed upper bound is not reproduced, since the computed bound rounds to 2.20. For the three-year mechanical complication row, the counts 47 and 49 give RR 0.959 with CI 0.649 to 1.418, against printed 0.64 to 1.44. The one-year mechanical row gives 0.655 to 1.613, against printed 0.66 to 1.61. The three-year PJI row gives 1.033 to 2.459, against printed 1.04 to 2.46. The three-year manipulation row gives 0.943 to 3.085, against printed 0.94 to 3.09.

The printed values are reproduced at printed rounding in the other 21 rows apart from the 30-day transfusion p-value, including the two checked rows above. Rounding bounds were applied to each printed value. The discrepancies above lie outside those bounds, except the three-year manipulation upper bound, which sits at the rounding boundary. The paper's TriNetX software may use a different interval formula, and the text does not say so, so the cause cannot be determined from the paper.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed counts are not the exact inputs to the printed statistics. Under this reading, the four p-values reproduced exactly from the counts would be coincidence, which is unlikely for three independent rows. A second alternative is that the interval formula differs from the standard log method. This would explain the five CI discrepancies. The paper does not disclose the formula, so the discrepancies stay uncounted rather than attributed to the data.

A third alternative is that the denominators differ from 1027 for some outcomes. The Table 1 counts sum to 1027 in each group, which argues against this. A fourth alternative is that TriNetX suppresses small counts, shown as dashes. The checked rows all have counts above 10, so suppression does not affect them.

The Table 4 and Table 5 hazard ratios were not recomputed from counts, because the paper gives no event counts for the Cox models. Their intervals were not run through the symmetry check either.

## Limitations & Scope of Verdict

The verdict covers four checks: three contingency tests on printed counts and one log-scale ratio test. It does not cover the Cox hazard ratios, the post-match balance statistics beyond the sex row, or the software outputs themselves. The TriNetX data are not available, so no check goes beyond the printed tables. The supplement was not used.

The REPRODUCED_CLEAN verdict applies to the four checks listed. It does not assert that the five CI discrepancies or the 30-day transfusion p-value difference are absent from the data. Those are reported as discrepancies that were seen but not counted, pending a statement of the interval method. Neutral reporting only is intended here.
