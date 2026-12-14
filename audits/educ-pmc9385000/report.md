# Forensic Verification Report: Gestational age at birth and academic attainment in England (PMC9385000)

## Target Work & Canonical Source Anchors

We audited Neora Alterman, Samantha Johnson, Claire Carson, Stavros Petrou, Jennifer J. Kurinczuk (printed Kurinzcuk in article XML), Alison Macfarlane, Elaine Boyle, and Maria A. Quigley (2022), "Gestational age at birth and academic attainment in primary and secondary school in England: Evidence from a national cohort study," PLoS ONE (DOI: 10.1371/journal.pone.0271952; PMCID: PMC9385000; published 2022-08-17). Almost all quantitative tables and figures reproduce cleanly: 47 of 48 printed relative risks, all eight Attainment 8 mean differences, and published cohort margin counts show zero arithmetic defects. A single unadjusted confidence interval in Table 5 violates log-scale symmetry.

Canonical records are anchored across repeat fetches by SHA-256:

- Target article JATS XML (PMC9385000): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9385000&retmode=xml (sha256: d5f9df7e574a349acb8d35a856a3c22885f408acddfc529bfef84cfe9705072d).
- Target article publisher PDF (PMC9385000.1.pdf): https://pmc-oa-opendata.s3.amazonaws.com/PMC9385000.1/PMC9385000.1.pdf (sha256: 3129f4c553be5e672a2543be2ab763f9cbea0a1f7bc251b7991260879660ca4e).
- Figure 1 S3 image (pone.0271952.g001.jpg): https://pmc-oa-opendata.s3.amazonaws.com/PMC9385000.1/pone.0271952.g001.jpg (sha256: 2f32d78a45875537f6a846eea16b0586a828f78a3470b784f3d5ad277de496db).
- Figure 2 S3 image (pone.0271952.g002.jpg): https://pmc-oa-opendata.s3.amazonaws.com/PMC9385000.1/pone.0271952.g002.jpg (sha256: 9646762f74343c5240bcd9c2d2a168d0f53cb099cd4a122816bf4c91cba01dbf).

![PMC9385000 Table 5 Log-Scale Relative Risk Symmetry Audit](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Methods section sec007 states that the authors analyzed survey-weighted outcomes using modified Poisson regression in Stata MP 16: "All analyses were conducted in Stata MP 16." Under Table 5 (pone.0271952.t005), for secondary-school pupils who did not pass English GCSE, the row for early-term birth (37 to 38 weeks) versus full term reports: "Did not pass English n (%) 29 (41.0) 21 (31.3) 118 (30.4) 400 (29.2) 1,281 (26.9) 1,849 (27.8) RR (95% CI) 1.52 (1.14, 2.04) 1.16 (0.75, 1.80) 1.13 (0.94, 1.36) 1.09 (0.97, 1.12) 1". Page 11 of PMC9385000.1.pdf and the S3 image pone.0271952.t005.jpg print the identical value: "1.09 (0.97, 1.12)".

Clean comparator entries audited in proof.json include Table 5 adjusted English early-term risk ("Adjusted RR (95% CI) 1.33 (1.03, 1.72) 1.12 (0.74, 1.71) 1.08 (0.91, 1.29) 1.03 (0.93, 1.15) 1"), headline five-GCSEs very-preterm risk ("1.26 (1.03, 1.54)"), Table 4 headline KS2 very-preterm risk ("2.06 (1.46, 2.92)"), and Table 3 missingness totals ("Total 7,136 (90.3) 2 780 (9.7) 7,916 (100)").

## Deterministic Forensic Verification

Running verify_log_ratio_ci_midpoint across all 48 RR and adjusted RR cells in Tables 4 and 5 isolates a single log-symmetry violation alongside clean controls across the rest of the paper.

| Audited element | Reported value | Recomputed or implied value | Verdict |
| --- | --- | --- | --- |
| Table 5 English crude RR, early term | 1.09 (0.97, 1.12) | Log midpoint 1.042 (z = 1.22 SDs) | Ratio-CI asymmetry |
| Table 5 English adjusted RR, early term | 1.03 (0.93, 1.15) | Log midpoint 1.034 | Clean |
| Table 5 five GCSEs adjusted RR, less than 32 wk | 1.26 (1.03, 1.54) | Log midpoint 1.259 | Clean |
| Table 4 KS2 both subjects adjusted RR, less than 32 wk | 2.06 (1.46, 2.92) | Log midpoint 2.065 | Clean |
| Other 44 RR / adjusted RR cells in Tables 4 and 5 | Various | All log midpoints within 2-decimal bounds | Clean |
| Attainment 8 mean differences (8 cells, Table 5) | -7.1 to -0.4 | Linear midpoints match within 0.05 | Clean |
| Table 3 KS4 missingness and Tables 4-5 N margins | 7,916; 6,950; 7,131 | All unweighted row and column sums match | Clean |
| Fig 1/2 subpanel screen, PDF, LLM, and timeline checks | 228-day review | Zero duplications, zero residue, 0 retracted refs | Clean |

For 1.09 (95% CI: 0.97, 1.12), the natural-log interval midpoint exp((ln(0.97) + ln(1.12)) / 2) is 1.0423. At two decimal places, the extreme rounding corners (RR >= 1.085, CI bounds <= 0.975 and 1.125) still cap the log-midpoint at sqrt(0.975 * 1.125) = 1.0473, leaving an unexplained gap of 0.0377 below 1.085.

Priority-profile context links this audit to prior verified findings in PLoS ONE (appl-pmc10256178, appl-pmc9140236, and clin-pmc7808620, which identified log-ratio confidence interval or subgroup arithmetic impossibilities, plus appl-pmc11616879) and to Medical Research Council-funded educ-pmc4461157 (which identified p-value doubling in Learning and Instruction). The defect identified here matches the same log-ratio confidence interval class previously confirmed in PLoS ONE tables rather than the NHST drift in educ-pmc4461157.

## Counterfactual Mechanism & Sensitivity Analysis

Two independent internal checks explain how 1.09 (0.97, 1.12) arose. First, the ratio of Table 5 weighted non-pass percentages for early-term versus full-term pupils is 29.2 / 26.9 = 1.0855, which rounds to 1.09 and confirms the point estimate itself. Second, a single-digit typographical change in the upper confidence limit from 1.12 to 1.22 produces sqrt(0.97 * 1.22) = 1.0878, rounding to 1.09.

Implied standard errors support the same single-digit typo mechanism. Printed (0.97, 1.12) implies log SE = 0.0367, which is 32% narrower than the adjusted English early-term interval 1.03 (0.93, 1.15; log SE = 0.0542) and narrower than the five-GCSE composite (log SE = 0.0386) despite fewer English non-pass events (1,849 vs. 3,095). By contrast, (0.97, 1.22) yields log SE = 0.0585, closely matching Mathematics early-term crude RR 1.05 (0.95, 1.17; log SE = 0.0531) and English adjusted aRR (log SE = 0.0542). Both (0.97, 1.12) and (0.97, 1.22) cross 1.0, so no significance conclusion or adjusted finding changes.

Three minor typographical slips outside the primary checks do not affect statistical inference: Table 1 prints "7-38 weeks" instead of "37-38 weeks" in the early-term column header, Table 4 prints "1.26 (1.06 1.50)" without a comma, and Table 5 prints "1.05 (0.95 1.17)" without a comma.

## Falsification Checks & Alternative Explanations

We tested and excluded three benign explanations for 1.09 (0.97, 1.12):

- Asymmetric confidence-interval estimators: Section sec007 states that modified Poisson regression ran in Stata MP 16 using survey commands (svy). Stata survey Poisson intervals are computed as exp(b +/- t_df * SE), which remain strictly symmetric on the natural-log scale regardless of degrees of freedom or clustering adjustments. Methods mention no bootstrap percentile or profile-likelihood interval.
- Two-decimal rounding: Evaluating the entire rounding box [1.085, 1.095) x [0.965, 0.975] x [1.115, 1.125] gives a maximum feasible log-midpoint of 1.0473, well below 1.085 (nominal asymmetry z = 1.2198 SDs).
- Survey weighting vs. unweighted cell arithmetic: Although Table 1, Table 3, Table 4, and Table 5 percentages and means are survey-weighted (explicitly footnoted, with Table 1 also suppressing small cells with "-") and Table 3 discloses five confounder exclusions (7,136 - 5 = 7,131) while Table 5 Footnote 1 discloses N = 7,127 for single-subject outcomes, none of those design features produce an asymmetric log-scale confidence interval around a modified Poisson point estimate.

## Limitations & Scope of Verdict

Access to the underlying UK Millennium Cohort Study linked education datasets (UK Data Service study 8481) is controlled and requires formal data-access approval, so we did not re-estimate raw pupil-level regressions. All conclusions rest on deterministic checks of the published XML tables, publisher PDF, S3 figures, and reference metadata. Thirty cited PMIDs checked on PubMed showed zero retractions, and PubMed queries found zero co-authored articles between handling editor Emma Duerden and the eight study authors. Overall, the paper's empirical findings and adjusted primary and secondary attainment estimates stand intact, with one isolated crude confidence-interval transcription error in Table 5.

## License & AI-Assistance Disclosure

This audit report, proof metadata, and diagram are dedicated to the public domain under CC0-1.0, and the repository verification software is licensed under Apache-2.0. Excerpts and figures from Alterman et al. (2022, PMC9385000) are cited under its Creative Commons Attribution (CC BY) license. An AI coding assistant (antigravity-hourly) helped execute the deterministic verification checks and draft this report from verified tool outputs.
