# Audit Report: The effect of work characteristics on advanced practice provider burnout: a secondary cross-sectional analysis.

- Work ID: `clin-pmc13459248`
- Track: `clinical-trials`
- DOI: `10.1186/s12913-026-14737-2`
- PMCID: `PMC13459248`
- Journal: BMC Health Services Research

## Target Work & Canonical Source Anchors

The target is a 2026 secondary cross-sectional analysis of baseline data from a multicenter randomized trial of group coaching for advanced practice providers (APPs). The paper reports work characteristics associated with three burnout profiles (Engaged, Strained, Burnout) and with the three Maslach Burnout Inventory domains (emotional exhaustion, depersonalization, personal accomplishment). The audited source is the PMC JATS XML, cached and hashed in `source_snapshot.json`. The registry record NCT05938556 was also cached; it prints an enrollment count of 319. Supplementary Material 1 was not retrieved, and the Appendix tables it contains are not part of the cached source.

- `pmc_pmc13459248` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13459248&retmode=xml` (SHA-256: `9c7230c0b876f017b60eaf6f9ca246c7f0bfe583b27ff55c4115787746f813ab`)
- `ctgov_nct05938556` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05938556` (SHA-256: `ebc27fce9a855f3e6439113d442cf0ca2a86ef94301ecc1b7eea0cc884047771`)

The printed counts are: 319 enrolled (Methods and abstract), 305 completing baseline data (abstract and Table 1), and 292 completing the full MBI-HSS (MP) (Results and Table 2). Table 1 describes 305 participants. Table 4 gives counts and percentages for the Engaged, Strained and Burnout profiles within each covariate level.

## Audited Claims & Verbatim Quotes

Each sealed check carries a verbatim locator extracted from the cached XML with the verified quote tool. The sealed claims are:

- Table 4, Medical Field row: the printed odds ratio for engaged versus strained or burnout is 2.27 with the printed interval 0.32 to 0.84 (quoted as "2.27 (0.32,0.84)*").
- Abstract: "Of 319 APPs, 305 completed baseline data," and "61% ( n = 189) report < 10 years experience."
- Table 1, Years of Experience: "0-10 186 (61%)".
- Abstract: "APPs who work full-time compared to part-time or PRN (pro re nata) have lower EE(95% CI:0.02,0.80)," compared with the positive Table 3 estimate of 0.41.
- Results, multivariable paragraph: "full-time employees had higher EE (0.41 (95% CI: -0.02,0.80))," compared with Table 3, Full-Time row: "0.41 (0.02, 0.80)."

The abstract and Table 3 print the same adjusted interval for full-time emotional exhaustion, 0.02 to 0.80, but the abstract describes the association as lower and Table 3 prints a positive estimate.

## Deterministic Forensic Verification

Four checks were sealed and each reproduces a printed discrepancy:

1. `chk-t4-medical-or-ci` (log-ratio midpoint): the printed estimate 2.27 lies outside its printed interval (0.32, 0.84). The geometric midpoint of the printed limits is 0.519 (derived), and the estimate is 4.38 times that value (derived).
2. `chk-abs-n189-vs-table1` (matched claim): the abstract prints 189 for the 0-10 year category; Table 1 prints 186. The printed 61% reproduces with 186 over 305 (60.98, derived) and not with 189 (61.97, derived).
3. `chk-txt-fulltime-ee-ci-lower` (matched claim): the Results text gives the lower limit of the full-time emotional exhaustion interval as -0.02; Table 3 gives 0.02.
4. `chk-abs-fulltime-ee-direction` (matched claim): the abstract states lower emotional exhaustion for full-time staff, while Table 3 prints 0.41 (0.02, 0.80), a higher score. The Results and Discussion also state higher.

Run counts: the log-ratio midpoint was computed by hand for all 22 odds ratios printed in Table 4 (Engaged versus Strained/Burnout and Engaged/Strained versus Burnout, 11 rows each); two were run through the kernel: the Medical Field ratio is sealed, and the Full-Time ratio passed the kernel's tolerance and is not in the bundle. The Table 4 row percentages were recomputed for all 22 rows (66 cells, row totals derived as the sum of the printed counts): 19 rows reproduce exactly and 3 do not. The 3 failing rows are listed below as unsealed. Table 1 (25 printed percentages) and Table 2 (5 percentages over 292) reproduce from their counts (derived). Table 3 linear coefficients have printed confidence intervals centred on their betas within rounding (derived), and Table 3 ordinal odds ratios agree with their printed intervals at printed precision (derived); neither was sealed because no standard error, t value or p value is printed.

The following discrepancies were not sealed, with reasons:

- Table 4, Not a Caregiver row: the Strained cell prints 57%; 69 of 120 is 57.50%, which rounds to 58 under half-up and half-even rounding (derived). Unsealed: the row total is a three-group sum and cannot be bound.
- Table 4, Caregiver row: the Burnout cell prints "97%" for a count of 12 out of 167 (7.19%, derived). The cached XML reads "12 97%)". Unsealed for the same reason.
- Table 4, Weekly Overtime row: the printed counts 13, 23 and 3 (total 39) give 33.33%, 58.97% and 7.69% (derived); the printed values are 32, 57 and 8. On a total of 40 the Strained value still fails under half-up and half-even rounding. Unsealed for the same reason.
- Table 4, Full-Time row: the printed interval 0.66 to 2.59 around 1.28 passes the kernel's log-ratio tolerance, but its geometric midpoint (1.301 to 1.314, derived) lies above the estimate's rounding range (1.275 to 1.285, derived).
- Table 4, Engaged/Strained versus Burnout intervals: several do not match Wald intervals recomputed from the printed counts (Adult 2.79 with 1.19 to 7.32 against 1.14 to 6.83, derived; Medical 0.88 with 0.35 to 2.48 against 0.34 to 2.28, derived). The method for these intervals is not stated, so they are not sealed.
- Abstract and Results text: 1.7 (Results) against 1.8 (Table 3) for the adjusted adult-population odds ratio, and 0.02 to 0.64 (abstract) against 0.01 to 0.63 (Table 3) for the adult depersonalization interval. Each gap equals the kernel's inclusive tolerance and passes it; the printed rounding ranges touch but do not overlap, so these are reported and not sealed.
- Methods: 29 anesthesiologist assistants and nurse anesthetists were removed. 305 plus 29 is 334 (derived), not the 319 enrolled, but the paper does not state whether the 29 are counted within the 319. The counts are therefore not a stated partition, and no check was sealed.
- Results text: 318 enrolled, against 319 in the abstract and Methods. The gap is one unit and passes the kernel's tolerance.
- Results text: univariable depersonalization 0.32 with interval -0.04 to 0.61 is not centred on its estimate (midpoint 0.285, derived), and caregiver depersonalization -0.33 with interval -0.62 to 0.04 has midpoint -0.29 (derived). These come from Appendix 3, which was not retrieved, so they are not sealed.
- Methods: the latent-profile thresholds (EE 3.41, DP 3.88, PA 4.54) do not follow from the stated rule of mean plus 0.5, 1.25 and 0.1 standard deviations, which gives 3.93, 3.43 and 4.51 from the printed Table 2 values (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed odds-ratio discrepancy has a single printed-value mechanism. The Medical Field row prints the interval (0.32, 0.84), which is the same interval printed for the Adult Patient Population row, where the odds ratio is 0.52 and the interval reproduces from the counts (geometric midpoint 0.519, derived). The Medical row's own counts (91 of 233 engaged among medical providers; 13 of 59 among surgical providers, derived) give an odds ratio of 2.268 with a Wald 95% interval of 1.161 to 4.429 (derived). The printed significance star is consistent with the recomputed interval, which excludes 1. The printed point estimate, the recomputed interval and the printed star are therefore consistent with one another, and only the printed interval differs. The reciprocal orientation (surgical versus medical, 0.44) gives an interval of 0.226 to 0.861 (derived), which also does not match the printed limits.

For the full-time emotional exhaustion coefficient, the Table 3 interval (0.02, 0.80) is centred on the estimate 0.41, and the Results text interval (-0.02, 0.80) is centred on 0.39 (derived). A lower limit of -0.02 would make the interval include zero, while the printed Table 3 interval excludes it. Rounding bounds at two decimals (lower limit -0.025 to -0.015 in the text and 0.015 to 0.025 in the table, derived) do not allow the two printed values to be the same quantity.

For the abstract direction, replacing the word lower with higher would bring the abstract into agreement with Table 3, the Results and the Discussion. The unadjusted estimate is negative (-0.52, 95% CI -0.92 to -0.12, printed in the Results), so the direction does change between the unadjusted and adjusted models. The abstract sentence is introduced as adjusted and prints the adjusted interval.

Sensitivity: no threshold is asserted for any figure in this report. Each sealed discrepancy is reported with the printed values, the derived values and the rounding bounds used.

## Falsification Checks & Alternative Explanations

For the Medical Field interval, the alternatives considered were missingness (the 2x2 counts are complete for both rows, and the Methods say only that participants with missing data were included when data were available), a reciprocal orientation (does not reproduce), and a different interval method (no interval method reproduces an interval that excludes 2.27 while including 0.52 and 0.84). For the full-time coefficient, the alternative of a univariable model was checked and rejected on the basis of the sentence "after adjusting for potential confounders." For the abstract count, the alternatives were a different category ("< 10 years" against "0-10") and a different denominator (189 over 305 gives 62%). For the abstract direction, the alternative that it describes the unadjusted model was checked and does not fit the printed interval.

For the Table 4 percentage rows that are unsealed, the alternative denominators were checked. No integer denominator reproduces all three printed values in the Not a Caregiver row. The Weekly Overtime row reconciles the overtime totals at 40, and the Strained value still fails standard rounding at that denominator.

## Limitations & Scope of Verdict

This verdict covers the cached JATS XML and the cached ClinicalTrials.gov record only. Supplementary Material 1 was not downloaded, so Appendix 1 to 3 (threshold definitions and univariable linear regressions) were not available to check. Statements that depend on them are reported as untested.

Table 4 is flattened in the XML and its cells are not always separated cleanly; the "12 97%)" cell may be an extraction artifact rather than a printed value. The confidence-interval method for the Engaged/Strained versus Burnout odds ratios is not stated, so those intervals are not sealed. Three-group row percentages cannot be bound by the current check types and are unsealed.

The overall verdict is FINDING_CONFIRMED and is provisional. It applies only to the sealed checks listed above. The verdict does not state whether the paper's conclusions are supported; that judgment is outside the scope of a deterministic check, and the headline impact is recorded as unclear pending review.
